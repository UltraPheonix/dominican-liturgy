#!/usr/bin/env python3
"""Careful page OCR of the 1909 Breviary for site use.

Goals (Joseph: "perfect"):
  - tessdata_best Latin
  - 400 dpi grayscale + autocontrast/sharpen
  - two-column split at the gutter (left column, then right)
  - per-word confidence (TSV); pages with weak words are flagged
  - hyphen rejoining; Latin drop-cap / ligature cleanup
  - optional user-words lexicon
  - resumable; writes after every page into tools/b09/ocr_json/perfect/

This is still machine OCR. Low-confidence pages MUST be eye-checked against
the page image before a day goes live on the site.
"""
from __future__ import annotations

import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import pymupdf as fitz
from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "perfect"
PDF = {
    1: Path(os.environ.get("B09_V1", "/tmp/b09/v1.pdf")),
    2: Path(os.environ.get("B09_V2", "/tmp/b09/v2.pdf")),
}
TESSDATA = os.environ.get("B09_TESSDATA", "/tmp/tessdata_best")
DPI = int(os.environ.get("B09_DPI", "400"))
WORKERS = int(os.environ.get("B09_WORKERS", "3"))
CONF_WEAK = float(os.environ.get("B09_CONF_WEAK", "70"))
USER_WORDS = Path(os.environ.get("B09_USER_WORDS", str(ROOT / "lat.user-words")))

# High-frequency liturgical openers mangled by ornamental drop-caps.
DROP_CAP_FIXES = [
    (re.compile(r"(?mi)^Uj?ESU.?MUS\b"), "Quæsumus"),
    (re.compile(r"(?mi)^Q\s*\n\s*U[/\\]?[EÆAE]SUMUS\b"), "Quæsumus"),
    (re.compile(r"(?mi)^AJESTATEM\b"), "Majestatem"),
    (re.compile(r"(?mi)^AIESTATEM\b"), "Majestatem"),
    (re.compile(r"(?mi)^M\s*\n\s*AJESTATEM\b"), "Majestatem"),
    # Drop-cap letter left on its own line after the stem was already fixed
    (re.compile(r"(?mi)^(Majestatem\b.*)\nM\s+"), r"\1\n"),
    (re.compile(r"(?mi)^INIS\s+legis\b"), "Finis legis"),
    (re.compile(r"(?mi)^EUS\s*:"), "Deus :"),
    (re.compile(r"(?mi)^MNIPOTENS\b"), "Omnipotens"),
    (re.compile(r"(?mi)^RATIO\b"), "Oratio"),
]


def gutter_x(page: fitz.Page) -> float:
    W = page.rect.width
    words = page.get_text("words")
    if not words:
        return W / 2
    best = None
    for x in range(int(W * 0.38), int(W * 0.62)):
        c = sum(1 for w in words if w[0] < x < w[2])
        if best is None or c < best[0] or (c == best[0] and abs(x - W / 2) < abs(best[1] - W / 2)):
            best = (c, x)
    return float(best[1])


def rejoin_hyphens(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + ("\n" if text.strip() else "")


_LEXICON: set[str] | None = None


def lexicon() -> set[str]:
    global _LEXICON
    if _LEXICON is None:
        path = ROOT / "lat.lexicon"
        if path.exists():
            _LEXICON = {ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()}
        else:
            _LEXICON = set()
    return _LEXICON


def _fold_token(w: str) -> str:
    import unicodedata

    w = w.lower().replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe").replace("j", "i")
    return "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn")


def lexicon_fix_token(w: str) -> str:
    """Replace a token only when a systematic OCR edit lands in the Latin lexicon."""
    if len(w) < 4:
        return w
    known = lexicon()
    if not known or _fold_token(w) in known:
        return w
    opts = []
    if re.search(r"z", w, re.I):
        opts = [
            re.sub("z", "æ", w),
            re.sub("Z", "Æ", re.sub("z", "æ", w)),
            re.sub(r"(?i)ze", "æ", w),
            re.sub(r"(?i)^z", "ae", w),
            re.sub(r"(?i)^z", "æ", w),
        ]
    # "seeculum" / "eeternum": doubled e standing for æ, only if that form is known.
    if "ee" in w.lower():
        opts.append(re.sub("ee", "æ", w, count=1))
        opts.append(re.sub("EE", "Æ", w, count=1))
        opts.append(re.sub("Ee", "Æ", w, count=1))
    for o in opts:
        if o != w and _fold_token(o) in known:
            return o
    return w


