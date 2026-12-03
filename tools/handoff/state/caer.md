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
- js/app.js (coordinator's request, 3 Dec): friarsLines keeps the citation apart (ln.cite); rubLine draws it with citeNodes(), each
  Caer. number linked to rubrics.html#caer-<n> (class caer-ln). node --check OK; tested Quad3w conv fr=1: 37 links, no errors.

## Resume here (helper stopped 3 Dec after batch 6)
- First: look at rubrics.html#caer-946 in Chrome (batch 6 not yet seen; text/ids validated by script: no duplicate ids, no
  numbering gaps). Then continue with Pars III c.1 a.4 (acolytes, n. 973, p. 287 = pdf 303): page PNGs and OCR for pdf 293-340
  are in /tmp/caer/pg and /tmp/caer/full (if /tmp was wiped, rerender: pdftoppm -r 300 -gray, tesseract -l lat --psm 4, one page
  at a time). New file tools/caer/text/p3c1a4.txt etc.; caer.py ORDER already lists p3c1a4..a6, p3c2a3, p3c1a2s5.
## Next (order)
1. (done) 
2. (done)
3. (done)
4. Ministers: (a.3 done) a.4 acolytes (973-1014, from p. 287 = pdf 303), a.5 subdeacon
   (1015-1049), a.6 deacon (1050-1079), pp. 277-324.
5. Private Mass: Pars III c.2 a.3 (nn. 1195-1272, pp. 348-369) and the servers of private Masses Pars III c.1 a.2 §5 (nn. 932-945).

## Printer's slips kept as printed
- n. 1281 "notatsi" (= notatis). n. 808 "apreat" (= appareat). n. 816 "Statera sacro"; n. 816 note "vel ac ipso receditur" (= ab); n. 828 note "proplitibus".
## Uncertain readings (blurred digits; checked at 400 dpi, still not certain)
- n. 737 note 2: S.R.C. "12. Nov. 1831" (confirmed by the same decree printed clearly at n. 816 note, p. 232).
- n. 763 note 1: "anno Domini 1538" (could be 1338; 1538 fits Fr John of Palencia).
- n. 1329 note 1: S.R.C. "Jul. 1658" (could be 1638). n. 1331 note: "11 Martii 1836", "16 Mart. 1833".
## Footnote ids
- A footnote's id is its order under the paragraph (#caer-1324-n2 is the 2nd note of n. 1324, printed "(1)" on p. 385, because
  the book numbers notes per page).

## Questions for Joseph
- (none yet)
