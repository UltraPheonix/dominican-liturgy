"""Overnight OCR for the Dominican Rite site. Run with dots.ocr loaded in Bionic (http://localhost:1235/v1).
    caffeinate -is python3 overnight.py          # run (resumable: run it again any night, it continues)
    python3 overnight.py zip                     # make results.zip to send to Claude
    python3 overnight.py test 1                  # try 1 page of each book
Order: 1) Ordo 1913 (88 pages)  2) Antiphonarium 1862 vol 1  3) Antiphonarium 1862 vol 2.
Output: results/<book>/p0001.json ... (text + boxes, as dots.ocr gives it) and results/log.txt
"""
import sys, os, time, base64, zipfile, fitz, requests

URL = "http://localhost:1235/v1/chat/completions"
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")

# dots.ocr is trained on fixed prompts; custom instructions are not followed reliably.
# This is its own official "parse all" prompt (rednote-hilab/dots.ocr, dots_ocr/utils/prompts.py):
# text + reading order + a box [x1,y1,x2,y2] for every block, as JSON. It reads text, not musical notes.
LAYOUT_ALL = """Please output the layout information from the PDF image, including each layout element's bbox, its category, and the corresponding text content within the bbox.

1. Bbox format: [x1, y1, x2, y2]

2. Layout Categories: The possible categories are ['Caption', 'Footnote', 'Formula', 'List-item', 'Page-footer', 'Page-header', 'Picture', 'Section-header', 'Table', 'Text', 'Title'].

3. Text Extraction & Formatting Rules:
    - Picture: For the 'Picture' category, the text field should be omitted.
    - Formula: Format its text as LaTeX.
    - Table: Format its text as HTML.
    - All Others (Text, Title, etc.): Format their text as Markdown.

4. Constraints:
    - The output text must be the original text from the image, with no translation.
    - All layout elements must be sorted according to human reading order.

5. Final Output: The entire output must be a single JSON object.
"""
JOBS = [("ordo_1913", "ordo_1913.pdf", 300),                  # small pages -> 300 dpi
        ("antiphonarium_1862_t1", "antiphonarium_1862_t1.pdf", 200),  # dots.ocr's own default is 200 dpi
        ("antiphonarium_1862_t2", "antiphonarium_1862_t2.pdf", 200)]

def log(msg):
    os.makedirs(RES, exist_ok=True)
    line = time.strftime("%H:%M:%S ") + msg
    print(line, flush=True)
    open(os.path.join(RES, "log.txt"), "a", encoding="utf-8").write(line + "\n")

MODEL = None

def pick_model():
    """Use the OCR model that is loaded in Bionic (e.g. 'dots.mocr'), not whatever else is loaded."""
    global MODEL
    ids = [m.get("id", "") for m in requests.get(URL.replace("/chat/completions", "/models"), timeout=10).json().get("data", [])]
    ocr_ids = [i for i in ids if "ocr" in i.lower()]
    MODEL = ocr_ids[0] if ocr_ids else None
    return ids

def ocr(png):
    """Returns (text, note). text None = give up on this page. Same settings as dots.ocr's own parser:
    image first, then its official prompt; temperature 0.1, top_p 1.0."""
    body = {"model": MODEL, "temperature": 0.1, "top_p": 1.0, "max_tokens": 16384,
            "messages": [{"role": "user", "content": [
                {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}},
                {"type": "text", "text": LAYOUT_ALL}]}]}
    tries = 0
    for down in range(30):                     # server unreachable: wait up to ~30 min
        try:
            r = requests.post(URL, json=body, timeout=1500)
            r.raise_for_status()
            j = r.json()["choices"][0]
            note = "HIT-LENGTH-LIMIT(model may have looped)" if j.get("finish_reason") == "length" else ""
            return j["message"]["content"], note
        except requests.exceptions.ConnectionError:
            log("   cannot reach the server; waiting 60 s")
            time.sleep(60)
        except Exception as e:                   # timeout or server error on THIS page: retry once, then skip
            tries += 1
            log(f"   page failed ({e.__class__.__name__}: {str(e)[:120]})")
            if tries >= 2:
                return None, "FAILED"
            time.sleep(10)
    return None, "SERVER-DOWN"

def make_zip():
    dst = os.path.join(HERE, "results.zip")
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(RES):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, HERE))
    return dst

def run():
    try:
        ids = pick_model()
    except Exception:
        print("\nCannot reach the OCR server at http://localhost:1235 .\nOpen Bionic, load dots.ocr, start the server, then run the command again.\n")
        return
    if not MODEL:
        print("\nThe server is running but no OCR model is loaded (found: %s).\nLoad dots.ocr / dots.mocr in Bionic, then run the command again.\n" % ids)
        return
    log(f"using model {MODEL}")
    limit = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == "test" else None
    for name, pdf, dpi in JOBS:
        path = os.path.join(HERE, "pdfs", pdf)
        if not os.path.exists(path):
            log(f"{name}: {pdf} not found in pdfs/ - skipped"); continue
        doc = fitz.open(path)
        out = os.path.join(RES, name); os.makedirs(out, exist_ok=True)
        todo = [i for i in range(len(doc)) if not os.path.exists(os.path.join(out, f"p{i+1:04d}.json"))
                and not os.path.exists(os.path.join(out, f"p{i+1:04d}.fail"))]
        if limit is not None:
            todo = todo[:limit]
        log(f"{name}: {len(doc)} pages, {len(todo)} still to do")
        t0, done = time.time(), 0
        for i in todo:
            pix = doc[i].get_pixmap(dpi=dpi)
            text, note = ocr(pix.tobytes("png"))
            if note == "SERVER-DOWN":
                log("Server unreachable for 30 minutes - stopping. Run the command again later; it will continue.")
                make_zip(); return
            if text is None:
                open(os.path.join(out, f"p{i+1:04d}.fail"), "w").write("failed\n")
                log(f"{name} p{i+1:04d}  FAILED - skipped (delete the .fail file to try it again)")
                continue
            open(os.path.join(out, f"p{i+1:04d}.json"), "w", encoding="utf-8").write(text.strip() + "\n")
            open(os.path.join(out, "sizes.tsv"), "a").write(f"p{i+1:04d}\t{dpi}\t{pix.width}\t{pix.height}\n")
            done += 1
            per = (time.time() - t0) / done
            log(f"{name} p{i+1:04d} {note} ({done}/{len(todo)}, {per:.0f} s/page, about {per*(len(todo)-done)/3600:.1f} h left in this book)")
            if done % 25 == 0:
                make_zip()
        make_zip()
    log("ALL DONE.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "zip":
        print("Made", make_zip())
    else:
        try:
            run()
        except KeyboardInterrupt:
            print("\nStopped. Run the same command again to continue.")
        print("Results so far are in", make_zip())