def lexicon_fix(text: str) -> str:
    return re.sub(r"[A-Za-zÀ-öø-ÿæœÆŒáéíóúÁÉÍÓÚ]+", lambda m: lexicon_fix_token(m.group(0)), text)


# Line-start drop-caps. The big letter is lost and the rest of the word is left.
# A stub that is itself a Latin word (Agnus, Deus) is restored only with the
# following words that identify the psalm or prayer.
_DROP_CAP = [
    (re.compile(r"(?m)^(ONSERVA)(\s+me\b)"), r"Conserva\2"),
    (re.compile(r"(?m)^(AUDATE)(\s)"), r"Laudate\2"),
    (re.compile(r"(?m)^(AUDA)(\s+(?:ánima|anima|Jer[uú]salem))"), r"Lauda\2"),
    (re.compile(r"(?m)^(UARE)(\s+fremu)"), r"Quare\2"),
    (re.compile(r"(?m)^(ORTAMUR)(\s+v)"), r"Hortamur\2"),
    (re.compile(r"(?m)^(ISERERE)(\s+mei\b)"), r"Miserere\2"),
    (re.compile(r"(?m)^(ONFITEBOR)(\s)"), r"Confitebor\2"),
    (re.compile(r"(?m)^(ONCEDE)(\s*,)"), r"Concede\2"),
    (re.compile(r"(?m)^(OMINE)(\s)"), r"Domine\2"),
    (re.compile(r"(?m)^(ANTATE)(\s+D[oó]min)"), r"Cantate\2"),
    (re.compile(r"(?m)^(AGNUS)(\s+D[oó]minus,\s+et\s+laud)"), r"Magnus\2"),
    (re.compile(r"(?m)^(RATIAM)(\s+tuam)"), r"Gratiam\2"),
    (re.compile(r"(?m)^(CCLESIAM)(\s+tuam)"), r"Ecclesiam\2"),
    (re.compile(r"(?m)^(MNES)(\s+siti)"), r"Omnes\2"),
    (re.compile(r"(?m)^(EUS)(\s+(?:jud[ií]cium|in\s+adjut|qui\s+nos))"), r"Deus\2"),
    (re.compile(r"(?m)^(ULTIFARIAM)\b"), "Multifariam"),
    (re.compile(r"(?m)^(PPARUIT|ppaRUuIT)\b"), "Apparuit"),
    (re.compile(r"(?m)^(EMENTO)(\s+D[oó]mine)"), r"Memento\2"),
    (re.compile(r"(?m)^(ONSOLAMINI)\b"), "Consolamini"),
    (re.compile(r"(?m)^(ONSURGE)\b"), "Consurge"),
    (re.compile(r"(?m)^(RUCTAVIT)(\s+cor)"), r"Eructavit\2"),
    (re.compile(r"(?m)^(UREM)(\s+tuam)"), r"Aurem\2"),
    (re.compile(r"(?m)^(?:1iXIT|ixXiT|XiT)(\s+D)"), r"Dixit\1"),
    (re.compile(r"(?m)^:NI(\s+Red)"), r"Veni\1"),
    (re.compile(r"(?m)^(Crus)(\s+Red)"), r"Jesu\2"),
    # The ornamental capital is gone and the stub is not itself a Latin word.
    (re.compile(r"(?m)^EUS\b"), "Deus"),
    (re.compile(r"(?m)^UIDAM\b"), "Quidam"),
    (re.compile(r"(?m)^RIMUM\b"), "Primum"),
    (re.compile(r"(?m)^TERNE\b"), "Aeterne"),
    (re.compile(r"(?m)^ATER(\s+noster\b)"), r"Pater\1"),
    (re.compile(r"(?m)^PERI(\s+D[oó]mine\b)"), r"Aperi\1"),
    (re.compile(r"(?m)^ONFITEOR\b"), "Confiteor"),
    (re.compile(r"(?m)^ENEDICTIONE\b"), "Benedictione"),
    (re.compile(r"(?m)^AM(\s+vero\b)"), r"Jam\1"),
]


