#!/usr/bin/env python3
"""ocr_check.py: local OCR drafts plus word-level "contact sheets" for Claude to check.

Only the doubtful words are sent to Claude, as small crops. Everything else runs on this Mac for free.

SETUP (once)
    brew install tesseract tesseract-lang
    python3 -m pip install pymupdf requests pillow
    Start the dots.ocr server (Bionic: http://localhost:1235/v1). A second vision model is optional.

STEP 1: OCR and flag (runs unattended; resumable)
    python3 ocr_check.py run BOOK.pdf PREFIX FIRST LAST out/ [--split] [--lexicon known.txt]
                         [--url http://localhost:1235/v1] [--url2 http://localhost:1234/v1 --model2 NAME]
      PREFIX       short name for the book, e.g. mart or v1
      FIRST LAST   pdf page numbers (1 = first page), inclusive
      --split      two book pages side by side on one pdf page (the Martyrology scan)
      --lexicon    words already checked by eye (sent with this script); used to flag unusual spellings and accents
    For each book page it writes:
      out/text/ID.txt    the draft (dots.ocr)
      out/flags/ID.json  doubtful words, with every reading and its position on the page
      out/view/ID.jpg    a small picture of the whole page, for the layout check

STEP 2: make the contact sheets
    python3 ocr_check.py sheets out/
      out/sheets/sheet-001.png, ... : up to 40 numbered word crops each, with the readings beside them
      out/sheets/index.json          : which number is which word
    Send Claude the out/sheets folder plus out/view (zipped). Claude answers with lines like:
      12 Abbátis
      13 ok          (ok = the first reading shown is right)

STEP 3: apply Claude's answers
    python3 ocr_check.py apply out/ answers.txt
      out/final/ID.txt : the corrected text. Pages with no flags are copied as they are.
"""
import sys, os, re, json, base64, subprocess, difflib, unicodedata, argparse, io
import requests
from PIL import Image, ImageDraw, ImageFont
try:
    import pymupdf as fitz
except ImportError:
    import fitz

PROMPT_DEFAULT = ("Make a diplomatic transcription of this scanned page: reproduce exactly what is printed, character by "
                  "character, as if you could not read Latin. Put an accent on a letter only if you see the accent mark "
                  "printed on that letter; never add or remove one from knowledge of the language. A large decorated first "
                  "letter belongs to the word it begins. Keep line breaks, end-of-line hyphens, punctuation and spacing as "
                  "printed. Output only the text.")
HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT = open(os.path.join(HERE, "prompt.txt"), encoding="utf-8").read().strip() \
    if os.path.exists(os.path.join(HERE, "prompt.txt")) else PROMPT_DEFAULT
ACC = set("áéíóúýǽÁÉÍÓÚÝǼ")

# ---------- helpers ----------
def strip_acc(s):
    s = s.replace("ǽ", "æ").replace("Ǽ", "Æ")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def norm(tok):                       # compare words on their letters only
    t = strip_acc(tok).lower().replace("æ", "ae").replace("œ", "oe")
    return re.sub(r"[^a-z]", "", t)

def core(tok):                       # the word without surrounding punctuation
    return re.sub(r"^[^\wæœÆŒ]+|[^\wæœÆŒ\-]+$", "", tok)

def syllables(w):
    w = strip_acc(w).lower().replace("æ", "a").replace("œ", "o").replace("qu", "q")
    return len(re.findall(r"[aeiouy]+", w))

def tokens_with_seps(text):          # keep exact spacing so the text can be rebuilt
    return re.findall(r"\S+|\s+", text)

def ocr_server(url, model, png):
    body = {"model": model, "temperature": 0, "max_tokens": 4000,
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}}]}]}
    r = requests.post(url.rstrip("/") + "/chat/completions", json=body, timeout=1800)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()

