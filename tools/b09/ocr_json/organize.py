#!/usr/bin/env python3
"""Turn page-level 1909 Breviary OCR JSON into site-ready feast/day JSON.

Reads tools/b09/ocr_json/v1.json + v2.json and tools/b09/calendar1909.txt.
Writes tools/b09/ocr_json/site_ready/:
  index.json          — master map for the website agent
  sanctorale.json     — Proper of Saints by MM-DD (calendar titles)
  temporale.json      — Proper of Time by running-head blocks
  psalter.json        — Psalter blocks
  commune.json        — Commons
  rubrics.json        — Rubricae generales
  supplements.json    — litanies, suffrages, special offices
  HANDOFF.md          — how to wire this into data/office1909
"""
from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site_ready"
CAL = ROOT.parent / "calendar1909.txt"

VOL_SANCT = {
    # pdf_page inclusive ranges (1-based), same spans as tools/b09/proper.py VOLS
    1: {"pdf": (769, 1577), "cal_start": "11-29", "cal_stop": "06-15"},
    2: {"pdf": (477, 1369), "cal_start": "04-13", "cal_stop": "12-02"},
}

HOUR_SEC = [
    ("vespers1", re.compile(r"Ad I\.?\s*Vesperas|Ad i\.?\s*Vesperas|In I\.?\s*Vesperis", re.I)),
    ("matins", re.compile(r"Ad Matutinum", re.I)),
    ("nocturn1", re.compile(r"In I\.?\s*Nocturno", re.I)),
    ("nocturn2", re.compile(r"In I[iI]\.?\s*Nocturno", re.I)),
    ("nocturn3", re.compile(r"In I[iI]{2}\.?\s*Nocturno", re.I)),
    ("lauds", re.compile(r"Ad Laudes", re.I)),
    ("prime", re.compile(r"Ad Primam", re.I)),
    ("terce", re.compile(r"Ad Tertiam", re.I)),
    ("sext", re.compile(r"Ad Sextam", re.I)),
    ("none", re.compile(r"Ad Nonam", re.I)),
    ("vespers2", re.compile(r"(?:Ad|In)\s*I[iI]\.?\s*Vesper(?:as|is)", re.I)),
    ("octave", re.compile(r"Per Octavam|Infra Octavam|Ad Memóriam|Ad Memoriam", re.I)),
]

RANKW = re.compile(
    r"(?i:Totum\s?Dupl\w*|Dupl\w+|Semidupl\w*|Simpl\w+|Tres\.?|Trium Lect\w*|iij\. Lect\w*|Memoria|Solem\s?n\w+)"
)
STOPW = set(
    "conf ep mart virg vid et op eccl doct de a ab ss bb s b v mm abbatis papae apostoli sociorum in ord praed".split()
)


def nrm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower().replace("æ", "ae").replace("œ", "oe").replace("ǽ", "ae"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("j", "i")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", s)).strip()


def bigr(w: str):
    return {w[k : k + 2] for k in range(len(w) - 1)} or {w}


def load_pages(vol: int):
    data = json.loads((ROOT / f"v{vol}.json").read_text(encoding="utf-8"))
    return data["pages"]


def join_pages(pages, lo: int, hi: int) -> tuple[str, list[dict]]:
    """lo/hi are 1-based pdf pages inclusive. Returns continuous text + page metas used."""
    used = [p for p in pages if lo <= p["pdf_page"] <= hi]
    chunks = []
    for p in used:
        t = p.get("text") or ""
        # drop soft hyphens / rejoin end-of-line hyphens
        t = t.replace("\u00ad", "")
        t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)
        chunks.append(t.strip())
    text = "\n\n".join(c for c in chunks if c)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, used


def calendar():
    out = []
    for line in CAL.read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or "|" not in line:
            continue
        md, ti, rk = (line.rstrip("\n").split("|") + ["", ""])[:3]
        out.append((md, ti, rk))
    return out


def split_hours(chunk: str) -> OrderedDict:
    """Cut a feast chunk at the book's own hour labels."""
    hits = []
    for name, rx in HOUR_SEC:
        for m in rx.finditer(chunk):
            hits.append((m.start(), m.end(), name))
    hits.sort()
    # keep first occurrence of each name in reading order, but allow nocturns etc.
    seen = set()
    ordered = []
    for s, e, name in hits:
        key = name
        if key in seen and key not in ("octave",):
            continue
        seen.add(key)
        ordered.append((s, e, name))
    ordered.sort()
    hours = OrderedDict()
    if not ordered:
        hours["full"] = chunk.strip()
        return hours
    if ordered[0][0] > 0:
        head = chunk[: ordered[0][0]].strip()
        if head:
            hours["heading"] = head
    for i, (s, e, name) in enumerate(ordered):
        end = ordered[i + 1][0] if i + 1 < len(ordered) else len(chunk)
        body = chunk[e:end].strip()
        hours[name] = body
    return hours