# Printed page spans, checked against the re-OCR heads.
# Pars prior: rubrics, psalter, temporale through the spring, sanctorale
# from late November, commune, then the back-matter offices.
# Pars posterior: the same front, temporale from Trinity, sanctorale
# from mid-April, commune, then the same back matter.
SECTION_RANGES = {
    1: [
        (1, 40, "front"),
        (41, 84, "rubrics"),
        (85, 246, "psalter"),
        (247, 768, "temporale"),
        (769, 1331, "sanctorale"),
        (1332, 1479, "commune"),
        (1480, 1577, "supplement"),
    ],
    2: [
        (1, 38, "front"),
        (39, 80, "rubrics"),
        (81, 242, "psalter"),
        (243, 476, "temporale"),
        (477, 1139, "sanctorale"),
        (1140, 1287, "commune"),
        (1288, 1369, "supplement"),
    ],
}


def section_for(vol: int, pdf_page: int) -> str:
    for lo, hi, name in SECTION_RANGES.get(vol, []):
        if lo <= pdf_page <= hi:
            return name
    return "unknown"


def infer_running_head(text: str) -> str:
    """First short heading line, skipping a bare page number."""
    for ln in (text or "").splitlines()[:14]:
        s = ln.strip()
        letters = re.sub(r"[^A-Za-zÆŒæœÁÉÍÓÚáéíóú]", "", s)
        if len(letters) < 6:
            continue
        if sum(1 for c in letters if c.isupper()) / len(letters) < 0.72:
            continue
        if re.fullmatch(r"[IVXLCDM.\s*]+", s, re.I):
            continue
        return s[:120]
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    return lines[0][:120] if lines else ""


def _fix_colon_ae(text: str) -> str:
    """The æ ligature is often read as ':e'. A real colon before 'et' is kept."""
    known = lexicon()

    def in_lex(word: str) -> bool:
        # Reject scraps such as "aet", which is in the word list and would
        # turn the conjunction ":et" into "æt".
        folded = _fold_token(word)
        return bool(known) and len(folded) >= 4 and folded in known

    # æ read as "a" plus ":e" (la:etitia -> lætitia). Only when that word is known,
    # so "Octava:et…" stays a colon before the conjunction.
    def repl_a_colon(m: re.Match) -> str:
        trial = m.group(1) + "æ" + m.group(2)
        return trial if in_lex(trial) else m.group(0)

    text = re.sub(
        r"([A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]*)a:e([A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]*)",
        repl_a_colon,
        text,
    )

    # ultim:e, ætérn:e, hebdomad:e
    text = re.sub(
        r"(?<=[A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]):e(?![A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ])",
        "æ",
        text,
    )

    def repl_inword(m: re.Match) -> str:
        trial = m.group(0).replace(":e", "æ")
        return trial if in_lex(trial) else m.group(0)

    text = re.sub(r"[A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]*:e[A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]+", repl_inword, text)

    def repl_lead(m: re.Match) -> str:
        trial = "æ" + m.group(1)
        return trial if in_lex(trial) else m.group(0)

    text = re.sub(r":e([A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ]+)", repl_lead, text)
    # Remaining ':et' is the conjunction, sometimes glued to the next word.
    text = re.sub(r":et(?=[A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ])", ": et ", text)
    text = re.sub(r":et(?![A-Za-zÀ-ÿæœÆŒáéíóúÁÉÍÓÚ])", ": et", text)
    return text


def _strip_page_furniture(text: str) -> str:
    """Drop running heads that are only small-caps plus a page number."""
    kept = []
    for ln in text.splitlines():
        s = ln.strip()
        if (
            s
            and len(s) < 40
            and not any(c.islower() for c in s)
            and re.search(r"\d{2,4}\s*$", s)
            and not re.search(r"PSALM|ISA|LUC|JOAN|HEBR|CAP|DIE", s)
        ):
            continue
        kept.append(ln)
    return "\n".join(kept)


