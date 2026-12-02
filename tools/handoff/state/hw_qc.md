# Holy Week 1939 QC (holyweek.html): state at 2 Dec 2026, ~21:05 (stopped by the coordinator)

Task (Joseph: "Holy Week looks sloppy"): a quality check of holyweek.html, 1939 rite, day by day (Quad6, Quad6m, Quad6t,
Quad6w, Quad6h, Quad6f, Quad6s), against Missale O.P. 1939 (/home/claude/dl/missal/M39.pdf, text tools/orat39/m39lin.txt;
book page p -> pdf page = p/2 + 34, two pages per image, e.g. pp. 146-147 = pdf 107), Triduum 1927 (/tmp/dl/tri.pdf),
Processionarium 1913 (/home/claude/dl/proc/p.pdf). The Passion paragraphs (gabc/op-passio-*, tools/passion, *_parts.txt)
belong to the Passion session: do not touch them. Data only through tools/hw39/*.src + generators + `python3 tools/hw39/build.py`;
display only in js/app.js Holy Week functions (and appended Holy Week-scoped style.css rules). No commit/push.

## Done
- **Palm Sunday, Monday, Tuesday, Wednesday:** data walked against the scan (Mon pp. 146-148, Wed pp. 154-155, Palm pp.
  136-139 read on the scan); desktop screenshots all seen for Palm Sunday and the Mass parts; Monday phone seen. Reported.
- Fixes (all days where applicable):
  1. Every chant made by the Holy Week tone generators had lost the Missal's spaced " :" / " ;" under the notes (the tone
     engine reads a lone " :" as an empty word). New `tools/hw39/tonepunct.js`, required by all 8 `tools/hw39/gen_*.js`
     right after js/mtones.js, joins the mark to its word before toning. Regenerated in a scratch copy (/tmp/hwsite):
     the diff against the repo was punctuation only; 39 op-hw gabc copied in. Old copies: /tmp/hwqc/gabc_before/.
  2. Lesson titles ("{L}éctio … c. 50") now stand above their chant, not below it (7 places: Quad6, Quad6m, Quad6t,
     Quad6w x2, Quad6h, Quad6s .src).
  3. Chant labels get the site's i for j (build.py `latin_i` on G-line labels).
  4. Good Friday labels normalised (", oration tone (" -> " · in the Mass tone of the Orations (", ", lesson tone" ->
     " · in the tone of the Lessons").
  5. **Good Friday Réspice (op-hw-quad6f-22)** was still in the Mass tone; Joseph's ruling (RULINGS.md, Chant, Good Friday:
     "Respice goes in the Hours tone (Proc. pp. 407-408), ending on the flex as the Triduum prints it", W-B4 Q2) applied in
     gen_quad6f.js item 22 (tone 'hours', final flex): now ends "tormén(h)tum;(f)" like Compline's Réspice.
  6. Holy Saturday Exsultet: chant op-exsultet-1 (Exsultet AND the Preface to "curvat impéria") stood between the two
     texts; moved after both. Labels of op-exsultet-1..5 now say what each sings + "(Triduum O.P. 1927, pp. 258-268)".
  7. Exsultet English: "(or King, or Duke)  Through" -> "(or King, or Duke). Through".
  8. js/app.js buildJump(): a Holy Week section continued after an Ordinary part (.hw-cont, no head) now marks its own
     section's link ("Ad Missam"), not the Kyrie/Credo before it (data-jump attribute).
- Checked on the scan and kept as printed: Wed Tract "tríbulor. inclína" (p. 155), Palm Collect "et crucem" (p. 139),
  Lent 2nd collect "(Per Dóminum… ejúsdem.)" (p. 63), Palm "Orémus" without period (p. 137). Earlier qc_hw.md WRONG items
  (læva, ut supérni, Hæc eo, advérsum/unquam, egrediétur/revertétur, íntonet, purgat, Genitrícis) are all fixed already.
- Verified at stop: `node --check js/app.js` OK; data/holyweek_text.js parses; all gabc/op-hw-* and op-exsultet-* compile
  (gregorio); every day loads in Chrome with 0 console errors.

## Left, in order
1. **Maundy Thursday** (Quad6h): desktop strips 0-1 of /tmp/hwqc/before seen (Tenebrae fine). Still to look at: the Mass
   (pp. 160-166 = pdf 113-116), procession, Vespers, Ablutio, Mandatum, Compline. Noted, not yet judged: the three Lamentation
   lessons hide their text in a "Textus et versio" fold while Lessons IV-VI show it open; chant labels "Missa: …" prefix
   differ from the other days' style; Thursday "Orémus." text line before the Collect whose chant sings "Dóminus vobíscum.
   Orémus." (check p. 161).
2. **Good Friday** (Quad6f): data outline checked against pp. 170-173 (solemn prayers right: biddings carry "Orémus.
   Flectámus génua. Leváte." in the text). To look at on screen; Vexilla Regis (op-vexilla) has no text/English block
   (check p. 177); Tantum ergo / Vexilla labels have no source.
3. **Holy Saturday** (Quad6s): screenshots not seen. Check the litany layout, the font blessing labels, Mass/Vespers end.
4. **Easter** (coordinator's addition; not part of the 7 days in holyweek.html; ask the coordinator what is meant).
5. **Phone pass** (iPhone 13, WebKit) for every day + `python3 tools/check/overlap_check.py plain 'holyweek.html#<day>'
   chromium,webkit` for each day (0 overlaps), and an "all chants drawn" check with a LONG wait (Thursday has 296 chants,
   174,000 px on desktop; under load, the first stats showed 81 undrawn only because drawing was still running).
6. After screenshots in /tmp/hwqc/after/ (before: /tmp/hwqc/before/, may be lost with /tmp).

## How to resume
- `bash /tmp/srv.sh` (or the two http.server lines in README.md). Screenshot script: /tmp/hwqc/scripts/shoot.py
  (`python3 shoot.py OUTDIR Quad6h,Quad6f phone|desk`; tall viewport 390x1700 / 1280x1400, scrolls and screenshots;
  opens all <details>). If /tmp was wiped, rewrite it: load holyweek.html#KEY with localStorage hwRite=1939, open all
  details, scroll to the bottom in 600 px steps, wait, screenshot by viewport. Run ONE browser at a time: the box has
  2 CPUs and the other sessions run browsers too (load 20+ made WebKit time out).
- Data outline per day: /tmp/hwqc_outline.py KEY (prints each block; easy to rewrite: walk HW_TEXT['1939'][KEY]).
- To regenerate tone chants safely: copy js/, gabc/, tools/hw39/ to a scratch dir, run the generator with --write/--gabc
  there, diff against the repo, copy only the intended files (generators write .src files too in some modes).

## Questions for Joseph
- None open from Palm Sunday-Wednesday. (The Réspice change applies his existing ruling; worth a look by ear.)

## Files changed by this QC
tools/hw39/tonepunct.js (new); tools/hw39/build.py; tools/hw39/gen_quad6.js, gen_quad6f.js, gen_quad6s.js, gen_quad6h.js,
gen_quad6h_rites.js, gen_quad6h_abl.js, gen_quad6h_ten.js, gen_quad6h_prime.js (one require line each; gen_quad6f item 22);
tools/hw39/Quad6.src, Quad6m.src, Quad6t.src, Quad6w.src, Quad6h.src, Quad6s.src, Quad6f.src, Quad6f_b.src, Quad6f_c.src;
data/holyweek_text.js (rebuilt); js/app.js (buildJump only); gabc: op-hw-quad6-1, -3, -4, -5; op-hw-quad6m-2, -3, -4, -5,
-6, -9; op-hw-quad6t-2; op-hw-quad6w-1, -2, -5, -6, -8; op-hw-quad6f-01 … -22; op-hw-quad6s-12.
