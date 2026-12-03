# Passion settings: state (2 Dec 2026, late night)

## Done
- Engine: tools/passion/tones.js and gen_passion.js. Rules and evidence are in tools/passion/TONES.md ("How the generator
  applies the tones", "The Lamentation tone, adapted").
  - Sung as one stream: paragraph breaks inside a sentence get no cadence.
  - Turn ends follow p. 436.
  - Long members take a mediation at the comma nearest the middle (16 / 32 / 6, "et" penalty; approved).
  - Crowd questions take the flexio at a comma (p. 439).
  - Mk / Lk / Jn end in the Lamentation tone ADAPTED from p. 440. Mt uses the printed notes, with Mt 27:63-65 in the
    normal tones (Q7).
  - Parentheses get a divisio minima before and after.
  - The red "*" is shown in the text, not sung.
  - Hebrew names keep the Missal's accent.
  - Eli / Eloi "Vel" files: op-passio-mc-22-vel and mt-15-vel. build.py adds "alt"; the page button is in js/app.js hwChant.
- Presentation (Joseph approved the layout, RULINGS.md, 2 Dec night):
  - Each paragraph shows the chant with the English under it. The Missal's Latin is behind one button per Passion
    (js/app.js hwBlocks, style.css .hw-pp*).
  - Sung title op-passio-{mt,mc,lc}-00 (Proc. pp. 435-436), placed by build.py above the Missal's title line. The title
    line itself shows only its chapters.
  - No drop cap in paragraph files (header initial-style:0). The title file has the drop cap "P".
  - The rubric "Hic pausatur aliquantulum, et genuflectitur." appears in red between chant NN and NN-b
    (mc-22, lc-24; for Mt-15 and Jn-14 it comes at the paragraph's end).
  - The Lamentation start is labelled ("In tono Lamentationis (Proc. p. 440)", plus "adapted" where it is).
  - Voice labels: c and s in red small capitals; ✠ in red, drawn small by fonts/hw-cross.ttf. That font holds one glyph,
    DejaVu Sans U+2720 scaled to 62%, and is used only inside the Passion (style.css "Hw Cross"). No periods, as the Missal
    prints C, S, ✠ (M39 p. 141).
- Intro check (Joseph: "no intro on some days"): in Chrome locally, Mt, Mk and Lk show the sung title first. Good Friday
  has none, by the Missal:
  - p. 140: "...Quod et in aliis diebus observetur, dum legitur Passio, præterquam Feria sexta in Parasceve, in qua dicitur
    sine ullo prorsus titulo."
  - p. 168: "Post Tractum legitur Passio ... super nudum pulpitum, sine ullo prorsus titulo, sed hoc modo absolute
    inchoatur".
  If the live site lacks a title on Palm Sunday, Tuesday or Wednesday: check that gabc/op-passio-*-00.gabc and
  fonts/hw-cross.ttf are deployed and that sw.js VERSION was bumped.
- Checks (last run): test_tones.js 83/83; gregorio 91/91 op-passio files; flatcheck 0; node --check app.js OK; overlap
  check on Quad6, Quad6t, Quad6w, Quad6f 0 in chromium and webkit; hwcheck: no console errors and no failed chants.
- Screenshots: /tmp/pq/labels/before_* and after_* (chromium 390 and 1280, webkit 390); /tmp/pq/before and /tmp/pq/after
  (Luke fold). These /tmp files may be gone next session.
- PDFs: /tmp/pdf/Passio_secundum_*_v3.pdf. They predate the title and labels.

## Left (in order)
1. Look at every screen of each Passion (phone WebKit and desktop Chrome):
   `PER=3 python3 tools/passion/scratch/shots.py /tmp/pq/after Quad6,Quad6t,Quad6w,Quad6f`, then Read each image.
   Look for musical sloppiness: clef changes mid-line, double bars, odd breaks.
2. A chant that ends just before the rubric (lc-24, mc-22) ends with a single bar ":". Consider "::" there
   (gen_passion.js, the bar of the last item of a virtual paragraph followed by "-b").
3. v4 PDFs: `cd tools/passion/scratch && python3 -I render_pdf.py lc "Passio ... secundum Lucam (v4)" /tmp/pdf/Passio_secundum_Lucam_v4.pdf`
   (then mc / Marcum, jo / Joannem, mt / Matthaeum). The page server must be running on :8765 (`bash /tmp/srv.sh`, or
   `python3 -m http.server 8765` in the repo).
4. Re-run the checks below and report.

### Done 3 Dec morning (Holy Week QC helper 2)
- 1: final look. Static lint of all 91 op-passio gabc: no adjacent bars, no bar at a start, no repeated clef, no empty
  syllables; the only half-bar paragraph ends (lc-02, mc-07) are sentences running on into the next paragraph (by design).
  Desktop Chrome screens of Mk and Jn (/tmp/hwqc/pq) seen; overlap_check 0 on all days in chromium and webkit; every
  Passion chant drawn (drawall.py), 0 console errors.
- 2: NOT changed, by the book: the Processionarium p. 436 prints the death cadence "Trá-di-dit spí-ri-tum." with a
  SINGLE bar (and "Voce magna dicens." likewise); the double bar is printed only at the end of the Passion ("Cóntra
  sepúlcrum. ||", p. 437). So the ":" before "Hic pausatur" (mc-22, lc-24; also mt-15, jo-14) stays.
- 3: v4 PDFs in tools/passion/pdf/ (Passio_secundum_{Matthaeum,Marcum,Lucam,Joannem}_v4.pdf; 16/14/13/11 pages; every
  chant drawn). render_pdf.py updated for the newer files: -00 (sung title, "Title (Proc. pp. 435-436)"), -b (the red
  rubric "Hic pausatur aliquantulum, et genuflectitur." printed before it), the rubric after Mt 15 (after its Vel form)
  and Jn 14; order NN, NN-vel, rubric, NN-b. (The old version would have crashed on "-b.gabc" and sorted -b before NN.)
- 4: test_tones.js 83/83; flatcheck 0 problems; gregorio 91/91 op-passio (126 with the HW files changed today).
- Voice letters: "C." / "S." with periods per Joseph's ruling (RULINGS.md, "Passion voice letters") are in all gabc
  (275 "c.", 140 "s."): the open question below is answered.

## Files changed by this work (cumulative)
- tools/passion/{tones.js, gen_passion.js, test_tones.js, TONES.md}
- tools/passion/scratch/{render_pdf.py, shots.py, flatcheck.py, hwcheck.py, smith_stats.py, sm.py}
- gabc/op-passio-*.gabc: all regenerated, plus the new -00, -b and -vel files
- tools/hw39/build.py (P: block only); data/holyweek_text.js (built)
- js/app.js: hwBlocks only (pp layout, the Latin button, the title line). hwChant's Vel button is the coordinator's.
- style.css: rules appended at the end (.part.hw .hw-pp*, .hw-la-btn, the "Hw Cross" @font-face)
- fonts/hw-cross.ttf (new)

## Open questions for Joseph
- (answered) Labels: Joseph ruled "C." and "S." with periods (RULINGS.md); applied.

## Resume / checks
- Regenerate and build: `for n in lucas marcus joannes passio; do node tools/passion/gen_passion.js $n --write; done && python3 tools/hw39/build.py`
- Run `node tools/passion/test_tones.js`, gregorio -S on each gabc/op-passio-*.gabc in a scratch dir, and
  `python3 tools/passion/scratch/flatcheck.py "gabc/op-passio-*.gabc"`.
- Run `python3 tools/check/overlap_check.py plain 'holyweek.html#Quad6,holyweek.html#Quad6t,holyweek.html#Quad6w,holyweek.html#Quad6f' chromium,webkit`
  and `python3 tools/passion/scratch/hwcheck.py`.
- Sources: Processionarium /home/claude/dl/proc/p.pdf (pdf page = printed + 16). Missal /home/claude/dl/missal/M39.pdf
  (pdf page 104 = pp. 140-141). Smith: /tmp/gop (git clone https://github.com/innocentop/GradualeOP).