def latin_cleanup(text: str) -> str:
    """Conservative fixes for systematic OCR mistakes in this book."""
    # Column-rule / ornament noise
    text = re.sub(r"(?m)^[|oO]\s*[—–\-_]{2,}\s*", "", text)
    text = re.sub(r"(?m)^\|\s*", "", text)
    text = re.sub(r"\s+\|$", "", text, flags=re.M)
    text = re.sub(r"(?m)^[—–\-_]{2,}\s*$", "", text)
    text = _strip_page_furniture(text)

    # Italic "et" is read as ct / cet. The psalm mediant asterisk is read as €.
    text = re.sub(r"\bcet\b", "et", text)
    text = re.sub(r"\bCet\b", "Et", text)
    text = re.sub(r"\bct\b", "et", text)
    text = re.sub(r"\bCt\b", "Et", text)
    text = text.replace("€", "*")
    text = re.sub(r"\bcst\b", "est", text)
    text = re.sub(r"\bCst\b", "Est", text)
    text = re.sub(r"\bcjús\b", "ejús", text)
    text = re.sub(r"\bcjus\b", "ejus", text)
    text = re.sub(r"\bCjús\b", "Ejús", text)
    text = re.sub(r"\bCjus\b", "Ejus", text)
    text = re.sub(r"bencdict", "benedict", text)
    text = re.sub(r"qu[aeæ]?ssumus", "quæsumus", text)
    text = re.sub(r"quzesumus", "quæsumus", text)

    # Antiphona is printed "Ana." The n is read as fi, ii, h, or ri.
    text = re.sub(r"\b(?:Afia|Aiia|Aha|Aia|Aria)\b\.?", "Ana.", text)
    text = re.sub(r"[oó]dize\b", "ódiæ", text)
    text = re.sub(r"[OÓ]dize\b", "Ódiæ", text)
    text = _fix_colon_ae(text)

    for rx, rep in _DROP_CAP:
        text = rx.sub(rep, text)

    for rx, rep in DROP_CAP_FIXES:
        text = rx.sub(rep, text)

    # ü is almost always a misread plain u in this printing
    text = text.replace("ü", "u").replace("Ü", "U")

    # Common æ/œ failures (z / ce / ee stand-ins)
    replacements = [
        (r"\bhzec\b", "hæc"),
        (r"\bhæec\b", "hæc"),
        (r"\bhaec\b", "hæc"),
        (r"\bHaec\b", "Hæc"),
        (r"\btuze\b", "tuæ"),
        (r"\btuæe\b", "tuæ"),
        (r"\bquz\b", "quæ"),
        (r"\bquæe\b", "quæ"),
        (r"\bquae\b", "quæ"),
        (r"\bccelum\b", "cœlum"),
        (r"\bcceli\b", "cœli"),
        (r"\bEcclésice\b", "Ecclesiæ"),
        (r"\bEcclesice\b", "Ecclesiæ"),
        (r"\bEcclésize\b", "Ecclesiæ"),
        (r"\bEcclesize\b", "Ecclesiæ"),
        (r"\bGalilzeze\b", "Galilææ"),
        (r"\bGalilæe\b", "Galilææ"),
        (r"\bGalilee\b", "Galilææ"),
        (r"\bAndriam\b", "Andréam"),
        (r"\bprzedicátor\b", "prædicátor"),
        (r"\bprzedicator\b", "prædicator"),
        (r"\btrophazeum\b", "trophæum"),
        (r"\bczelum\b", "cœlum"),
        (r"\bVeníte\s+ost\s+me\b", "Veníte post me"),
        (r"\bVenite\s+ost\s+me\b", "Venite post me"),
        (r"\bfáciam\s+vas\s+fíeri\b", "fáciam vos fíeri"),
        (r"\bfaciam\s+vas\s+fieri\b", "faciam vos fieri"),
    ]
    for pat, rep in replacements:
        text = re.sub(pat, rep, text)

    # Collapse leftover blank lines from ornament stripping
    text = re.sub(r"\n{3,}", "\n\n", text)
    return lexicon_fix(text)


def preprocess_png(png: Path) -> None:
    im = Image.open(png)
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Sharpness(im).enhance(1.25)
    im.save(png)


def parse_tsv(tsv: str) -> list[tuple[float, str]]:
    out = []
    for line in tsv.splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) < 12:
            continue
        try:
            conf = float(parts[10])
        except ValueError:
            continue
        word = parts[11]
        if word.strip() and conf >= 0:
            out.append((conf, word))
    return out


def ocr_image(png: Path) -> tuple[str, list[tuple[float, str]], str]:
    """Return (text, [(conf, word), ...], stderr)."""
    env = dict(os.environ)
    env["OMP_THREAD_LIMIT"] = "1"
    base = png.with_suffix("")
    cmd = [
        "tesseract",
        str(png),
        str(base),
        "-l",
        "lat",
        "--psm",
        "4",
        "--dpi",
        str(DPI),
        "--tessdata-dir",
        TESSDATA,
        "-c",
        "tessedit_create_tsv=1",
        "-c",
        "tessedit_create_txt=1",
    ]
    if USER_WORDS.exists():
        cmd.extend(["--user-words", str(USER_WORDS)])
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    txt_path = Path(str(base) + ".txt")
    tsv_path = Path(str(base) + ".tsv")
    text = txt_path.read_text(encoding="utf-8", errors="replace") if txt_path.exists() else ""
    confs = parse_tsv(tsv_path.read_text(encoding="utf-8", errors="replace")) if tsv_path.exists() else []
    return text, confs, (r.stderr or "")


