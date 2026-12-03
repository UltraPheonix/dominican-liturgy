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
- js/app.js (coordinator's request, 3 Dec): friarsLines keeps the citation apart (ln.cite); rubLine draws it with citeNodes(), each
  Caer. number linked to rubrics.html#caer-<n> (class caer-ln). node --check OK; tested Quad3w conv fr=1: 37 links, no errors.

## Resume here (updated by helper 3, 3 Dec)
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
## Uncertain readings (blurred digits; checked at 400 dpi, still not certain)
- n. 1403 "diebus": the b is broken and reads like "diehus"; kept as diebus.
- n. 1533b: "(V. n.° 619.)" (could be 649; 619 fits the bells article and n. 617 at n. 1440).
- n. 737 note 2: S.R.C. "12. Nov. 1831" (confirmed by the same decree printed clearly at n. 816 note, p. 232).
- n. 763 note 1: "anno Domini 1538" (could be 1338; 1538 fits Fr John of Palencia).
- n. 1329 note 1: S.R.C. "Jul. 1658" (could be 1638). n. 1331 note: "11 Martii 1836", "16 Mart. 1833".
## Footnote ids
- A footnote's id is its order under the paragraph (#caer-1324-n2 is the 2nd note of n. 1324, printed "(1)" on p. 385, because
  the book numbers notes per page).

## Questions for Joseph
- (none yet)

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
