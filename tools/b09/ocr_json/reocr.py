#!/usr/bin/env python3
"""Re-OCR pages of the 1909 Breviary into the organized JSON (resumable).

Usage:
  python3 tools/b09/ocr_json/reocr.py            # both volumes, all pages
  python3 tools/b09/ocr_json/reocr.py 1          # volume 1 only
  python3 tools/b09/ocr_json/reocr.py 1 1 200    # volume 1, pdf pages 1..200
  B09_WORKERS=4 python3 tools/b09/ocr_json/reocr.py

Only pages whose current method is not tesseract_lat (or --force) are done.
Writes progress into the volume JSON after every batch.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parent
PDF = {
    1: Path(os.environ.get("B09_V1", "/tmp/b09/v1.pdf")),
    2: Path(os.environ.get("B09_V2", "/tmp/b09/v2.pdf")),
}
WORKERS = int(os.environ.get("B09_WORKERS", "4"))
DPI = int(os.environ.get("B09_DPI", "300"))

SECTION_RULES = [
    (re.compile(r"RUBRIC|RUKRIC|RUBRICÆ|RUBRICAE", re.I), "rubrics"),
    (re.compile(r"PROPRIUM\s+SANCTORUM", re.I), "sanctorale"),
    (re.compile(r"COMMUNE\b", re.I), "commune"),
    (re.compile(
        r"ADVENTUS|NATIVITATE|EPIPHAN|SEPTUAGESIM|QUADRAGESIM|PASSIONE|RAMIS\s+PALM|"
        r"CENA\s+DOMINI|PARASCEVE|SABBATO\s+SANCTO|PASCH|ASCENSION|PENTECOST|"
        r"CORPUS\s+CHRISTI|TRINITAT|SACRATISSIMI\s+CORDIS",
        re.I,
    ), "temporale"),
    (re.compile(
        r"\bDIE\s+(?:[IVXLC]+|[0-9]+)\.?\s+(?:JAN|FEB|MART|APR|MAI|IUN|JUL|AUG|SEP|OCT|NOV|DEC)",
        re.I,
    ), "sanctorale"),
    (re.compile(
        r"AD\s+MATUTINUM|AD\s+LAUDES|AD\s+PRIMAM|AD\s+TERTIAM|AD\s+SEXTAM|"
        r"AD\s+NONAM|AD\s+VESPERAS|AD\s+COMPLETORIUM|PSALTER|FERIA\s+|DOMINICA\s+AD\s+",
        re.I,
    ), "psalter"),
    (re.compile(
        r"LITANI|SUFFRAG|OFFICIUM\s+B\.?\s*M|OFFICIUM\s+DEFUNCT|SEPTEM\s+PSALMI|"
        r"ORDO\s+AD\s+|BENEDICTIO|PRECES\b",
        re.I,
    ), "supplement"),
]
BOOK_PAGE_RE = re.compile(r"(?m)^\s*((?:[ivxlcdm]+\.?|[0-9]+(?:\*[0-9]*)?))\s*$", re.I)


def clean_text(t: str) -> str:
    t = t.replace("\u00ad", "")
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + ("\n" if t.strip() else "")


def running_head(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return ""
    for ln in lines[:4]:
        letters = re.sub(r"[^A-Za-zÆŒæœÁÉÍÓÚáéíóú]", "", ln)
        if len(letters) >= 8 and sum(1 for c in letters if c.isupper()) / len(letters) > 0.6:
            return ln
    return lines[0][:120]


def book_page(text: str, head: str):
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    for ln in lines[:6]:
        if BOOK_PAGE_RE.fullmatch(ln):
            return ln.rstrip(".")
    if head:
        m = re.search(r"(\d{1,4}\*?|[ivxlcdm]{1,8}\.?)\s*$", head, re.I)
        if m and len(m.group(1)) <= 6:
            return m.group(1).rstrip(".")
    return None


def classify_section(head: str, text: str, prev: str) -> str:
    probe = (head + "\n" + "\n".join(text.splitlines()[:8]))[:500]
    for rx, name in SECTION_RULES:
        if rx.search(probe):
            return name
    if prev and prev != "unknown":
        return prev
    if not head and len(text) < 200:
        return "front"
    return "unknown"


def ocr_one(args):
    """Worker: (pdf_path, pdf_page_1based, dpi) -> (pdf_page, text)."""
    pdf_path, pdf_page, dpi = args
    doc = fitz.open(pdf_path)
    i = pdf_page - 1
    pix = doc[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "p.png"
        pix.save(png)
        out = Path(td) / "o"
        env = dict(os.environ)
        env["OMP_THREAD_LIMIT"] = "1"
        r = subprocess.run(
            ["tesseract", str(png), str(out), "-l", "lat", "--psm", "1"],
            capture_output=True,
            text=True,
            env=env,
        )
        txt = Path(str(out) + ".txt")
        text = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else ""
    doc.close()
    return pdf_page, text, r.returncode


def recount(pages):
    def c(key):
        out = {}
        for p in pages:
            out[p[key]] = out.get(p[key], 0) + 1
        return dict(sorted(out.items(), key=lambda kv: (-kv[1], kv[0])))

    return {
        "pages": len(pages),
        "chars": sum(p["chars"] for p in pages),
        "empty": sum(1 for p in pages if p["chars"] == 0),
        "by_section": c("section"),
        "by_method": c("method"),
        "ocr_fallbacks": sum(1 for p in pages if p["method"] == "tesseract_lat"),
    }


def reocr_volume(vol: int, first: int | None = None, last: int | None = None, force: bool = False):
    path = ROOT / f"v{vol}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    pages = data["pages"]
    pdf = str(PDF[vol])
    lo = first or 1
    hi = last or pages[-1]["pdf_page"]
    todo = []
    for p in pages:
        n = p["pdf_page"]
        if n < lo or n > hi:
            continue
        if force or p.get("method") != "tesseract_lat":
            todo.append(n)
    print(f"v{vol}: re-OCR {len(todo)} pages ({lo}–{hi}) with {WORKERS} workers @ {DPI} dpi", flush=True)
    if not todo:
        return

    by_page = {p["pdf_page"]: p for p in pages}
    prev = "front"
    # keep previous section continuity from page before range
    if lo > 1:
        prev = by_page[lo - 1].get("section") or "front"

    batch = 0
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(ocr_one, (pdf, n, DPI)): n for n in todo}
        done = 0
        for fut in as_completed(futs):
            n, text, rc = fut.result()
            text = clean_text(text)
            head = running_head(text)
            # section from local head; fall back to previous finished page
            # approximate: use stored previous page section
            prev_sec = by_page[n - 1]["section"] if n > 1 else "front"
            section = classify_section(head, text, prev_sec)
            by_page[n].update(
                {
                    "book_page": book_page(text, head),
                    "section": section,
                    "running_head": head,
                    "text": text,
                    "method": "tesseract_lat",
                    "chars": len(text),
                    "tesseract_rc": rc,
                }
            )
            done += 1
            batch += 1
            if done % 25 == 0 or done == len(todo):
                print(f"  v{vol}: {done}/{len(todo)} (last pdf_page={n}, chars={len(text)})", flush=True)
            if batch >= 50 or done == len(todo):
                data["pages"] = [by_page[p["pdf_page"]] for p in pages]
                data["stats"] = recount(data["pages"])
                path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                batch = 0
    print(f"  v{vol} done. stats={json.dumps(data['stats'])}", flush=True)


def refresh_manifest():
    results = {}
    for vol in (1, 2):
        path = ROOT / f"v{vol}.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        results[str(vol)] = {
            "label": data["label"],
            "source": data["source"],
            "stats": data["stats"],
            "file": path.name,
        }
    man_path = ROOT / "manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    man.update(
        {
            "title": "Breviarium juxta ritum Sacri Ordinis Prædicatorum",
            "editor": "Hyacinthus Maria Cormier O.P.",
            "year": 1909,
            "rite": "Dominican (Ordo Praedicatorum)",
            "language": "la",
            "volumes": results,
        }
    )
    man_path.write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv):
    force = "--force" in argv
    argv = [a for a in argv if a != "--force"]
    if len(argv) == 1:
        vols = [(1, None, None), (2, None, None)]
    elif len(argv) == 2:
        vols = [(int(argv[1]), None, None)]
    else:
        vols = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for vol, first, last in vols:
        reocr_volume(vol, first, last, force=force)
    refresh_manifest()


if __name__ == "__main__":
    main(sys.argv)
