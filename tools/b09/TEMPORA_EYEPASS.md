# Eye pass of the 1909 Dominican Breviary: PROPER OF TIME (Proprium de Tempore)

Joseph's standard: real people pray this Office, so there must be ZERO mistakes. The PAGE IMAGE is the only authority.
Never write a word from memory, from the Roman Breviary, Divinum Officium, the Vulgate, or by guessing. The machine readings
only save typing. If a word cannot be read on the image, do not guess: list the piece in "not_ok".

## Tools
- Scans (same edition, same pagination): vol 1 = /tmp/b09/b1.pdf (Pars prior, 1577 pdf pages), vol 2 = /tmp/b09/b2.pdf (1369).
- Render a page: `pdftoppm -f N -l N -r 130 -gray -png /tmp/b09/b1.pdf /tmp/b09/eye/<you>-N` then Read the PNG (each pdf page
  is one book page in two columns; 160-200 dpi and a crop with python PIL for a doubtful word). Delete your PNGs when done with a page.
- Three machine readings of a page: `python3 /tmp/b09/eye/three.py VOL PDFPAGE [LASTPAGE]` (A = old OCR, only part of each
  volume; B = careful re-OCR of Dec 2026, about 1 word in 5 wrong, mainly missing accents on í/ú, æ/œ, running heads mixed in;
  C = Internet Archive layer, poor). Find where a day is: grep the B reading, e.g.
  `python3 -c "import json;[print(p['pdf_page'],p['running_head']) for p in json.load(open('/tmp/w2/tools/b09/ocr_json/perfect/v1.json'))['pages'] if 'EPIPHAN' in p['running_head'].upper()]"`
- What is already done (Advent, for the format and the style): /tmp/w2/tools/b09/tempora1909.json, and the saints' eye pass
  rules /tmp/w2/tools/b09/EYEPASS.md (READ IT: its spelling rules and its "resp" format apply here too).
- The psalter and Ordinary are already on the site: do not retype psalms, the Ordinary or anything the page says to take
  "de Psalterio", "ut in Dominica …", "de Communi": record such directions verbatim in "rubrics" instead.

## Spelling (Joseph's decision for 1909): exactly as printed
æ œ as printed (this book does not accent æ: sæculo, quæsumus), accents as printed (í, ú, é, á, ó), no accent on y or on capital
initials, j and v as printed, capitals as printed, punctuation as printed (colons, the * in antiphons/responsories/invitatories,
the † flex if printed). Drop capitals and small-capital first words written normally ("Deus", "In principio").

## Output: ONLY your own file /tmp/w2/tools/b09/fix/tempora_<YOU>.json (valid JSON; write it after EVERY day so nothing is lost)
{"days": {KEY: ENTRY, …}}
KEY (match the site's season codes, build.py season()):
  nat-MMDD (24 Dec … 13 Jan, by date) · pe<N>-<W> (week N after the Epiphany octave, N=1..6; W = weekday 0=Sunday … 6=Saturday)
  · sept1-<W> Septuagesima, sept2-<W> Sexagesima, sept3-<W> Quinquagesima · cin-<W> (Ash Wednesday W=3 … Saturday W=6)
  · quad<N>-<W> (Lent week N=1..4) · pass1-<W> (Passion week) · pass2-<W> (Holy Week, Sunday–Wednesday)
  · tri<D> (D = days from Easter: tri-3 Holy Thursday, tri-2, tri-1, tri0 Easter, … tri6 Low Saturday)
  · pasch<N>-<W> (N=0 Low Sunday week, 1.. after) · pent<D> (D = days from Easter, 39 Ascension … 67)
  · pt<N>-<W> (after the octave of Trinity: N=0 Trinity week, Corpus Christi is pent60; N=1.. Sundays after Pentecost as
  printed "Dominica N post Pentecosten": give the printed title in "title") · Also "summer" Scripture-lesson blocks
  (Historia/Libri) printed by week/month: key "hist-<name>" with "lessons" and the printed rubric telling when they are read.
ENTRY (only what the page prints for THAT day; omit a field if not printed):
  "pages": "v1 pdf 290-292 (book p. 254-256)", "title", "rank" (as printed), "rubrics": ["…verbatim directions…"],
  "oratio" (ending with its printed short conclusion: "Per Dóminum." / "Qui vivis." / …),
  "v1": {"ants": [..] or "ant", "cap": [ref, text], "resp": [a, b, verse, repeat, gloria-repeat], "hymn": TEXT-or-incipit,
         "vr": [V, R], "magn": ".."},
  "mat": {"invit": "… * …", "hymn": .., "nants": [[3],[3],[3]] or [9] or [..], "nvr": [[V,R],…],
          "lesson_heads": {"1": "De Isaía Prophéta. Lectio i. Cap. 1."}, "lessons": {"1": "full text", …},
          "gospel7": "In illo témpore: … Et réliqua.", "homily7": "Homilía sancti Gregórii Papæ.",
          "resp": {"1": [a, b, [verse], gloria], …}},   (gloria as in EYEPASS.md)
  "laud": {"ants": [5], "cap": [ref,text], "hymn", "vr": [V,R], "bened": ".."},
  "prime"|"terce"|"sext"|"none": {"ant", "cap", "resp", "vr"}, "v2": {"ants", "cap", "hymn", "vr", "magn"},
  "compl": {...}, "commem": [{"title", "ant", "vr", "oratio"}], "not_ok": ["mat.lessons.5", …], "note": "…"
A hymn: give its full text the first time it is printed in your range (key "hymns": {"Incipit": "full text with \n between lines,
\n\n between stanzas"} at the top level of the file) and only the incipit afterwards.

## Order of work (so the most days become prayable soonest)
PASS 1 over your whole range: per day the SHORT parts: oratio, invitatory, antiphons (I Vespers, Lauds, Benedictus, Magnificat,
Little Hours), chapters, short responsories, versicles, hymns, rubrics. Save after each day.
PASS 2: Matins: nocturn antiphons and versicles, lessons with their heads, responsories, day by day in order.
Check every piece twice against the image before saving. Report precisely where you stopped if you run out of room.

## Rules
Write ONLY your own file. Do not edit other files, do not run build.py, do not use git, do not install anything.
Final report (short): days fully done (both passes), days with pass 1 only, pieces in not_ok, anything odd (misprints kept as
printed go in "note"), pages where you could not find a day.