def tesseract_words(png_path):
    out = subprocess.run(["tesseract", png_path, "stdout", "-l", "lat", "--psm", "3", "tsv"],
                         capture_output=True, text=True).stdout
    words = []
    for line in out.splitlines()[1:]:
        p = line.split("\t")
        if len(p) == 12 and p[11].strip():
            words.append(dict(text=p[11], box=[int(p[6]), int(p[7]), int(p[6]) + int(p[8]), int(p[7]) + int(p[9])]))
    return words

def align(a_norm, b_norm):           # index in a -> index in b, for words that line up
    m = {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a_norm, b_norm, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
    return m

def font(size):
    for f in ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/Library/Fonts/Arial Unicode.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()

# ---------- step 1 ----------
def run(a):
    for d in ("text", "flags", "view", "img"):
        os.makedirs(os.path.join(a.out, d), exist_ok=True)
    lex = {}
    if a.lexicon:
        for w in open(a.lexicon, encoding="utf-8"):
            w = w.strip()
            if w:
                lex.setdefault(norm(w), set()).add(w.lower())
    doc = fitz.open(a.pdf)
    for n in range(a.first, a.last + 1):
        page = doc[n - 1]
        W, H = page.rect.width, page.rect.height
        parts = [("L", fitz.Rect(0, 0, W / 2, H)), ("R", fitz.Rect(W / 2, 0, W, H))] if a.split else [("", None)]
        for side, clip in parts:
            pid = f"{a.prefix}-{n:04d}{side}"
            if os.path.exists(os.path.join(a.out, "flags", pid + ".json")):
                continue
            img300 = os.path.join(a.out, "img", pid + ".png")
            page.get_pixmap(dpi=300, clip=clip, colorspace=fitz.csGRAY).save(img300)
            page.get_pixmap(dpi=60, clip=clip, colorspace=fitz.csGRAY).pil_save(os.path.join(a.out, "view", pid + ".jpg"), quality=60)
            png220 = page.get_pixmap(dpi=220, clip=clip).tobytes("png")
            A = ocr_server(a.url, a.model, png220)
            open(os.path.join(a.out, "text", pid + ".txt"), "w", encoding="utf-8").write(A + "\n")
            B = ocr_server(a.url2, a.model2, png220) if a.url2 else None
            T = tesseract_words(img300)

            toks = tokens_with_seps(A)
            widx = [i for i, t in enumerate(toks) if not t.isspace()]
            aw = [toks[i] for i in widx]
            an = [norm(t) for t in aw]
            mT = align(an, [norm(t["text"]) for t in T])
            bw = B.split() if B else []
            mB = align(an, [norm(t) for t in bw]) if B else {}

            flags = []
            for k, tok in enumerate(aw):
                w = core(tok)
                if not w or not re.search(r"[A-Za-zÀ-ÿæœÆŒ]", w):
                    continue
                if len(w) <= 2 and not (k in mB and core(bw[mB[k]]) != w):
                    continue                      # single letters of the lunar tables, "et", "in": nothing to decide
                reasons, cands = [], [w]
                def known(x):
                    return bool(lex) and x.lower() in lex.get(norm(x), ())
                if k in mB:
                    wb = core(bw[mB[k]])
                    if wb and wb != w:
                        reasons.append("readings differ"); cands.append(wb)
                if k in mT:
                    wt = core(T[mT[k]]["text"])
                    # tesseract is weak on accents and æ: trust it only for letters, and only when it points at a checked word
                    # tesseract misreads æ/œ ("vite", "Másculze"): for words with æ/œ ignore differences in a, e, s, z only
                    lig = any(c in "æœÆŒ" for c in w)
                    sk = lambda x: re.sub("[aesz]", "", norm(x)) if lig else norm(x)
                    if sk(wt) != sk(w) and (not known(w) or known(wt)):
                        reasons.append("letters differ (tesseract)"); cands.append(wt)
                elif T and not known(w):
                    reasons.append("not found by tesseract")
                if re.search(r"[^\x00-\x7FÀ-ÿæœÆŒǽǼ\-'’]", w):
                    reasons.append("non-Latin characters")                 # e.g. dots.ocr writing Chinese inside a word
                prev_hyph = k > 0 and aw[k - 1].endswith("-")
                hyph = tok.endswith("-") or prev_hyph
                cap_vowel = w[:1] in "AEIOUÆŒ" and syllables(w) == 3      # accent would fall on a capital: not printed
                if (not hyph and not w.isupper() and not cap_vowel and not known(w) and not any(c in ACC for c in w)
                        and syllables(w) >= 3 and len(w) > 3):
                    reasons.append("long word without accent")
                if lex and not hyph:
                    ks = lex.get(norm(w))
                    if ks and w.lower() not in ks:
                        reasons.append("differs from checked text"); cands += sorted(ks)[:2]
                    elif ks and not any(c in ACC for c in w) and any(any(c in ACC for c in x) for x in ks) and w[:1].islower():
                        # checked text has this word both with and without an accent: look at the page
                        reasons.append("accent varies in checked text"); cands += sorted(x for x in ks if x != w.lower())[:2]
                if reasons:
                    box = T[mT[k]]["box"] if k in mT else None
                    if box is None and T:
                        prv = next((T[mT[j]]["box"] for j in range(k - 1, max(-1, k - 6), -1) if j in mT), None)
                        nxt = next((T[mT[j]]["box"] for j in range(k + 1, min(len(aw), k + 6)) if j in mT), None)
                        if prv and nxt and abs(prv[1] - nxt[1]) < 80:          # same line: the gap between them
                            box = [min(prv[2], nxt[0]), min(prv[1], nxt[1]), max(prv[2], nxt[0]), max(prv[3], nxt[3])]
                        elif prv or nxt:                                       # line start or end: widen around the neighbour
                            b = prv or nxt
                            box = [max(0, b[0] - 400), b[1], b[2] + 400, b[3]]
                    seen = []
                    for c in cands:
                        if c not in seen:
                            seen.append(c)
                    flags.append(dict(tok=widx[k], word=w, cands=seen, why=reasons, box=box))
            json.dump(dict(page=pid, img=img300, n_words=len(aw), flags=flags),
                      open(os.path.join(a.out, "flags", pid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            print(f"{pid}: {len(aw)} words, {len(flags)} flagged", flush=True)

# ---------- step 2 ----------
LEARNED = os.path.join(HERE, "learned.json")      # corrections Claude has confirmed, reused on later books

def load_learned():
    return json.load(open(LEARNED, encoding="utf-8")) if os.path.exists(LEARNED) else {}

CONFUSE = [("l", "t"), ("t", "l"), ("u", "n"), ("n", "u"), ("c", "e"), ("e", "c"), ("rn", "m"), ("m", "rn"),
           ("li", "h"), ("h", "li"), ("i", "l"), ("l", "i"), ("f", "s"), ("s", "f"), ("b", "h"), ("h", "b"), ("o", "e"), ("e", "o")]

def auto_fix(fl, lex):
    """A safe automatic correction, or None. Needs two independent agreements: the checked-word list AND Tesseract."""
    w = fl["word"]
    if not lex:
        return None
    tess = [c for c in fl["cands"][1:] if not c.startswith("#")]
    def unique_form(n):
        ks = lex.get(n)
        return next(iter(ks)) if ks and len(ks) == 1 else None
    def restore_case(x):
        return x[:1].upper() + x[1:] if w[:1].isupper() else x
    nw = norm(w)
    # 1. non-Latin junk inside the word (Abb不大is): Tesseract's reading, if it is a checked word with one spelling
    if re.search(r"[^\x00-\x7FÀ-ÿæœÆŒǽǼ\-'’]", w):
        for t in tess:
            f = unique_form(norm(t))
            if f:
                return restore_case(f)
        return None
    if "differs from checked text" in fl["why"] or "accent varies in checked text" in fl["why"]:
        return None                                   # the checked text itself has two forms: a human must look
    # 2. right letters, accent missing or wrong: the one checked spelling (Tesseract agrees on the letters)
    f = unique_form(nw)
    if f and f != w.lower() and (not tess or any(norm(t) == nw for t in tess)):
        return restore_case(f)
    # 3. one typical misread letter (Abbális -> Abbátis): not a real word, exactly one checked word one swap away,
    #    and Tesseract read that word's letters
    if nw not in lex:
        hits = set()
        for a_, b_ in CONFUSE:
            for m in re.finditer(re.escape(a_), nw):
                v = nw[:m.start()] + b_ + nw[m.end():]
                if v in lex:
                    hits.add(v)
        if len(hits) == 1:
            v = hits.pop(); f = unique_form(v)
            if f and any(norm(t) == v for t in tess):
                return restore_case(f)
    return None

def sheets(a):
    """One row per GROUP of identical cases (same reading, same alternatives): up to 6 crops side by side.
    Claude answers a group once instead of every occurrence. Cases already settled in learned.json are fixed
    automatically when the draft word is not a real (checked) word and Tesseract's letters agree."""
    sd = os.path.join(a.out, "sheets"); os.makedirs(sd, exist_ok=True)
    learned = load_learned()
    lex = {}
    lexf = a.lexicon or os.path.join(HERE, "known.txt")
    if os.path.exists(lexf):
        for x in open(lexf, encoding="utf-8"):
            x = x.strip()
            if x:
                lex.setdefault(norm(x), set()).add(x.lower())
    groups, auto = {}, []
    decided = json.load(open(os.path.join(a.out, "decisions.json"), encoding="utf-8")) if os.path.exists(os.path.join(a.out, "decisions.json")) else {}
    splitset = set(json.load(open(os.path.join(a.out, "split.json"), encoding="utf-8"))) if os.path.exists(os.path.join(a.out, "split.json")) else set()
    for f in sorted(os.listdir(os.path.join(a.out, "flags"))):
        d = json.load(open(os.path.join(a.out, "flags", f), encoding="utf-8"))
        for fl in d["flags"]:
            w = fl["word"]
            if f'{d["page"]}|{fl["tok"]}' in decided:
                continue
            if w in learned and "non-Latin characters" not in fl["why"] and any(norm(c) == norm(learned[w]) for c in fl["cands"][1:]):
                auto.append(dict(page=d["page"], tok=fl["tok"], old=w, new=learned[w], box=fl["box"], img=d["img"], how="learned"))
                continue
            af = auto_fix(fl, lex)
            if af and af != w:
                auto.append(dict(page=d["page"], tok=fl["tok"], old=w, new=af, box=fl["box"], img=d["img"], how="rule"))
                continue
            key = (w, tuple(fl["cands"][1:3])) + ((d["page"], fl["tok"]) if f'{d["page"]}|{fl["tok"]}' in splitset else ())
            groups.setdefault(key, []).append((d["page"], d["img"], fl))
    keys = sorted(groups, key=lambda k: (-len(groups[k]), k[0]))
    index, per, cellw, cellh = {}, 30, 1600, 170
    F, Fs = font(34), font(22)
    for s0 in range(0, len(keys), per):
        chunk = keys[s0:s0 + per]
        sheet = Image.new("L", (cellw, cellh * len(chunk)), 255)
        dr = ImageDraw.Draw(sheet)
        for r, key in enumerate(chunk):
            num = s0 + r + 1
            occ = groups[key]
            index[num] = dict(word=key[0], cands=occ[0][2]["cands"], items=[dict(page=p, tok=fl["tok"]) for p, _, fl in occ])
            y = r * cellh
            dr.text((8, y + 10), f"{num}", fill=0, font=F)
            x = 80
            for p, img, fl in occ[:6]:
                if not fl["box"]:
                    continue
                x0, y0, x1, y1 = fl["box"]
                im = Image.open(img)
                crop = im.crop((max(0, x0 - 25), max(0, y0 - 25), min(im.width, x1 + 25), min(im.height, y1 + 25)))
                crop.thumbnail((230, cellh - 50))
                sheet.paste(crop, (x, y + 5)); x += crop.width + 12
                if x > 900:
                    break
            dr.text((80, y + cellh - 40), f"×{len(occ)}  ·  " + "; ".join(occ[0][2]["why"]), fill=90, font=Fs)
            dr.text((960, y + 10), "  |  ".join(occ[0][2]["cands"][:4]), fill=0, font=F)
            dr.line((0, y + cellh - 1, cellw, y + cellh - 1), fill=180)
        sheet.save(os.path.join(sd, f"sheet-{s0 // per + 1:03d}.png"))
    # a spot-check sheet: 1 in 10 automatic fixes (at least 20), so Claude can confirm the rules are behaving
    import random
    random.seed(1)
    samp = [x for x in auto if x.get("box")]
    samp = random.sample(samp, min(len(samp), max(20, len(samp) // 10), 60)) if samp else []
    if samp:
        sh = Image.new("L", (cellw, 110 * len(samp)), 255); dr = ImageDraw.Draw(sh)
        for r, x in enumerate(samp):
            x0, y0, x1, y1 = x["box"]; im = Image.open(x["img"])
            crop = im.crop((max(0, x0 - 25), max(0, y0 - 25), min(im.width, x1 + 25), min(im.height, y1 + 25)))
            crop.thumbnail((500, 100)); sh.paste(crop, (80, r * 110 + 5))
            dr.text((8, r * 110 + 10), f"A{r + 1}", fill=0, font=Fs)
            dr.text((700, r * 110 + 30), f'{x["old"]}  →  {x["new"]}', fill=0, font=F)
            dr.line((0, r * 110 + 109, cellw, r * 110 + 109), fill=180)
        sh.save(os.path.join(sd, "auto-check.png"))
    for x in auto:
        x.pop("img", None); x.pop("box", None)
    json.dump(dict(groups=index, auto=auto), open(os.path.join(sd, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    n_occ = sum(len(v) for v in groups.values())
    print(f"{n_occ} flagged words in {len(keys)} groups on {(len(keys) + per - 1) // per} sheets; {len(auto)} fixed automatically (spot-check: sheets/auto-check.png)")
    print("Answer format: one line per group number, e.g. '12 Abbátis' or '13 ok'. If the crops in one group are NOT all the same word, write '14 split' and that group is shown again one by one next time.")

# ---------- step 3 ----------
def apply(a):
    idx = json.load(open(os.path.join(a.out, "sheets", "index.json"), encoding="utf-8"))
    groups, learned = idx["groups"], load_learned()
    dpath, spath = os.path.join(a.out, "decisions.json"), os.path.join(a.out, "split.json")
    decided = json.load(open(dpath, encoding="utf-8")) if os.path.exists(dpath) else {}
    splitset = set(json.load(open(spath, encoding="utf-8"))) if os.path.exists(spath) else set()
    for it in idx.get("auto", []):
        decided.setdefault(f'{it["page"]}|{it["tok"]}', it["new"])
    n_ans = 0
    for line in (open(a.answers, encoding="utf-8") if os.path.exists(a.answers) else []):
        m = re.match(r"\s*#?(\d+)\s+(.+?)\s*$", line)
        if not m:
            continue
        g = groups.get(m.group(1))
        if not g:
            print("unknown number", m.group(1)); continue
        ans = m.group(2); n_ans += 1
        if ans.lower() == "split":
            splitset |= {f'{it["page"]}|{it["tok"]}' for it in g["items"]}; continue
        word = g["word"] if ans.lower() == "ok" else ans
        for it in g["items"]:
            decided[f'{it["page"]}|{it["tok"]}'] = word
        if word != g["word"] and not re.search(r"[^\x00-\x7FÀ-ÿæœÆŒǽǼ\-'’]", g["word"]) and len(g["items"]) >= 1:
            learned[g["word"]] = word
    json.dump(decided, open(dpath, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump(sorted(splitset), open(spath, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(learned, open(LEARNED, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    os.makedirs(os.path.join(a.out, "final"), exist_ok=True)
    words = {}
    for f in os.listdir(os.path.join(a.out, "flags")):
        d = json.load(open(os.path.join(a.out, "flags", f), encoding="utf-8"))
        for fl in d["flags"]:
            words[f'{d["page"]}|{fl["tok"]}'] = fl["word"]
    left = 0
    for f in sorted(os.listdir(os.path.join(a.out, "text"))):
        pid = f[:-4]
        toks = tokens_with_seps(open(os.path.join(a.out, "text", f), encoding="utf-8").read())
        for key, new in decided.items():
            p_, t_ = key.rsplit("|", 1)
            if p_ != pid:
                continue
            t_ = int(t_); old = words.get(key)
            if old and old in toks[t_]:
                toks[t_] = toks[t_].replace(old, new, 1)
        open(os.path.join(a.out, "final", f), "w", encoding="utf-8").write("".join(toks))
    for f in os.listdir(os.path.join(a.out, "flags")):
        d = json.load(open(os.path.join(a.out, "flags", f), encoding="utf-8"))
        left += sum(1 for fl in d["flags"] if f'{d["page"]}|{fl["tok"]}' not in decided)
    print(f"{n_ans} answers applied; {len(decided)} words decided; {left} flagged words still open (run 'sheets' again for them)")
    print("corrected texts in", os.path.join(a.out, "final"))

def merge(a):
    """Add decisions Claude sent as a file (keyed by page and word position, so sheet numbers don't matter)."""
    x = json.load(open(a.file, encoding="utf-8"))
    dpath, spath = os.path.join(a.out, "decisions.json"), os.path.join(a.out, "split.json")
    decided = json.load(open(dpath, encoding="utf-8")) if os.path.exists(dpath) else {}
    splitset = set(json.load(open(spath, encoding="utf-8"))) if os.path.exists(spath) else set()
    decided.update(x.get("decisions", {})); splitset |= set(x.get("split", []))
    json.dump(decided, open(dpath, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump(sorted(splitset), open(spath, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"{len(x.get('decisions', {}))} decisions merged; {len(decided)} words decided in total. Now run: sheets out/")

def fixboxes(a):
    """Find each flagged word on its page again with Tesseract, by closest spelling (free, local). Run before 'sheets'."""
    fixed = 0
    for f in sorted(os.listdir(os.path.join(a.out, "flags"))):
        fp = os.path.join(a.out, "flags", f); d = json.load(open(fp, encoding="utf-8"))
        if not d["flags"]:
            continue
        T = tesseract_words(d["img"])
        TN = [norm(t["text"]) for t in T]
        for fl in d["flags"]:
            nw = norm(fl["word"])
            if not nw:
                continue
            best, br = None, 0.0
            for t, tn in zip(T, TN):
                r = difflib.SequenceMatcher(None, nw, tn).ratio()
                if fl.get("box") and r > 0:
                    dy = abs(t["box"][1] - fl["box"][1])
                    r -= min(dy, 2000) / 20000            # prefer the old neighbourhood when two match equally
                if r > br:
                    best, br = t, r
            if best and br >= 0.6 and best["box"] != fl.get("box"):
                fl["box"] = best["box"]; fixed += 1
        json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print(f, flush=True)
    print(f"{fixed} word positions corrected")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    for x in ("pdf", "prefix"): r.add_argument(x)
    r.add_argument("first", type=int); r.add_argument("last", type=int); r.add_argument("out")
    r.add_argument("--split", action="store_true"); r.add_argument("--lexicon")
    r.add_argument("--url", default="http://localhost:1235/v1"); r.add_argument("--model", default="local")
    r.add_argument("--url2"); r.add_argument("--model2", default="local")
    s = sp.add_parser("sheets"); s.add_argument("out"); s.add_argument("--lexicon")
    ap = sp.add_parser("apply"); ap.add_argument("out"); ap.add_argument("answers")
    fb = sp.add_parser("fixboxes"); fb.add_argument("out")
    mg = sp.add_parser("merge"); mg.add_argument("out"); mg.add_argument("file")
    a = p.parse_args()
    {"run": run, "sheets": sheets, "apply": apply, "fixboxes": fixboxes, "merge": merge}[a.cmd](a)