def ocr_page(args) -> dict:
    pdf_path, vol, pdf_page = args  # pdf_page 1-based
    t0 = time.time()
    doc = fitz.open(pdf_path)
    page = doc[pdf_page - 1]
    W, H = page.rect.width, page.rect.height

    # blank / nearly blank page
    pix0 = page.get_pixmap(dpi=72, colorspace=fitz.csGRAY)
    mean = sum(pix0.samples) / max(len(pix0.samples), 1)
    if mean > 250:
        doc.close()
        return {
            "volume": vol,
            "pdf_page": pdf_page,
            "method": "blank",
            "text": "",
            "chars": 0,
            "mean_conf": None,
            "weak_words": [],
            "weak_pct": 0.0,
            "needs_eye_check": False,
            "secs": round(time.time() - t0, 2),
            "note": "Nearly white page",
        }

    mid = gutter_x(page)
    texts = []
    confs = []
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for i, clip in enumerate(
            (fitz.Rect(0, 0, mid + 1, H), fitz.Rect(mid - 1, 0, W, H))
        ):
            pix = page.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, clip=clip)
            png = td / f"c{i}.png"
            pix.save(png)
            preprocess_png(png)
            text, c, err = ocr_image(png)
            texts.append(text)
            confs.extend(c)

    doc.close()
    body = rejoin_hyphens("\n".join(t.strip() for t in texts if t.strip()))
    body = latin_cleanup(body)
    weak = [(round(c, 1), w) for c, w in confs if c < CONF_WEAK]
    mean_conf = round(statistics.mean(c for c, _ in confs), 2) if confs else None
    weak_pct = round(100.0 * len(weak) / max(len(confs), 1), 2)
    # Flag for eye-check: many weak words, or very short body on a non-blank page
    needs = weak_pct >= 12.0 or (len(body) < 200 and mean < 245) or (mean_conf is not None and mean_conf < 75)
    return {
        "volume": vol,
        "pdf_page": pdf_page,
        "method": "tesseract_best_lat_cols",
        "dpi": DPI,
        "gutter": round(mid, 1),
        "text": body,
        "chars": len(body),
        "word_count": len(confs),
        "mean_conf": mean_conf,
        "weak_pct": weak_pct,
        "weak_words": weak[:40],
        "needs_eye_check": needs,
        "secs": round(time.time() - t0, 2),
    }


def page_path(vol: int, pdf_page: int) -> Path:
    return OUT / f"v{vol}" / f"{pdf_page:04d}.json"


def load_done(vol: int) -> set[int]:
    d = OUT / f"v{vol}"
    if not d.exists():
        return set()
    return {int(p.stem) for p in d.glob("*.json")}