def find_oratio(text: str) -> str | None:
    m = re.search(
        r"Oratio[.,;:]\s*(.{40,800}?(?:Per (?:Dóminum|Dominum|eúndem|eumdem|Christum)|Qui (?:vivis|tecum|cum Patre)).{0,120})",
        text,
        re.I | re.S,
    )
    if not m:
        return None
    return re.sub(r"\s+", " ", m.group(1)).strip()


def chunks_cal(text: str, cal_start: str, cal_stop: str):
    """Align calendar feasts to rank-word headings in the continuous text (from proper.py)."""
    cands = []
    for m in re.finditer(r"[.,]\s*" + RANKW.pattern + r"[.,*]", text):
        s0 = max(0, m.start() - 110)
        ws = nrm(text[s0 : m.start()]).split()[-14:]
        cands.append((s0, m.end(), [bigr(w) for w in ws if len(w) > 2], nrm(m.group(0)).replace(" ", "")))

    cal = calendar()
    i0 = next(i for i, c in enumerate(cal) if c[0] >= cal_start)
    order = cal[i0:] + cal[:i0]
    if cal_stop:
        i1 = max(i for i, c in enumerate(order) if c[0] == cal_stop)
        order = order[: i1 + 1]

    ents = []
    for md, ti, rk in order:
        if not rk or rk == "Memoria" or re.match(r"Vig[ií]lia", ti):
            continue
        key = [bigr(w) for w in nrm(ti).split() if len(w) > 3 and w not in STOPW]
        if key:
            ents.append((md, ti, rk, key, nrm(rk).split()[0][:4]))

    n, m_ = len(ents), len(cands)

    def score(e, c):
        tot = 0.0
        for kb in e[3]:
            tot += max((2.0 * len(kb & wb) / (len(kb) + len(wb)) for wb in c[2]), default=0.0)
        sc = tot / len(e[3])
        if e[4] in c[3]:
            sc += 0.06
        return sc

    best = [[0.0] * (m_ + 1) for _ in range(n + 1)]
    back = [[0] * (m_ + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        e = ents[i - 1]
        bi, bp = best[i], best[i - 1]
        bk = back[i]
        for j in range(1, m_ + 1):
            v, w = bp[j], 0
            if bi[j - 1] > v:
                v, w = bi[j - 1], 1
            sc = score(e, cands[j - 1])
            if sc >= 0.74 and bp[j - 1] + sc > v:
                v, w = bp[j - 1] + sc, 2
            bi[j] = v
            bk[j] = w

    found = []
    i, j = n, m_
    while i > 0 and j > 0:
        w = back[i][j]
        if w == 2:
            found.append((ents[i - 1][0], ents[i - 1][1], ents[i - 1][2], cands[j - 1][0], cands[j - 1][1]))
            i -= 1
            j -= 1
        elif w == 1:
            j -= 1
        else:
            i -= 1
    found.reverse()
    for k, (md, ti, rk, s0, e0) in enumerate(found):
        end = found[k + 1][3] if k + 1 < len(found) else len(text)
        yield md, ti, rk, text[s0:end], s0, end


def page_span_for_offset(pages, lo_pdf: int, offset: int, end_offset: int, full_text: str) -> list[int]:
    """Map character offsets in joined text back to pdf page numbers (approximate by cumulative lengths)."""
    # Rebuild the same join used in join_pages
    used = [p for p in pages if lo_pdf <= p["pdf_page"] <= pages[-1]["pdf_page"]]
    # Better: use pages already filtered
    return []  # filled by caller with used pages list


def map_offsets_to_pages(used_pages: list[dict], text: str, start: int, end: int) -> list[int]:
    """Approximate pdf pages covering [start:end) in the joined text."""
    # Reconstruct cumulative char positions matching join_pages
    pos = 0
    spans = []
    first = True
    for p in used_pages:
        t = (p.get("text") or "").replace("\u00ad", "")
        t = re.sub(r"(\w)-\n(\w)", r"\1\2", t).strip()
        if not t:
            continue
        if not first:
            pos += 2  # \n\n
        first = False
        spans.append((pos, pos + len(t), p["pdf_page"]))
        pos += len(t)
    out = []
    for a, b, pg in spans:
        if b <= start or a >= end:
            continue
        out.append(pg)
    return out or ([used_pages[0]["pdf_page"]] if used_pages else [])


def build_sanctorale():
    cal = calendar()
    out = OrderedDict()
    missing = []
    for vol, spec in VOL_SANCT.items():
        pages = load_pages(vol)
        lo, hi = spec["pdf"]
        # extend hi to last sanctorale-ish page before commune if needed
        text, used = join_pages(pages, lo, hi)
        print(f"vol {vol}: joining pdf {lo}-{hi} -> {len(text)} chars, aligning calendar…", flush=True)
        found_mds = set()
        for md, ti, rk, chunk, s0, e0 in chunks_cal(text, spec["cal_start"], spec["cal_stop"]):
            # Oversized chunks mean a later feast heading was missed. Cut only after a long
            # lead-in (this feast's own DIE heading sits near the start), and only at a DIE
            # line that is followed by a rank word (a real new Office).
            if len(chunk) > 60000:
                lead = min(20000, max(8000, len(chunk) // 5))
                cut = None
                for m in re.finditer(
                    r"(?i)(?:^|\n)\s*DIE\s+[IVXLC0-9. ,]{1,20}"
                    r"(?:JAN|FEB|MART|APR|MAI|IUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z. ]{0,80}"
                    r"(?:TOTUM\s*DUPL|DUPL|SEMIDUPL|SIMPL|MEMORIA)",
                    chunk[lead:],
                ):
                    cut = lead + m.start()
                    break
                if cut and cut > lead:
                    chunk = chunk[:cut]
                    e0 = s0 + cut
                    print(f"  trimmed oversized {md} {ti[:40]} -> {len(chunk)} chars", flush=True)
                elif len(chunk) > 120000:
                    print(f"  SKIP oversized {md} {ti[:40]} ({len(chunk)} chars)", flush=True)
                    continue
                else:
                    print(f"  keeping long {md} {ti[:40]} ({len(chunk)} chars)", flush=True)
            pdf_pages = map_offsets_to_pages(used, text, s0, e0)
            hours = split_hours(chunk)
            key = f"{md}|{ti}"
            entry = {
                "date": md,
                "title": ti,
                "rank": rk,
                "volume": vol,
                "pdf_pages": [pdf_pages[0], pdf_pages[-1]] if pdf_pages else None,
                "pdf_page_list": pdf_pages,
                "chars": len(chunk),
                "oratio": find_oratio(chunk),
                "hours": {k: v for k, v in hours.items()},
                "text": chunk.strip() + "\n",
                "source": {
                    "book": "Breviarium O.P. 1909 (Cormier)",
                    "method": "page OCR JSON → calendar alignment → hour split",
                },
            }
            # Prefer the longer / more-structured reading if both volumes have the feast
            prev = out.get(key)
            if prev:
                prev_score = prev.get("chars", 0) + 500 * max(0, len(prev.get("hours") or {}) - 1)
                new_score = entry["chars"] + 500 * max(0, len(hours) - 1)
                if prev_score >= new_score:
                    continue
            out[key] = entry
            found_mds.add(md)
            print(f"  {md} | {ti[:48]} | hours={list(hours)} | pages={entry['pdf_pages']}", flush=True)

        # record calendar feasts in this span not found
        i0 = next(i for i, c in enumerate(cal) if c[0] >= spec["cal_start"])
        order = cal[i0:] + cal[:i0]
        i1 = max(i for i, c in enumerate(order) if c[0] == spec["cal_stop"])
        for md, ti, rk in order[: i1 + 1]:
            if not rk or rk == "Memoria" or re.match(r"Vig[ií]lia", ti):
                continue
            if f"{md}|{ti}" not in out:
                missing.append({"date": md, "title": ti, "rank": rk, "volume": vol})

    return out, missing


def blocks_by_section(vol: int, section: str):
    """Group consecutive pages of one section into blocks by running head changes."""
    pages = [p for p in load_pages(vol) if p.get("section") == section and p.get("chars", 0) > 0]
    blocks = []
    cur = None
    for p in pages:
        head = (p.get("running_head") or "").strip()
        key = nrm(head)[:40]
        if cur and cur["head_key"] == key:
            cur["pdf_pages"].append(p["pdf_page"])
            cur["text"] += "\n\n" + (p.get("text") or "")
            cur["chars"] = len(cur["text"])
        else:
            if cur:
                blocks.append(cur)
            cur = {
                "volume": vol,
                "running_head": head,
                "head_key": key,
                "pdf_pages": [p["pdf_page"]],
                "chars": len(p.get("text") or ""),
                "text": p.get("text") or "",
            }
    if cur:
        blocks.append(cur)
    for b in blocks:
        b.pop("head_key", None)
        b["pdf_pages"] = [b["pdf_pages"][0], b["pdf_pages"][-1]]
        b["hours"] = dict(split_hours(b["text"]))
    return blocks


def write_json(path: Path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {path} ({path.stat().st_size // 1024} KB)", flush=True)


def main():
    SITE.mkdir(parents=True, exist_ok=True)

    sanct, missing = build_sanctorale()
    # Also emit one file per date (last feast wins for same date duplicates kept in sanctorale.json)
    by_date = OrderedDict()
    for key, e in sanct.items():
        by_date.setdefault(e["date"], []).append(key)

    write_json(
        SITE / "sanctorale.json",
        {
            "book": "Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909)",
            "part": "Proprium Sanctorum",
            "feast_count": len(sanct),
            "feasts": sanct,
            "by_date": by_date,
            "missing_from_alignment": missing,
        },
    )

    # One file per feast for easy loading on the site
    feast_dir = SITE / "feasts"
    if feast_dir.exists():
        for old in feast_dir.glob("*.json"):
            old.unlink()
    feast_dir.mkdir(parents=True, exist_ok=True)
    for key, e in sanct.items():
        slug = re.sub(r"[^A-Za-z0-9]+", "_", nrm(e["title"]))[:60].strip("_")
        fname = f"{e['date']}__{slug or 'feast'}.json"
        (feast_dir / fname).write_text(json.dumps(e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(sanct)} files under {feast_dir}", flush=True)

    for section, fname in [
        ("temporale", "temporale.json"),
        ("psalter", "psalter.json"),
        ("commune", "commune.json"),
        ("rubrics", "rubrics.json"),
        ("supplement", "supplements.json"),
    ]:
        blocks = []
        for vol in (1, 2):
            blocks.extend(blocks_by_section(vol, section))
        write_json(
            SITE / fname,
            {
                "book": "Breviarium O.P. 1909 (Cormier)",
                "part": section,
                "block_count": len(blocks),
                "blocks": blocks,
            },
        )

    index = {
        "title": "Breviarium O.P. 1909 — site-ready OCR package",
        "editor": "Hyacinthus Maria Cormier O.P.",
        "year": 1909,
        "purpose": (
            "Organized Latin text of the 1909 Dominican Breviary for dominicanrite.com. "
            "Another agent should wire these files into data/office1909 without re-deriving structure."
        ),
        "files": {
            "sanctorale.json": "Proper of Saints: each feast keyed date|title, with hours and full text",
            "temporale.json": "Proper of Time page-blocks with hour splits where labels appear",
            "psalter.json": "Psalter page-blocks",
            "commune.json": "Commons",
            "rubrics.json": "Rubricae generales",
            "supplements.json": "Litanies, suffrages, special offices",
            "../v1.json": "Raw page dump volume 1 (pdf_page order)",
            "../v2.json": "Raw page dump volume 2 (pdf_page order)",
            "../manifest.json": "Source PDF Drive ids and extraction stats",
        },
        "sanctorale_feasts": len(sanct),
        "sanctorale_missing": len(missing),
        "how_to_use_on_the_site": [
            "1. Prefer sanctorale.json feasts[date|title].hours for Office content of a saint's day.",
            "2. Map calendar1909.txt ranks/titles to feast keys (same date+title).",
            "3. For hours still empty, fall back to feasts[...].text and split, or to ../vN.json pages in pdf_pages.",
            "4. Cite volume + pdf_pages (and book running heads) on the Office page source line.",
            "5. Do not invent chant; this package is text only.",
            "6. Eye-check against the page image before marking a day live (Joseph's rule).",
        ],
    }
    write_json(SITE / "index.json", index)

    handoff = f"""# Handoff: 1909 Breviary OCR → website

This folder is for the agent working on the site. **Do not re-OCR.** Use these files.

## What you get

| File | Use |
|---|---|
| `index.json` | Start here |
| `sanctorale.json` | Saints' Offices by `MM-DD\\|title` — each has `hours` (vespers1, matins, lauds…) and full `text` |
| `temporale.json` | Proper of Time blocks |
| `psalter.json` | Psalter |
| `commune.json` | Commons |
| `rubrics.json` | Rubrics |
| `supplements.json` | Extra offices / litanies |
| `../v1.json`, `../v2.json` | Every PDF page if you need a citation or a missing piece |

## How to put it on the site

The live 1909 Office is `data/office1909/YYYY/MM-DD.json` built by `tools/b09/build.py`.
Wire this package by:

1. Matching `calendar1909.txt` entries to `sanctorale.json` → `feasts`.
2. Taking Latin from `hours.matins` / `hours.lauds` / `hours.vespers1` / `hours.vespers2` (etc.).
3. Keeping page cites from `volume` + `pdf_pages`.
4. Leaving any day “in præparatione” until the text is eye-checked on the scan (project rule).

Sanctorale feasts found: **{len(sanct)}**.  
Calendar feasts not aligned in these volumes: **{len(missing)}** (listed in `sanctorale.json` → `missing_from_alignment`).

## Source

Drive folder (Joseph): Antiphons → Cormier 1909 `*_text.pdf` volumes.
"""
    (SITE / "HANDOFF.md").write_text(handoff, encoding="utf-8")
    print(f"wrote {SITE / 'HANDOFF.md'}", flush=True)
    print(f"DONE feasts={len(sanct)} missing={len(missing)}", flush=True)


if __name__ == "__main__":
    main()
