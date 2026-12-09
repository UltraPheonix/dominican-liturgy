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
    if not re.search(r"z", w, re.I):
        return w
    opts = [
        re.sub("z", "æ", w),
        re.sub("Z", "Æ", re.sub("z", "æ", w)),
        re.sub(r"(?i)ze", "æ", w),
        re.sub(r"(?i)^z", "ae", w),
        re.sub(r"(?i)^z", "æ", w),
    ]
    for o in opts:
        if o != w and _fold_token(o) in known:
            return o
    return w


def lexicon_fix(text: str) -> str:
    return re.sub(r"[A-Za-zÀ-öø-ÿæœÆŒáéíóúÁÉÍÓÚ]+", lambda m: lexicon_fix_token(m.group(0)), text)


def latin_cleanup(text: str) -> str:
    """Conservative fixes for systematic OCR mistakes in this book."""
    # Column-rule / ornament noise
    text = re.sub(r"(?m)^[|oO]\s*[—–\-_]{2,}\s*", "", text)
    text = re.sub(r"(?m)^\|\s*", "", text)
    text = re.sub(r"\s+\|$", "", text, flags=re.M)
    text = re.sub(r"(?m)^[—–\-_]{2,}\s*$", "", text)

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
                "section": "unknown",
                "running_head": (rec.get("text") or "").splitlines()[0][:120] if rec.get("text") else "",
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
    path = OUT / f"v{vol}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {path} ({path.stat().st_size // 1024} KB)", flush=True)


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