def write_page(rec: dict) -> None:
    path = page_path(rec["volume"], rec["pdf_page"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def refresh_manifest(vol: int) -> dict:
    d = OUT / f"v{vol}"
    pages = sorted(d.glob("*.json"))
    stats = {
        "volume": vol,
        "pages_done": len(pages),
        "pages_total": fitz.open(PDF[vol]).page_count,
        "blank": 0,
        "needs_eye_check": 0,
        "mean_conf_avg": None,
        "chars": 0,
        "dpi": DPI,
        "method": "tesseract_best_lat_cols",
    }
    confs = []
    for p in pages:
        rec = json.loads(p.read_text(encoding="utf-8"))
        stats["chars"] += rec.get("chars") or 0
        if rec.get("method") == "blank":
            stats["blank"] += 1
        if rec.get("needs_eye_check"):
            stats["needs_eye_check"] += 1
        if rec.get("mean_conf") is not None:
            confs.append(rec["mean_conf"])
    if confs:
        stats["mean_conf_avg"] = round(statistics.mean(confs), 2)
    (OUT / f"v{vol}_status.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    return stats


def run_volume(vol: int, first: int | None = None, last: int | None = None) -> None:
    pdf = PDF[vol]
    if not pdf.exists():
        raise SystemExit(f"missing {pdf}")
    if not (Path(TESSDATA) / "lat.traineddata").exists():
        raise SystemExit(f"missing {TESSDATA}/lat.traineddata")
    n = fitz.open(pdf).page_count
    lo = first or 1
    hi = last or n
    done = load_done(vol)
    todo = [p for p in range(lo, hi + 1) if p not in done]
    print(
        f"v{vol}: OCR {len(todo)} pages ({lo}-{hi}), skip {len(done & set(range(lo, hi + 1)))}, "
        f"workers={WORKERS}, dpi={DPI}, tessdata={TESSDATA}",
        flush=True,
    )
    if not todo:
        print(refresh_manifest(vol), flush=True)
        return

    t0 = time.time()
    finished = 0
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(ocr_page, (str(pdf), vol, p)): p for p in todo}
        for fut in as_completed(futs):
            rec = fut.result()
            write_page(rec)
            finished += 1
            if finished % 10 == 0 or finished == len(todo):
                rate = finished / max(time.time() - t0, 1)
                eta = (len(todo) - finished) / max(rate, 1e-6)
                print(
                    f"  v{vol}: {finished}/{len(todo)} "
                    f"last=p{rec['pdf_page']} chars={rec['chars']} "
                    f"conf={rec.get('mean_conf')} weak%={rec.get('weak_pct')} "
                    f"eye={rec.get('needs_eye_check')} "
                    f"{rate:.2f} p/s eta={eta/60:.1f}m",
                    flush=True,
                )
            if finished % 50 == 0:
                refresh_manifest(vol)
    print(refresh_manifest(vol), flush=True)


def assemble_volume_json(vol: int) -> None:
    """Build perfect/v{n}.json from per-page files for organize.py."""
    d = OUT / f"v{vol}"
    pages = []
    for p in sorted(d.glob("*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        pages.append(
            {
                "pdf_page": rec["pdf_page"],
                "book_page": None,
                "section": section_for(vol, rec["pdf_page"]),
                "running_head": infer_running_head(rec.get("text") or ""),
                "text": rec.get("text") or "",
                "method": rec.get("method"),
                "chars": rec.get("chars") or 0,
                "mean_conf": rec.get("mean_conf"),
                "weak_pct": rec.get("weak_pct"),
                "needs_eye_check": rec.get("needs_eye_check"),
                "weak_words": rec.get("weak_words") or [],
            }
        )
    out = {
        "volume": vol,
        "label": "Pars prior" if vol == 1 else "Pars posterior",
        "source": {
            "ocr": "tesseract tessdata_best lat, 400dpi, autocontrast, two-column, latin cleanup",
            "page_count": len(pages),
        },
        "stats": json.loads((OUT / f"v{vol}_status.json").read_text()) if (OUT / f"v{vol}_status.json").exists() else {},
        "pages": pages,
    }
    from collections import Counter

    tally = Counter(p["section"] for p in pages)
    out["stats"]["by_section"] = dict(tally)
    path = OUT / f"v{vol}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {path} ({path.stat().st_size // 1024} KB) {dict(tally)}", flush=True)


def postpass_volume(vol: int) -> None:
    """Re-apply Latin cleanup to pages already written (safe while OCR is appending new pages)."""
    d = OUT / f"v{vol}"
    if not d.exists():
        return
    n = 0
    for p in sorted(d.glob("*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        raw = rec.get("text") or ""
        if not raw:
            continue
        fixed = latin_cleanup(raw)
        if fixed != raw:
            rec["text"] = fixed
            rec["chars"] = len(fixed)
            p.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            n += 1
    print(f"v{vol}: lexicon postpass rewrote {n} pages", flush=True)


def main(argv: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    if len(argv) >= 2 and argv[1] == "fix":
        vols = [int(x) for x in argv[2:]] or [1, 2]
        for v in vols:
            postpass_volume(v)
        return
    if len(argv) >= 2 and argv[1] == "assemble":
        vols = [int(x) for x in argv[2:]] or [1, 2]
        for v in vols:
            assemble_volume_json(v)
        return
    if len(argv) == 1:
        jobs = [(1, None, None), (2, None, None)]
    elif len(argv) == 2:
        jobs = [(int(argv[1]), None, None)]
    else:
        jobs = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for vol, a, b in jobs:
        run_volume(vol, a, b)
        assemble_volume_json(vol)


if __name__ == "__main__":
    main(sys.argv)
