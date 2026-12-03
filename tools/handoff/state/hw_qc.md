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

## Session 3 Dec 2026 (resumed; in progress)
Thursday fixes so far (all rebuilt with build.py; node --check on generators OK):
- Lamentation lessons I-III: text no longer in a "Textus et versio" fold (Quad6h_ten.src), like Lessons IV-IX.
- Mass labels: "Missa: ..." prefixes dropped; Thursday/Saturday Collect, Postcommunion, Epistle and Gospel labels now in the
  Palm-Monday style ("Dóminus vobíscum · Orémus · Oratio", "Postcommunio", "Léctio Epístolæ ...", "Dóminus vobíscum ·
  Sequéntia ..."). Other Thursday labels: "Ad absolutionem:/Ad Mandatum:/Ad repositorium:" prefixes replaced by the
  same " · " style (Quad6h*.src).
- Thursday Collect: its chant (which sings Dóminus vobíscum. Orémus.) now stands above the "Orémus." text line, as on the
  other days (M39 p. 161 prints "Orémus  Oratio" over the Collect).
- Gospel title line "✠ Sequéntia ..." now above its chant (Quad6h, Quad6m), as the lesson titles.
- Spelling to the Missal: cena / cenávit (M39 pp. 161, 162, 164: "Domínicam cenam", "postquam cenávit", "Et cena facta",
  "surgit a cena"; Vespers "Cenántibus", p. 165), "obédiens" (p. 162), "exémplum" lower case (p. 164), "incœpta"
  (p. 160). gabc op-hw-quad6h-05, -06 regenerated (gen_quad6h_rites.js pointing text: cena).
- op-hv-considerabam.gabc: the bar sat on the syllable "qui" (drawn as "qui" in red under a bar); moved before it
  (Triduum p. 79 prints "e-rat | qui cognósceret me").
Tools: /tmp/hwqc/scripts/cmp.py (text vs OCR; OCR=/tmp/hwqc/tri_all.txt for the Triduum, tesseract of pdf pp. 3-70),
/tmp/hwqc/scripts/shoot2.py OUT DAY desk|phone FROM TO (strips + montages).
- Ablutio responsories op-abl-r01..r10: the "*" carried the last syllable's notes ("ma: *(eed)"); the page's gabc filter
  turned that into an empty "^" syllable, and in r03 a stray hyphen was drawn ("nostras: *-"). Now "ma:(eed) *(:)", the
  form every other gabc on the site uses. (Old copies /tmp/hwqc/gabc_abl_before/.) Renderer note for main: app.js
  exsurgeGabc's last "*" regex backtracks over the optional "^" (lookahead should be [^(^]); not changed (not HW-scoped).
- Pange lingua (Thursday procession): Latin text + English block added above the chant, source "Triduum O.P. 1927,
  pp. 72-74" (English: AI translation, labelled). Thursday DONE (desktop all screens seen).
Good Friday (Quad6f):
- Vexilla Regis: the Missal p. 178 gives only the incipit ("incipiatur Hymnus Vexílla Regis pródeunt"); the Triduum pp.
  206-208 prints all 7 strophes with notes. Added the Latin text block (Triduum) + English (AI translation, labelled);
  label "Vexilla Regis (Triduum O.P. 1927, pp. 206-208)".
- Tantum ergo label: "(Triduum O.P. 1927, p. 206: "pag. 72", the melody of Maundy Thursday)" (p. 206: "intonante Tantum
  ergo Sacraméntum, pag. 72, Conventus totam hanc Strophen cantaverit"; Missal p. 177 likewise).
- Réspice text after Super ómnia: punctuation to the Missal p. 177 ("tuam; pro qua ... nocéntium : et Crucis"); it had the
  Wednesday p. 160 pointing. Chant unchanged (Triduum p. 205).
- Text vs Missal OCR pp. 166-179: no other differences. Desktop screens from the Solemn Prayers to the end seen: fine.
- (helper 2, 3 Dec morning) Desktop screens of the Lessons/Tracts (/tmp/hwqc/after/f_desk_a) and of the Adoration to the
  end after the Vexilla/Réspice edits (/tmp/hwqc/after/f_desk_c) seen: fine, 0 undrawn, 0 console errors.
- op-vexilla.gabc made to match the Triduum it is labelled with (pp. 206-208, read on the scan, pdf pp. 106-107): the
  Antiphonarium transcription had half bars "(;)" where the Triduum prints quarter bars after lines 1 and 3 of each
  strophe -> "(,)"; the Triduum's double bar after the cantor's intonation "pródeunt" (p. 206) -> "(::)"; "Crucis" capital
  (strophes 1 and 7, as printed); the <alt> "Ad sequentem Stropham genuflectatur." before strophe 6 removed (the Triduum,
  p. 207, prints "6. O crux ave" with no rubric; the <alt> also kept "6." from being drawn red like the other numbers).
  gregorio OK. Old copy /tmp/hwqc/gabc_vex_before/.
- Noted, not changed (site-wide design in js/names.js: "Chant ... is not changed"): the Pope prayer's text shows
  "Papa nostro Leóne" but its chant sings "N.". Question for Joseph.
- Good Friday DONE on desktop.
Holy Saturday (Quad6s), helper 2, 3 Dec morning; desktop screens /tmp/hwqc/after/s_desk (all 18 montages seen):
- Found already done by the stopped helper at 07:20 (not logged before): op-exsultet-3 "divísus" (Missal p. 182; the
  Triduum p. 264 prints "divísos"; header comment says so) and op-exsultet-5 "Chri stum" -> "Christum".
- op-exsultet-5: the Triduum p. 268 (pdf 137, read at 300 dpi) ends the Exsultet with a sung "℟. Amen." on its own
  staff, notes e f (c3 clef); the gabc stopped at "sæculórum." -> added "<sp>R/</sp>. A(e)men.(f) (::)". gregorio OK.
  Old copy /tmp/hwqc/op-exsultet-5.pre_amen.gabc.
- Lesson I chant showed "multiplicámini,;": the Triduum p. 270 prints "multiplicámini, ʒ et repléte" and the flex is drawn
  as ";" -> gen_quad6s.js pt now "multiplicámini ‡" (comment added); op-hw-quad6s-02 regenerated in scratch /tmp/hwsite2
  (diff: that one word only), copied in. node --check OK, gregorio OK.
- Gospel title line "✠ Sequéntia ... Matthǽum. c. 28" stood below its chant: moved above it, as Thursday and Monday.
- Labels to the Palm-Monday " · " style (Quad6s.src, Quad6s_font.src): Epistle "Léctio Epístolæ beáti Pauli Apóstoli ad
  Colossénses · ...", Gospel "Dóminus vobíscum · Sequéntia sancti Evangélii secúndum Matthǽum · ...", lesson orations
  "Orémus · Oratio post Lectionem I: ...", Vespers "Dóminus vobíscum · Orémus · Postcommunio · ...", the font blessing's
  "Ad fontem:/Benedictio fontis:" prefixes dropped (the section head says it), f4's doubled "(tonus solemnis
  Præfationis)" and stray "Deus: ·" removed, "Præfatio, X" -> "Præfatio · X". Rebuilt; outline diff = these lines only.
- Checked and kept as printed: litany repeats (Sancte Pater Dominice x2, Sancta Catharina x3, Sancta Agnes x2: Missal OCR
  lines 26828-26884), font prayer "Fílium tuum. Qui tecum" (Appendix, as printed), the two Concede texts (ruling).
- Holy Saturday DONE on desktop.
Phone pass and checks (helper 2, 3 Dec morning; the box restarted at 08:13, /tmp and the repo survived):
- Phone (WebKit iPhone 13): Palm Sunday (procession + Mass, /tmp/hwqc/after/phone, phone_palm_mass), Monday, Tuesday,
  Wednesday, Good Friday: full scroll-through montages seen. Thursday and Saturday are too long for one locked run on the
  phone (the page grows to ~50,000 px while drawing): spot shots of every place fixed today (/tmp/hwqc/after/spot_h,
  spot_s, scripts/spot.py): Lamentation I open, Mass Collect/Epistle/Gospel order and labels, Pange lingua, Ablutio,
  Mandatum, Compline; Saturday blessing of fire, Exsultet, Lesson I, font Preface labels, litany, Epistle, Gospel, Vespers.
- tools/check/overlap_check.py plain, all 7 days, chromium AND webkit: 0 overlaps, 0 outside, 0 dupes, 0 unfit.
- "Every chant drawn" (scripts/drawall.py: all folds opened, every .hw-chant forced, polled until nothing loads, Chrome
  1280): Quad6 45/45, Quad6m 19/19, Quad6t 43/43, Quad6w 49/49, Quad6h 296/296 (114 s), Quad6f 67/67, Quad6s 55/55 Holy
  Week chants; every other chant on the pages drawn too; 0 "could not be drawn", 0 console errors.
- NOT Holy Week code, for main (not changed): (1) Palm Sunday (and every Advent/Lent Sunday on the Mass page): the heading
  says "Benedicamus Domino" but the chant drawn is "Ite, missa est" (js/app.js buildOrdinary, line ~1343, picks
  find('Ite II'); op-g28-ky-II-ite.gabc holds only the Ite; the Benedicamus is its own file op-g28-ky-II-benedicamus,
  "Benedicamus II", G28 p. 126*): 'Ite II' -> 'Benedicamus II' would fix it. 'Ite V' (C79s) has no Benedicamus in its file
  either. (2) A small dagger-like mark is drawn under the staff where a gabc puts "<sp>V/</sp>.(z0::c4)" (custos + double
  bar + clef change on the verse sign; e.g. 6359.gabc, Tuesday Gradual "Ego autem"; 48 gabc files use the pattern).
  (3) holyweek.html / js/ui.js changed at 07:54 and js/app.js at 08:06 by another session (header: 3 language buttons).
- Passion leftovers: done, see passion.md "Done 3 Dec morning" (no double bar before "Hic pausatur": Proc. p. 436 prints
  a single bar after the death cadence; v4 PDFs in tools/passion/pdf/).
QC STATUS: all 7 days done (desktop + phone + overlap + all chants drawn). Item 4 of the old list ("Easter") still needs
the coordinator to say what is meant.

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
Added 3 Dec morning (helper 2): gabc/op-vexilla.gabc, gabc/op-exsultet-5.gabc (Amen), gabc/op-hw-quad6s-02.gabc;
tools/hw39/gen_quad6s.js (Lesson I pointing + comment), tools/hw39/Quad6s.src, tools/hw39/Quad6s_font.src,
data/holyweek_text.js (rebuilt); tools/passion/scratch/render_pdf.py; tools/passion/pdf/*_v4.pdf (new);
tools/handoff/state/hw_qc.md, passion.md. (op-exsultet-3 "divísus" and op-exsultet-5 "Christum" were the stopped
helper's, 07:20.)
