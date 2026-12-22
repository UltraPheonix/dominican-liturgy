# viat: Viaticum and the Commendation of the soul. Report, 22 Dec 2026

## Ready
- `viaticum.py` (RITE id viaticum): 1913 pp. 162-166, 1930 pp. 158-161, whole. 474 lines, check() passes.
- `commendation.py` (RITE id commendation): 1913 pp. 174-188, 1930 pp. 170-186, from the signal to "Et hic Commendationis finitur Officium"; the Protestations, the prayers in agony and to our Lady (1913 pp. 214-221, 1930 pp. 213-219) as a setting, because the rubric of the friars' own rite allows them (1913 p. 178, 1930 p. 174). 1642 lines, check() passes.
- They need two files beside them in tools/rites: `sick_psalms.py` and `psalms_sick.txt` (15 Gradual Psalms, Ps. 113, Ps. 114-118; 1913 from the Breviary of 1909, 1930 from that of 1924, Ps. 113 from the Processionals).
- `rites_js.patch`: the lines js/rites.js needs (tabs, settings, title, names), made against the file of 12:50. My suggestion, not applied anywhere. It works in test/site.
- `chants.md`, `questions.md`.

## What the page needs (all in rites_js.patch)
- settings: via (1930 only: viat | ord), prot (no | yes). SHORT: names of the new sections; "commendation-pro" because "pro" is taken.
- names: {N} accusative, NEW {Ng} genitive and {Nn} nominative of the same person. Without the patch js/rites.js stops with an error at {Ng}.
- the Commendation is for one person: friar or sister only.
- Not in the patch: "Before you begin" (need.py). From the rubrics: viaticum: camisia, surplice and stole; pyx or chalice with paten, clean cloth, long veil, canopy, candles, lantern and small bell, holy water, cruets of wine and water, table with corporal, two candles and crucifix, vessel and purificator. commendation: stole (1930: violet; black after death), Collectarium, cross, holy water; thurible and candles afterwards.
- The cards on the first page, and the print of "all the rites", do not have the two rites yet.
- commendation.json is 525 KB (Ps. 117 and 118 stand twice in each edition): better read only when it is opened, like blessings.json.

## Where they meet the Anointing
- anointing.py, section obit, says "The Commendation of the soul (p. 182 / 180) is not on this site yet": to be changed to a link to #commendation-sub when this goes live.
- anointing.py, section com, sends to the rite of Communion: the same words stand in both; viaticum.py takes the shared English and the Confiteor and Misereatur from anointing.py.

## How it was checked
1. The Latin was typed from the page images into raw13a/raw30a (Viaticum), raw13/raw30 (Commendation), raw13p/raw30p (Protestations).
2. `ocr.py`, `punct.py`: these compared with the machine text word by word, with accents and punctuation (the litany pages: words only, without their order); what differed and was not plainly the machine's slip was looked at again on the image. No word of mine was wrong.
3. `proof.py`: the finished rites compared with the raw readings: order, words, punctuation, and the page of every line. What is left is only what is completed ("etc.", "...") and the misprints set right, each with a note.
4. 1930 pp. 182-186 read a second time in full on the image; the doubtful places of the other pages enlarged. The other pages were NOT read a second time in full by eye: there the second reading is the comparison with the machine text.
5. The psalms from the Breviaries: every verse compared with the image, slips noted at the head of each psalm.
6. In the browser (test/page.py, both editions, friar and sister, one and several, all settings, short and full rubrics, 40 cases): no stray mark, no script error, no sideways scroll at 390 px in the views photographed. Print, dark mode, the English-only and side-by-side views were not tried.

## Not checked, open
- The English is mine (AI); no second reader. Psalms are Douay-Rheims as in the Office.
- The feminine forms where the book prints only the masculine (questions.md 13), and the plural of the Viaticum.
- See questions.md, above all 1 (two prayers with harsh words about the Jews: Joseph decides) and 7 ("dona ei").

Work files, not for the site: *.txt raw readings, img/, gen_la.py, comm_*.py, la_block.py, mkps.py, cut_ps113.py, findps.py, psdiff.py, test/.
