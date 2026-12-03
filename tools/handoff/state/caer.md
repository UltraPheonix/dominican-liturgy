# Caeremoniale O.P. 1869 on rubrics.html (helper "caer", 3 Dec 2026)
Joseph: "Can we put the text of the ceremonial in the rubric section as well as the bottom, and cite it like the rubrics".
Source: /home/claude/dl/caer/caer1869.pdf (694 pp., 600 dpi bilevel, no text layer). Cross-checks: bc.pdf (Bonniwell 1946),
ceremonial-1877.pdf. Map of the book: tools/caer/toc.md. Anchors: tools/caer/ids.md (caer-<n>).

## How it is built
- Text: tools/caer/text/<pXcYaZ>.txt, one per Article, proofread line by line on the page images (format in tools/rubrics/caer.py).
- tools/rubrics/caer.py renders them; tools/rubrics/build_rubrics.py calls it (new part "Cæremoniale O.P. (1869)" after the
  Missal's rubrics, plus a "Sources" list at the bottom of the page, which did not exist before; the Missal is cited there too).
  Also adds each paragraph's English to data/rubtext.js under the same id. Run: python3 tools/rubrics/build_rubrics.py
- Page images used for proofreading: /tmp/caer/pg/<pdf>.png (1100 px), OCR /tmp/caer/full/<pdf>.txt (tesseract lat, 300 dpi).
  pdf = printed + 16 for pp. 119-459.
- Conventions: the book's line-initial continuation guillemets are dropped (opening « and closing » kept); æ/œ kept as printed;
  {N} = page break (shown as [p. N] in the Latin); footnotes are their own pair (#caer-<n>-n1) after their paragraph;
  printer's slips kept as printed (list below).

## FILES FOR THE BIG PUSH (helper A, 3 Dec ~17:40; add to helper 7's list below)
- tools/caer/text/p2c1a2.txt, p2c1a3.txt, p2c1a4.txt, p2c1a5.txt (all new)
- tools/rubrics/caer.py (ORDER: p2c1a2-p2c1a5 after p1c2a4; intro names the altar, vestments, organ, bells), rubrics.html,
  data/rubtext.js (rebuilt)
- data/friars.js (F73, F74, F76, F77, F78, F79 new; F23 text + cite), tools/friars/rubrics.md
- js/app.js (3 edits, exact lines): friarsX, the line after `if (x === 'sun3')`: comment + `if (x === 'cappa') return ...`;
  procOf, after the S0202 line: 2 comment lines + `if (key === 'S1102') return {id: 'defuncti', ..., after: true};`;
  drawMass, before `buildJump(main);`: comment + `if (proc && proc.after) main.appendChild(...)` (the link after the Mass)
- tools/proc/proc_data.py (new section 'defuncti', appended at the end), tools/proc/build_proc.py (one line: item 'note'),
  processions.html (rebuilt)
- tools/caer/toc.md, tools/caer/ids.md, tools/handoff/state/caer.md

## FILES FOR THE BIG PUSH (helper 7, final 3 Dec; Joseph wants one push at the end)
- tools/caer/text/p2c2a3.txt (new), tools/caer/text/p4c1a1.txt (new), tools/caer/text/p3c2a2.txt (new),
  tools/caer/text/p4c1a7.txt (changed: now whole)
- tools/rubrics/caer.py (ORDER: p2c2a3, p4c1a1, p3c2a2 added), rubrics.html, data/rubtext.js (rebuilt)
- data/friars.js (F63-F72), tools/friars/rubrics.md
- tools/caer/toc.md, tools/handoff/state/caer.md
- js/app.js NOT changed by helper 7.

## Done (on the page, local build; not pushed)
- Pars III c.2 a.4 Sacerdos in Missa majori: nn. 1273-1307, pp. 369-379 (pdf 385-395). [batch 1]
- Pars II c.2 a.2 Choir at the conventual Mass: nn. 683-707, pp. 195-202 (pdf 211-218). [batch 2]
- Pars II c.2 a.4 Bows, genuflexions, prostrations super formas, the Venia, the Blessed Sacrament in choir: nn. 736-806, pp. 209-229 (pdf 225-245). [batch 3]
- Pars III c.2 a.5 Holy Communion (friars, ministers, priest): nn. 1308-1333, pp. 379-388 (pdf 395-404). [batch 4]
- Pars II c.2 a.5 Priest and ministers: bows, genuflexions, the Blessed Sacrament: nn. 807-858, pp. 229-244 (pdf 245-260). [batch 5]
- Pars III c.1 a.3 Cross-bearer, holy water, thurifer: nn. 946-972, pp. 277-287 (pdf 293-303). [batch 6; not yet seen in Chrome: coordinator asked for no browser/tesseract at the time]
- Pars III c.1 a.4 Acolytes: nn. 973-1014, pp. 287-300 (pdf 303-316). [batch 7, helper 2; Chrome check pending]
- Pars III c.1 a.5 Subdeacon: nn. 1015-1046, pp. 301-312 (pdf 317-328). [batch 8]
- Pars III c.1 a.6 Deacon: nn. 1047-1079, pp. 312-323 (pdf 328-339). [batch 8]
- Pars III c.2 a.3 Private Mass: nn. 1195-1272, pp. 348-369 (pdf 364-385). [batch 9]
- Pars IV c.1 a.2 §§3-4 Palm Sunday, Mon-Wed of Holy Week: nn. 1404-1425, pp. 411-416 (pdf 427-432). [batch 11; file p4c1a2.txt]
- Pars IV c.1 a.4 Good Friday, whole: nn. 1479-1518, pp. 432-443 (pdf 448-459). [batch 11; file p4c1a4.txt; §§4-5 proofread by helper 3]
- Pars IV c.1 a.3 Maundy Thursday, whole: nn. 1426-1478, pp. 416-431 (pdf 432-447). [batch 12, helper 3; file p4c1a3.txt]
- Pars IV c.1 a.5 Holy Saturday, whole: nn. 1519-1539, pp. 443-450 (pdf 459-466). [batch 13, helper 3; file p4c1a5.txt]
- Pars III c.1 a.2 §5 Servers of private Masses: nn. 932-945, pp. 273-277 (pdf 289-293). [batch 10; file p3c1a2s5.txt]
- Pars IV c.1 a.2 §2 (part) Passion Sunday and its week: nn. 1399-1403, p. 410 (pdf 426). [batch 14, helper 4; in p4c1a2.txt, section p4-c1-a2-s2]
- Pars IV c.1 a.6 Paschaltide, whole (§§ I-VII, Easter to the Dedication): nn. 1540-1604, pp. 451-472 (pdf 467-486; pp. 460-461 from the Krakow djvu). [batch 15, helper 4; file p4c1a6.txt]
- Pars I c.2 a.1 De quo Missa celebranda est singulis diebus (division of Masses, conventual, votive, private Masses): nn. 339-365, pp. 87-96 (pdf 105-114). [batch 16, helper 4; file p1c2a1.txt; first in ORDER]
- Pars I c.2 a.2 De Orationibus dicendis in Missa: nn. 366-386, pp. 96-104 (pdf 114-122); the Tabula Orationum (pp. 100-101) is #caer-377b, one row per line (" | " between the columns), its notes #caer-377b-n1..n5. [batch 17, helper 4; file p1c2a2.txt]
- Pars IV c.2 a.1 De Processionibus, whole (§§ I-X): nn. 1712-1772, pp. 507-525 (pdf 521-539; the Article ends on p. 525,
  Art. II De Receptionibus begins p. 526). [batch 20, helper 6; file p4c2a1.txt; in ORDER after p4c1a7; caer.py intro now
  names "the processions"]. Friars: F58 (end of Mass, third Sunday of the month: the procession of the Blessed Sacrament,
  nn. 1739-1742, 1748-1749), new friarsX condition x 'sun3' (js/app.js, one line after the 'key:' line).
- Pars IV c.2 a.7 De Officio et Missa et Processione pro Defunctis, whole (§§ I-VII, to the Explicit of the book): nn. 1972-2008,
  pp. 600-614 (pdf 614-628; OCR run under the lock; proofread on the full page images /tmp/caer/pg/NNN.png). [batch 21, helper 6;
  file p4c2a7.txt; in ORDER after p4c2a1]. Friars: F59 (C114o), F60-F61 (S1113, the four anniversaries), F62 (C114s, the
  weekly procession for the dead after Mass).
- Friars' lines before Mass (Joseph 09:59; task 4, helper 6): Ash Wednesday FA1 (1939 n. 1377-1378 / 1960 M65 p. 39 n. 1),
  FA2 (n. 1379), FA3 (n. 1381), FA4 (n. 1383), anchored on the blocks of data/ashes.js through js/app.js friarsHw (gate now
  also lets ASHES[state.key] through, both calendars; f.cal honoured); Candlemas FC1-FC3 (nn. 1620, 1379, 1621, 1622,
  1725-1729) on a new strip k 'pre' (massSequence item 'frpre' + one render line). Note left in ashes_pope.md.
- Pars I c.2 a.3 De ordinandis cæteris partibus Missæ: nn. 387-433, pp. 104-117 (pdf 122-133; pp. 116-117 = the missing leaf,
  read on the Krakow djvu file 0072_0001.djvu, rendered /tmp/caerdl/s0072L.png, s0072R.png; djvu file N = pp. 2N-28, 2N-27).
  [batch 22, helper 6; file p1c2a3.txt; in ORDER after p1c2a2]. No friars' lines (the priest's parts only). toc.md: §VI is
  n. 429, Art. IV begins n. 434 (was 424).
- Pars I c.2 a.4 De Missa celebranda extra propriam Ecclesiam: nn. 434-457, pp. 117-125 (p. 117 from the djvu; pp. 118-125 =
  pdf 134-141; pdf 142 blank, 143 = Pars II title). [batch 23, helper 6; file p1c2a4.txt; in ORDER]. No friars' lines.
  Pars I c.2 is now whole on the page (a.1-a.4).
- js/app.js (coordinator's request, 3 Dec): friarsLines keeps the citation apart (ln.cite); rubLine draws it with citeNodes(), each
  Caer. number linked to rubrics.html#caer-<n> (class caer-ln). node --check OK; tested Quad3w conv fr=1: 37 links, no errors.
- Pars II c.2 a.3 De cantu divini Officii et Missæ, whole: nn. 708-735, pp. 202-209 (pdf 218-225). [batch 24, helper 7; file
  p2c2a3.txt; in ORDER after p2c2a2]. Friars: F63 (rSa, n. 732 = M39 p. 44 n. 23: the Sanctus not drawn out, the elevation
  waits for its end; 1939 with M39, 1960 Caer. only). Chrome (t15.py) both widths, both calendars, fr=1/0: OK, no errors.
- Pars IV c.1 a.1 Ab Adventu usque ad Feriam IV Cinerum, whole: nn. 1334-1374, pp. 391-403 (pdf 407-419). [batch 25, helper 7;
  file p4c1a1.txt; in ORDER before p4c1a2; the Caput's list of its 7 Articles, p. 391, not transcribed]. Friars: F64 (Adv3w,
  n. 1342), F65 (Adv3s, n. 1343), F66 (the hymn Benedictus es, n. 1343 "quotiescumque prædictus Hymnus cantatur": Adv3s,
  Quad1s, EmbSatSept, the Masses that have chant 6986), F67 (Dec25_1 conventual: Lauds after the Communion; 1939 M39 p. 20 +
  Caer. nn. 1360-1361; 1960 M65 p. 15, read on the scan). Chrome both widths/calendars, fr=1/0: OK, no errors.
- Pars IV c.1 a.7 De Rubricis propriis ... in Festis Sanctorum, now WHOLE (§§ I-XV): nn. 1605-1711, pp. 472-506 (pdf
  486-520); helper 7 added §§ I-II (nn. 1605-1618) and IV-XV (nn. 1627-1711) to p4c1a7.txt (§ III by helper 5). Pages pdf
  493-520 read directly on page images rendered without OCR (/tmp/caerw/pgtmp/NNN.png, halves /tmp/caerw/hNNNa/b.png; the lock
  queue was long); pdf 493-498 OCR'd later and cross-checked. Friars: F68 (S0804 procession after Terce, n. 1664), F69 (S0815,
  n. 1667), F70-F72 (All Souls Mass, n. 1688). Chrome both widths/calendars, fr=1/0: OK, no errors. [batch 26]
- Pars III c.2 a.2 De Defectibus in celebratione Missarum occurrentibus, whole: nn. 1116-1194, pp. 336-347 (pdf 352-363;
  read on page images rendered without OCR, /tmp/caerw/pgtmp/). [batch 27, helper 7; file p3c2a2.txt; in ORDER before p3c2a3].
  The book's italic sub-headings (De Defectu panis, ...) are their own sections (#caer-p3-c2-a2-s1a ... -s4g). No friars' lines
  (the priest's part only). Chrome: anchors resolve, no dup ids, no errors.

- Pars II c.1 a.2-a.5 (altar furnishings, vestments and colours, organ, bells): nn. 488-631, pp. 137-176 (pdf 153-192).
  [batch 28, helper A; files p2c1a2-p2c1a5.txt; OCR run under the lock; every line proofread on /tmp/caer/pg/NNN.png halves
  (/tmp/caerw/hNNNa/b.png); uncertain digits at 400 dpi]. Art. III begins at n. 534 (toc said 539), Art. IV at n. 574.
  Footnote of a § heading: put after the paragraph before it, its English beginning "[Note to the heading of §. II.]"
  (#caer-540-n2, #caer-575-n1). "Cærem. C." / "Cær. C." = the Ceremonial of Ciantes (n. 583 note: "Cæremoniale Ciantes").
  Friars: F73 (organ, rKy), F74 (Credo never on the organ), F76 (no organ at Requiems), F77 (organ at the elevation), F78
  (cappa at Mass, new friarsX 'cappa'), F23 + n. 588. Chrome both widths, both calendars, fr=1/0: OK, no errors; mass_sweep
  "cases 224 flagged 0" (PORT=8765: its default 8768 server had gone).
- Joseph's 14:12 ruling 1 (the All Souls procession): processions.html#defuncti (Processionarium pp. 292-300: the rubrics,
  the eight stations with responsories, Gospels, versicles and prayers, the Libera me with its five verses, Kyrie, Pater,
  the closing prayers, De profundis), words only, the notes not yet typeset (a site note says so); Mass page: procOf S1102
  ("After Mass", link at the head and again after the end of the Mass), friars' line F79 (x 'key:S1102'). Only on S1102:
  M39 p. 609 says the sung Mass is the first ("eamdem adhibeat, qui Missam cum cantu celebrat"); S1102_2/_3 are read Masses.
  Both calendars (Joseph 17:07: processions follow the 1939 books). Chrome: S1102 1939 2026-11-02 and 1960 2027-11-02 OK.

## RESUME HERE (helper A "Mass helper", 3 Dec ~17:40)
- DONE: the whole Caeremoniale list of helper 4 is now on the page (Pars II c.1 a.2-a.5 was the last part). Joseph's 14:12
  ruling 1 (All Souls procession) done. See Done and FILES FOR THE BIG PUSH (helper A).
- PROPOSED FIXES (not applied: data changes go through tools/audit/fixes; the Mass page differs from the books):
  1. Colours of votive Masses (Mass page header): C47pass (de Poenis seu Passione) shows Red; M39 p. 56 n. 4 "In Missis votivis
     de Passione Domini ... [violaceo]" and Caer. n. 562 p. 159: Violet. C104s (tempore mortalitatis) shows White; M39 p. 56 n. 4
     "Pro vitanda mortalitate" and Caer. n. 562: Violet. C89s (in electione Summi Pontificis) shows White; M39 p. 56 n. 2 "in
     Missa pro eligendo summo Pontifice" and Caer. n. 559 p. 158: Red. Fix: "color" in data/masses.js via a fixes json
     (C47pass "red" -> "violet"; C104s, C89s add "violet", "red"); both calendars (Joseph 17:07). Possibly also C93s (pro
     Fidei propagatione, White now): M39 n. 4 "et pro ceteris hujusmodi" (violet) -> question for Joseph.
  2. Maundy Thursday (holyweek.html, data/holyweek.js): nothing says that all the bells are rung during the Gloria and then
     silent (the clapper) until the Gloria of Holy Saturday (Caer. nn. 617-619, p. 173; the Holy Saturday text already says the
     bells "silent since Maundy Thursday" ring again). Proposed: one rubric line at the Gloria of Quad6h, after checking M39.
  3. Booklets (js/booklet.js extrasOf, helper C's lane): the All Souls procession (proc-defuncti, after Mass) is not yet in the
     booklets; loadProc reads word-only pieces only for 'corpus' (would need 'defuncti' too) and posture() says "Before Mass".
- STILL OPEN: the chant of the procession's responsories (Processionarium pp. 245-262, 285-288): to typeset (GregoBase
  Dominican scores first; the a1-a4 Antiphonarium gabc in tools/chant/pieces is post-conciliar, reference only).

## Resume here (helper 7 "Mass helper", stopped 3 Dec at Joseph's request: wind down)
- DONE and tested (not pushed): II c.2 a.3, IV c.1 a.1, IV c.1 a.7 (whole), III c.2 a.2. See "FILES FOR THE BIG PUSH".
- NEXT (the only part of helper 4's list left): Pars II c.1 a.2 altar furnishings (pp. 137-148, pdf 153-164), a.3 vestments
  and colours (pp. 148-162, pdf 164-178), a.4 organ (pp. 162-167, pdf 178-183), a.5 bells (pp. 167-176, pdf 183-192). No OCR
  and no page images yet for pdf 153-193: render them with pdftoppm (see /tmp/caerw/ocrr.sh; tesseract only under the lock) or
  read on page images directly as helper 7 did. Possible friars' lines: a.4 §2 organ at Mass (n. 582 ff.), a.5 §3 bells
  during Mass (nn. 616-619).
- Tools: /tmp/caerw/zoom.sh PDF X Y W H (400 dpi crop); /tmp/caerw/t15.py anchors 'key|date|cal|fr|ordo|regex' ... (Chrome test,
  run under flock). Open questions: Q-C4, Q-C5 (below).

## Resume here (helper 6 "Mass helper", 3 Dec, from ~11:00)
- Tasks 1-4 DONE (task 3 = Pars I c.2 a.3-a.4, batches 22-23). Next if asked: helper 4's remaining list (Pars II c.1 a.2-a.5, II c.2 a.3, III c.2 a.2, IV c.1 a.1, a.7 rest);
  a.4 (nn. 424-458), then the rest of helper 4's list; (4) the anchor before Mass for the blessings of ashes and candles
  (Joseph 09:59) + Caer. friars' lines nn. 1388-1390 / 1619-1624; coordinate with the ashes helper in
  tools/handoff/state/ashes_pope.md; (5) friars' lines for each chapter.
- Scratch: /tmp/caerw/proc2.txt (the pp. 516-525 text as appended), test /tmp/caerw/t11.py, backups app.pre6.js, friars.pre6.js.

## Resume here (helper 5 "Mass helper", stopped 3 Dec ~10:00 at the coordinator's request: winding down, push)
- ON THE PAGE (built, tested): batch 18 Pars IV c.1 a.2 §1 Ash Wednesday + §2 nn. 1392-1398 (Lent), pp. 403-409 (pdf
  419-425), in p4c1a2.txt (Art. II now whole, nn. 1375-1425); batch 19 Pars IV c.1 a.7 §III Festa Februarii (Candlemas),
  nn. 1619-1626, pp. 475-478 (pdf 489-492), new file p4c1a7.txt (only §III; heading "Articulus VI." as printed), in ORDER.
- Friars: F52 Quad1w, F53 Quad1s (n. 1394), F54 Quad2 (n. 1395), F55/F56 S0202 (nn. 1623-1624; F56 at the start of the
  Oblatio section, after the Offertory chant); F15/F21/F44 cites + nn. 1388/1389/1390; the Low Mass last-Gospel line renumbered
  F48 -> F57 (it clashed with the Pentecost F48; ids are documentation only, js/app.js does not read them). rubrics.md updated.
- PARTIAL, NOT ON THE PAGE: tools/caer/text/p4c2a1.txt (processions, Pars IV c.2 a.1) has §§ I-V proofread, nn. 1712-1748,
  pp. 507-516 (pdf 521-530). It is NOT in caer.py ORDER (so the build ignores it). To resume: proofread pp. 516-526
  (pdf 530-540; n. 1749 begins at the foot of p. 516 with a note running onto p. 517; page halves /tmp/caerw/h5NNa/b.png,
  OCR /tmp/caer/full/5NN.txt, draft /tmp/caerw/d-proc.txt), append §§ V (rest)-X, then add 'p4c2a1' to ORDER after
  'p4c1a7' and rebuild. No friars' lines yet: §II (procession before Mass) is not drawn on the Mass page (see Q-C1); §V's Mass
  with two hosts on the 3rd Sunday (n. 1739) could take one.
- THEN, in this order: Pars IV c.2 a.7 Office, Mass and procession for the dead (pp. 600-615, pdf 614-629; OCR not run yet);
  Pars I c.2 a.3 (nn. 387-423, pp. 104-117; pp. 116-118 cross the missing leaf: read them on the Krakow djvu, see helper 4's
  log), a.4 (nn. 424-458, pp. 117-127); then the rest of helper 4's list below.
- NB another helper is building the ashes rite (data/ashes.js, tools/ashes/, gabc/op-ash-*): that may answer Q-C1 for Ash
  Wednesday; friars' lines for it could then cite Caer. nn. 1376-1386.

## Resume here (updated by helper 4, 3 Dec)
- Helper 4 did Passion Sunday (batch 14), Paschaltide a.6 (batch 15), Pars I c.2 a.1 (batch 16): see its log below.
- REMAINING Mass-related chapters, in toc order (task 3 of helper 4's brief), not yet on the page:
  Pars I c.2 a.3 the other parts of Mass (nn. 387-423,
  pp. 104-117; NB pp. 116-118 cross the missing leaf of caer1869.pdf: use the Krakow djvu), a.4 Mass outside one's own church
  (nn. 424-458, pp. 117-127); Pars II c.1 a.2 altar furnishings (pp. 137-148), a.3 vestments and colours (pp. 148-162), a.4 §2
  organ at Mass, a.5 §3 bells during Mass (nn. 616-619); Pars II c.2 a.3 chant of the Mass (nn. 708-735, pp. 202-209);
  Pars III c.2 a.2 defects (nn. 1116-1194, pp. 336-348); Pars IV c.1 a.1 Advent/Christmas (pp. 391-403), a.2 §§1-2 Ash
  Wednesday (blessing of ashes) and Lent (nn. ~1370-1398, pp. 403-410); a.7 saints (Candlemas etc., pp. 472-507);
  Pars IV c.2 a.1 processions (pp. 507-526), a.7 Office, Mass and procession for the dead (pp. 600-615).
## Resume here (earlier, helper 3, 3 Dec)
- Everything in the brief is done and seen in Chrome (see the helper 2 and 3 logs below). Possible next parts, if asked:
  Passion Sunday nn. 1399-1403 (p. 410, pdf 426); Easter, Pars IV c.1 a.6 (n. 1540, p. 451 = pdf 467).
- Method: /tmp/caerw/ocrr.sh FIRST LAST (under flock) -> /tmp/caerw/draft.py FIRST LAST -> proofread each line on
  /tmp/caer/pg/<pdf>.png (split in halves) -> tools/caer/text/<file>.txt -> add to caer.py ORDER -> build_rubrics.py.
  build_rubrics.py now carries main's shell.css / js/shell.js lines: re-read before editing it.

## Printer's slips kept as printed
- n. 1000 "aliquod ictibus campanula" (= aliquot); n. 997 "venerunt.," (stray point); n. 981 "suó" (accent as printed).
- n. 1017 "facta ut prius rentia" (= reverentia); n. 1040 "(Miss.) 810.)" (the "(V. n.°" is missing); n. 1059 "ita depositum" (= dispositum);
  n. 1063 "nisi SS. Sacramentum sit expositum)" (no opening parenthesis); n. 1079 "extra Missa" (= Missam).
- n. 1272 "acesserat Deinde" (= accesserat; no full stop), n. 1258 "ususque" (= usque), n. 1253 "Memento « etiam" (stray guillemet dropped).
- n. 934 "labitudinem" (= latitudinem); n. 936 note 2 "Ministri]" (stray bracket).
- n. 1065: the book prints a note mark (1) but no note is printed on p. 319 or later; said so in the English.
- n. 1435 "Puter noster"; n. 1445 "1445 «" (no point after the number); n. 1452 "Dominus robiscum" (said in the English); n. 1469
  "(qui Sacerdotes fuerint. Ord." (no closing parenthesis); n. 1475 "Subdiaconus vero. et" (stray point); n. 1523 "(induti Dalmaticis" (no closing parenthesis);
  n. 1534 "Dominus vobicum" (said in the English); n. 1538 has a closing » but no opening «.
- n. 1281 "notatsi" (= notatis). n. 808 "apreat" (= appareat). n. 816 "Statera sacro"; n. 816 note "vel ac ipso receditur" (= ab); n. 828 note "proplitibus".
- nn. 1400-1401: the quotation opened at 1400 has no closing » (said in the English of 1401).
- n. 1542 closing » with no opening «; n. 1548 « not closed before 1548b opens a new «; nn. 1564b, 1599, 1600 quotations not closed.
- Double points kept: n. 1554b "Gratiam..", n. 1555 "etc..", n. 1560 "resurrexit..", n. 1592b "Gloria.." and "etc..".
- n. 1558 "ad Primam; Tertiam"; n. 1570 "ant Vigilia" (= aut; said in the English); n. 1580 "Sanctus. et Agnus";
  n. 1595b note 2 "seme tantum" (= semel; said in the English) and a closing » with no opening «.
- No point after the number: nn. 1560, 1578, 1584; n. 1588 printed "1588:".
- Running heads "ART. V." on pp. 455-456, 469-471 (not in the text). The saints' article on p. 472 is headed "ARTICULUS VI."
  (the Index rerum says VII).
- n. 352 "quo fit Officium. alia" (point for comma); n. 358 "acceptatis. sive"; n. 359 "expressis. videlicet"; n. 361 "Oratione. Quæsumus";
  n. 345 "Miss.. VI"; nn. 344 no point after the number. n. 341 "Secreta" (the a is broken).
- Helper 5: n. 1375 "usquo ad Dominicam" (= usque) and "n.is 782"; n. 1379 "Altare. usque"; n. 1381 "Hebdomadæ. Antiphona"
  and "(Ibid.)" with no closing »; n. 1383 "Hebdomadario. quem", "receperit. tenens" (points, checked at 400 dpi); n. 1382
  "asperget" (twice, also n. 1383); n. 1396 closing » with no opening « (said in the English); n. 1621b "destribuat";
  n. 1625 "Præfatio. Et te". Normalised: broken letters (n. 1388 "Ministri et", n. 1392 note "ea finita"), missing
  spaces (n. 1394b ".).Oratio", n. 1619 "proprium.In", "Vesperispost"), n. 1621 "Ver sus" at a line end.
- Helper 6 (processions): n. 1750b "alioquorum" (= aliquorum; said in the English); n. 1753b note 1 "attamén" (accent as
  printed) and "quod horam" (= quoad; said in the English); n. 1757 "a Choro. et facta" (point for comma); nn. 1758, 1759,
  1759b quotations not closed (said in the English); n. 1772c "Capituli, Generalis". Normalised: n. 1751b "collocet ,V."
  (broken opening parenthesis), specks n. 1754 "Completorio, .fiat", n. 1755 "Antiphona,.Fratres", n. 1758 "(si · ipse";
  n. 1764 note "Ora io" (broken t).
- Helper 6 (the dead, p4c2a7): n. 1977b "Pater noster. (Ord.) totum", "in ea voce. qua"; n. 1978c "legere debent. et";
  n. 1980 "et supra. vel", "impedita. et"; n. 1982 "Feriis. (uti", "Fratrum. Missa"; n. 1983b "solemnissimam. et", note
  "suffragetur anima" (= animæ); n. 1985 "Protomartyris. S. Joannis"; n. 1987 "Præsbyterum" (said in the English); n. 2000
  "determinatam" (said in the English); n. 1979 "Prima Oratio. si". Quotations opened with » instead of «: nn. 1985, 1993c (said
  in the English); line-initial » continuing a quotation dropped at nn. 1987-1993, 2000, 2001b-e, 2007. Not closed: nn. 1977,
  1977b (said in the English). Normalised: n. 1976 "Chorosecundum", n. 1978c "uno;. in", n. 1988 "dio" (broken e),
  n. 1994 "parem" (broken c, = pacem), n. 2007 "A porto" (broken a), n. 2008 "Requiescunt" (read as Requiescant).
- Helper 6 (p1c2a3): n. 393 "Hymnus. Benedictus es" (point); no point after the number: nn. 403, 430. Normalised: n. 393
  "es.Similiter", n. 398 "contihgunt", n. 400 "Itêm" (an accent-like speck), n. 412 "IV.Cinerum", n. 416 "416.. «",
  n. 421 "Præfatione.dicitur", n. 404g "vel" under an ink blot, n. 402 "infra scriptis" under an ink blot.
- Helper 6 (p1c2a4): n. 450 and n. 441 quotations (see the English notes); n. 452 quotation not closed; n. 436 "23. Maii
  1853" but n. 439 "23. Maii 1835" (as printed). Normalised: n. 436 missing spaces "12.Nov.1831.)Idem", n. 454 "probibente"
  (broken h), n. 455 "Officium.:".
- Helper 7 (p2c2a3): n. 711 "V. Litt. Mag. Ord. n. XI. XII. XIII.)" (no opening parenthesis; said in the English);
  n. 713 "in cup. Process." (= cap.; checked at 400 dpi; said in the English); n. 724 quotation not closed. Normalised: n. 711
  "cst" (= est), n. 713 "nou est", n. 715b "Domiuicarum", n. 718 "dc Communi"; n. 724 read at 400 dpi under heavy ink.
- Helper 7 (p4c1a1): heading p. 391 "PAR ANNI CIRCULUM" (= per; said in the English); closing » with no opening «: nn.
  1340, 1358, 1359, 1360 (said in the English); not closed: nn. 1369, 1369b, 1370, 1370b (1370b opens with a broken mark);
  n. 1366 "quæ notantur *" (asterisk as printed); n. 1338 "Deus qui de Beatæ". Running head of p. 403 is "ART. II" (n. 1374
  is still Art. I). Normalised: n. 1345 "Versicnlus", n. 1348 " ecundum" (s not printed) and "proferat Quo" (point added),
  n. 1355 "Te Devm", n. 1367 "Nativitatis Si" (point added).
- Helper 7 (p4c1a7): running heads "ART. V." on pp. 484, 486, 488, 490, 492, 494, 496, 498, 500, 502, 504, 506 (the
  Article is printed "VI"); n. 1627 "(V. n.° 114\." (broken parenthesis); n. 1629b note (2) is about the Annunciation hymn
  (as printed); n. 1644 "II. Noct, propriæ" (comma); n. 1661 and n. 1697 quotations (see the English); n. 1683b "(V. n.°
  350,)"; n. 1670 "Die 28. Augustini" (no S.); n. 1638 not closed. Normalised: n. 1605 "S Andreæ", "Proprio.In"; n. 1607
  "B. M per"; n. 1614 "te tia", "SS.Innocentium"; n. 1638 "Lectiones} de"; n. 1639 "Mart Lectio"; n. 1647 "B M. V.",
  "SS Nominis"; n. 1647d "Præfatio :] Et"; n. 1667 "B M. V."; n. 1668 "propriæ In"; n. 1678 "Felix Missa"; n. 1693b
  "Libera me·,"; n. 1694 "S Martini".
- Helper 7 (p3c2a2): n. 1164 "cujus cappa" (= cuppa; said in the English); n. 1180 closing » with no opening «;
  n. 1192 printed "192." (key 1192); n. 1135 printed without its main clause; n. 1175 "dessiccatæ". Normalised: n. 1175
  "done cspecies", n. 1183 "1183.Si".
- Helper A (p2c1a2-a5): n. 509 closing » with no opening «; n. 506 "Pulla" (= Palla; the italic a/u, said in the English);
  n. 552b "coopertur" (= cooperitur, said in the English); n. 536 note "Fratre Sacerdotes" (= Fratres; said in the English);
  n. 539 "Dalmatica, (V. n.° 551.)"; n. 521 note 2 closing « for »; n. 547 2nd item and nn. 548, 626 quotations not closed;
  n. 560 and n. 589 closing » with no opening « (said in the English); n. 550 "Defuncti. vel"; n. 574 "BB. P. N. Dominici";
  n. 605 "cœteris"; n. 630 "dum cantatur. ℟. Libera"; n. 595 "Unde :."; the colour lists (nn. 554-561) open each item with «
  and close only here and there (kept; said once in the English of n. 554). n. 513 "Pascha,. vid."
## Uncertain readings (blurred digits; checked at 400 dpi, still not certain)
- n. 1607 "(V. n.° 194.)" (OCR 195); n. 1614 "n.° 151 B." (OCR 154; 151 at 400 dpi); n. 1363 "n.° 305" (OCR 303; 305 at 400
  dpi); n. 711 "V. Litt. Mag. Ord. n. XI. XII. XIII.)"; n. 1634d "(V. n.° 417. 419.)".
- n. 360 note: "26 Jan. 1793" (could be 1795).
- n. 370 "Feria IV. in Cœna Domini" (= V.; said in the English); n. 369 "Oratio. Festina", "Oratio. Præsta", n. 380 "Oratio. Omnipotens",
  n. 382b "Oratione. Deus omnium" (points kept); table p. 100 Fer. IV. "2. de Sancto Ord. N. 2. de B. M. V." (2. twice; "(sic)" in the English).
- n. 1582 "Sit laus": printed "S t laus" (the i did not print). n. 1595b note 1 "8. Mart. 1592" (could be 1593).
  n. 1602 note "25. Sept. 1860" (could be 23).
- n. 1403 "diebus": the b is broken and reads like "diehus"; kept as diebus.
- n. 1533b: "(V. n.° 619.)" (could be 649; 619 fits the bells article and n. 617 at n. 1440).
- n. 737 note 2: S.R.C. "12. Nov. 1831" (confirmed by the same decree printed clearly at n. 816 note, p. 232).
- n. 763 note 1: "anno Domini 1538" (could be 1338; 1538 fits Fr John of Palencia).
- n. 1329 note 1: S.R.C. "Jul. 1658" (could be 1638). n. 1331 note: "11 Martii 1836", "16 Mart. 1833".
- n. 1983b note: "25 Apr. 1781" (the 7 is broken), "4 Maii 1686" (could be 1696).
- n. 417 note: "5 Martii 1761" (could be 3), "Ita dec." (could be decr.).
- n. 438 "SS. Patroni" (a superscript after SS. is blurred); n. 452 "15. Dec. 1691" (could be 1694).
- Helper A: n. 491 note 2 "16. Jun. 1663" (could be 1603); n. 601 note "15. Sept. 1564" (so printed, as far as can be read at
  400 dpi; the S.R.C. dates from 1588, so probably 1864: said in the English); n. 512 note "22. Januar. 1701"; n. 569 "Salmant.
  1551".
## Footnote ids
- A footnote's id is its order under the paragraph (#caer-1324-n2 is the 2nd note of n. 1324, printed "(1)" on p. 385, because
  the book numbers notes per page).

## Questions for Joseph
- Q-C1 ANSWERED (Joseph 09:59: an anchor before Mass; done by helper 6, see Done). Was: (helper 5) Ash Wednesday and Candlemas: the blessing and imposition of ashes (Caer. nn. 1376-1386, pp. 404-406: the
  friars prostrate on the forms for the penitential psalms, stand facing the altar for the blessing, come up "eo ordine quo
  itur ad communionem" and kneel for the ashes) and the blessing of candles (nn. 1620-1621) come before Mass. The Mass page
  shows only their chants (part pr, drawn before any section of the Order of Mass), so a friars' line has no place before
  them without a new anchor in js/app.js. Add one (e.g. an ordo strip before part pr), or leave these on rubrics.html only?
- Q-C2 ANSWERED (Joseph 09:59: they show in 1960 too; kept). Was: (helper 5) The new Lent/Candlemas friars' lines (F52-F56) show in both calendars, as helper 4's F48-F51 do, citing only
  the 1869 Caeremoniale (M65 says nothing of them). Keep them for 1960, or 1939 only?
- Q-C4 ANSWERED (Joseph 14:12, ruling 1: draw it after the All Souls Mass; done by helper A). Was: (helper 7) All Souls: the procession with stations in the cloister and cemeteries (Caer. nn. 1689-1693, pp. 500-502)
  does not say at what hour it is made ("Hora igitur Processionis"), so it has no friars' line on the Mass page (the weekly
  procession for the dead, F62, is after Mass by n. 1999 ff.). Draw it after the All Souls Mass, or leave it on rubrics.html?
- Q-C5 (helper 7) 15 Aug. 2027 is the third Sunday: the page shows both the Assumption procession after Terce (F69, n. 1667)
  and the Blessed Sacrament procession after Mass (F58, n. 1739). The book gives no rule for their meeting; both kept.
- Q-C6 (helper A) Votive Mass "pro Fidei propagatione" (C93s): white on the Mass page; M39 p. 56 n. 4 gives violet to a list
  of votive Masses "et pro ceteris hujusmodi". Violet for it too?
- Q-C7 (helper A) The organ (Caer. n. 579) may also play at Mass on Simples and simple octave days outside Advent and Lent;
  the friars' line F73 shows only on Sundays and Doubles. Extend it (needs a "Simple" condition in js/app.js)?
- Q-C3 (helper 5) DONE: the duplicate F48 (Low Mass last Gospel) is now F57; nothing reads the id.

## Helper 2 log (3 Dec)
- Scripts: /tmp/caerw/ocrr.sh FIRST LAST (OCR+PNG, same as ocrall.sh; run under flock), /tmp/caerw/draft.py FIRST LAST
  (joins OCR pages into [n | page] drafts with {N} breaks; then proofread on /tmp/caer/pg/<pdf>.png).
- OCR done for pdf 289-292, 363-385 too.
- Batch 7 done: p3c1a4.txt (acolytes). Batch 8 done: p3c1a5.txt, p3c1a6.txt. Validated: no gaps, no dup ids.
  Chrome (headless, under lock) checked #caer-946/973/1015/1047: no console errors, no dup ids.
  Batch 9 done: p3c2a3.txt (private Mass), validated. Batch 10 (servers) done. Batch 11: Holy Week files p4c1a2, p4c1a4 (added to caer.py ORDER). OCR pdf 426-459 done.
  Next: Good Friday §§4-5 (pdf 455-459), then friars.js Holy Week lines (anchor in HW_TEXT 1939: R block
  'Hic pausatur aliquantulum, et genuflectitur.' inside each Passion fold; Good Friday Adoratio Crucis blocks). Next: p3c1a5 (subdeacon, pdf 317-328), p3c1a6 (deacon, pdf 328-340).

## Helper 3 log (3 Dec, from ~07:30)
- Found p4c1a4.txt already complete to n. 1518 (written after helper 2's last save); proofread nn. 1502-1518 on pdf 455-459: no change.
- data/friars.js FH1-FH8 (Holy Week, 1939; js/app.js friarsHw) were written by helper 2: anchors checked in node against
  HW_TEXT (each matches 1 block); English checked against nn. 790, 1417, 1420, 1423-1424, 1485-1487, 1497-1502, 1510.
- Chrome (headless, under lock, /tmp/caerw/hwtest.py): Quad6/6t/6w/6f fr=1 show 2/1/1/7 friars' lines, fr=0 none; every Caer.
  number linked (a.caer-ln); #caer-932/1195/1404/1420/1499/1502 resolve; no dup ids; no console errors.
- toc.md: Palm Sunday §III = p. 411, n. 1404 (was p. 410, n. 1399).
- Next: Maundy Thursday a.3 (nn. 1426-1478, pp. 416-432, pdf 432-448), Holy Saturday a.5 (nn. 1519-1539, pp. 443-451,
  pdf 459-467), then FH lines for those days.
- Batch 12 done: p4c1a3.txt (Maundy Thursday, 1426-1478, every line proofread on pdf 432-447); caer.py ORDER now has p4c1a3, p4c1a5.
  Rebuilt (main's shell.css / js/shell.js lines in build_rubrics.py kept: not edited). Next: Holy Saturday a.5 (pdf 459-467).
- Batch 13 done: p4c1a5.txt (Holy Saturday, 1519-1539, proofread on pdf 459-466; OCR pdf 460-467 run under lock).
  Footnote ids under a b-paragraph: #caer-1533b-n1, -n2.
- Friars (task 4): FH9-FH12 (Maundy Thursday) and FH13-FH17 (Holy Saturday) added to data/friars.js; FH1-FH17 documented in
  tools/friars/rubrics.md; node --check OK. Chrome (under lock, /tmp/caerw/hwtest2.py, hwtest3.py): all days fr=1 lines shown,
  fr=0 none, Caer. numbers linked; rubrics anchors #caer-1426/1426b/1453/1465-n1/1519/1520-n1/1533b-n2/1539 resolve; no dup
  ids; no console errors.
- ALL FOUR TASKS DONE (acolytes/subdeacon/deacon; private Mass; servers; Holy Week Palm Sunday to Holy Saturday).
  Not done (outside the brief): Passion Sunday nn. 1399-1403; Easter (a. 6, n. 1540 ff.).

## Helper 4 log (3 Dec, from ~08:00)
- Brief: Passion Sunday 1399-1403; Easter a.6 (from n. 1540) to the end of the Article; then the remaining Mass-related
  chapters in toc order.
- MISSING LEAF FOUND: pp. 460-461 are not in caer1869.pdf (p. 459 = pdf 475, p. 462 = pdf 476). Another copy of the same
  edition (Dominikańska Biblioteka Cyfrowa, https://bc.dominikanie.pl/Content/349/caeremoniale_juxta_ritum_1869_jandel.djvu,
  indirect djvu, 360 two-page spreads; djvu page 239 = pp. 452-453, page 243 = pp. 460-461) was used for those two pages:
  /tmp/caerdl (download), page crops /tmp/caer/pg/d460.png, d461.png, OCR /tmp/caer/full/d460.txt, d461.txt.
  /tmp/caerw/draft2.py FIRST LAST takes PRINTED pages (maps 460-461 to d460/d461, 464+ to pdf+14).
- Batch 14 done: nn. 1399-1403 in p4c1a2.txt (new section p4-c1-a2-s2). friars.js: F03 and F06 now have an 'if: nogp'
  variant (n. 1402: no Gloria Patri in Passiontide, so no bow); rubrics.md updated; node --check OK.
- Batch 15 done: p4c1a6.txt (Paschaltide, 1540-1604, 117 entries incl. b/c/d paragraphs and footnotes, every line proofread
  on the page images; 1595b note 2 dates checked at 400 dpi). ORDER has p4c1a6; caer.py intro now says "Holy Week and
  Paschaltide". Rebuilt; no dup ids.
- friars (batch 15): js/app.js friarsX has a new generic condition x 'key:<regex of Mass keys>' (one line). data/friars.js
  F48 (Pent0 Alleluia, n. 1584), F49 (Pent0s Alleluias, n. 1589), F50 (Pasc6s prophecies and Litany, n. 1579), F51 (Litaniis,
  the Rogation Litany, nn. 1566-1567); documented in tools/friars/rubrics.md. node --check OK (friars.js, app.js).
- Batch 16 done: p1c2a1.txt (Pars I c.2 a.1, 339-365, proofread on pdf 105-114). No friars' lines (nothing for the choir).
  Order chosen for task 3: toc order, Mass-related only (see the remaining list in "Resume here").
- Batch 17 done: p1c2a2.txt (366-386, proofread on pdf 114-122). No friars' lines. Chrome (headless, under lock, /tmp/caerw/t5.py,
  own static server 127.0.0.1:8771 because :8765 was down at one point): anchors #caer-p1-c2-a1 ... #caer-386, #caer-377b(-n5)
  resolve; toc links present; no dup ids; no console errors; Quad5 fr=0 shows no friars' lines. Earlier run t4.py: Quad5, Pent0,
  Pent0s, Pasc6s, Litaniis fr=1 show the new lines (F03/F06 nogp, F48-F51) with every Caer. number linked; Pasc2 none of them.
- NOTE: while I worked, main ran tools/push_files.sh with p4c1a6.txt and rubrics.html in its list (pid 734, 08:4x).

## Joseph answered 3 Dec 09:59 (see RULINGS.md, last section) — apply before resuming

## Note from ashes_pope (3 Dec, ~12:40)
js/app.js was written back from a stale copy around 12:30 and lost one of ashes_pope's lines (renderInto:
`if (body && window.OPNames && OPNames.gabc) body = OPNames.gabc(body);`), now restored. ashes_pope's app.js lines:
renderInto (that line), massSequence (`ash60` foot of the altar on Ash Wednesday 1960), drawOrdo (`ASHES.foot60`).
Please edit app.js in place (exact replacements), not by writing back a copy read earlier.

## Joseph answered the open questions on 3 Dec 14:12: see RULINGS.md (last section) before resuming
