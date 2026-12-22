# revrites: second reading of the Viaticum, the Commendation, the Burial (22 Dec 2026)

## 1. Viaticum: READY TO GO LIVE (with my file viaticum.py, not the draft)
File: `viaticum.py` (414 lines, check() passes). Changes: `changes.tsv`. "Before you begin": `need_proposal.py`.

**Read:** every Latin line, both editions, word by word on the page images: 1913 pp. 162-166, 1930 pp. 158-161. No wrong word, accent, stop or mark found. Every rubric of these pages is there, once, above its words.
**One real error, corrected:** the fifteen Gradual Psalms on the way stood as the Breviary has them for its Saturday use (five under one Réquiem, with prayers for the dead). The Order's own Cæremoniale, n. 335 (p. 86, seen on the page), orders otherwise for the carrying of the Viaticum: each psalm with Glória Patri, no versicles, no prayers; and the same psalms again if the Sacrament is carried back. So done, with the rubric and a note.
**Psalms:** the right fifteen (119-133). Compared by script, accents and stops included, with the independent machine text of the two Breviaries: they agree; the few places that differed were looked at on the page (all the machine's slips).
**English:** read against the Latin; nothing wrong. **The four forms** (friar, sister, several): right grammar, with a note where the book has only the friar.
**Open (does not stop it):** the Communion that is not Viaticum (1930 p. 161) is three lines in the book; what it leaves unsaid is told in a note. The book speaks only of friars ("Prælatus", "Fratres"); who does what among sisters is not said.

## 2. Commendation: READY TO GO LIVE (with my file commendation.py), one decision for Joseph first
File: `commendation.py` (1644 lines, check() passes); it still needs `sick_psalms.py` and `psalms_sick.txt` (unchanged, copies here).

**Read:** every Latin line on the page images, both editions: 1913 pp. 174-188 and 214-221, 1930 pp. 170-186 and 213-219; order of the rubrics ticked page by page. No wrong word in the Latin of either Processional. One rubric had been left out, "Mox autem, ut Infirmus obierit ..." (1913 p. 221, 1930 p. 219); it is in now. (My first note here said that nothing was left out. That was wrong: I found it later.) Otherwise every rubric is there and in its place. All changes are in `changes.tsv`.
**"Réquiem ætérnam" (your doubt 5): it is "eis", not "ei"**, at the end of Ps. 113 and after Ps. 118. Evidence: both books print the end of a psalm whole at the burial of ONE friar, with "eis" (1913 p. 199, 1930 p. 197; again, shortened to "dona eis...", 1913 pp. 201, 203, 205; 1930 pp. 199, 201, 203; all seen); the Breviaries order for this very psalm "terminando ipsum per ℣. Réquiem ætérnam" (1909 p. 245*, 1924 p. 212*), which is the ℣. for the end of all the psalms (1909 p. 175*, 1924 p. 147*: "eis"). In the ℟. Subveníte and in the versicle the books print "ei", and so it stands.
**The washing and clothing of the body** stands here, where the books have it (1913 pp. 185-186, 1930 p. 183), between the antiphon Suscípiat and the prayer Omnípotens. I have taken it out of the burial.
**Psalms:** 113 read on the page in both editions; 114-118 compared with the independent machine text of the Breviaries, accents and stops: they agree.
**Feminine:** the books' own forms where they print them (1930 nearly everywhere); elsewhere right grammar.
**For Joseph:** the third and fourth prayer to our Lady speak of the Jews in harsh words ("pérfidi Judǽi", "a Judǽis crudelíssimis"; 1913 p. 219, 1930 pp. 217-218). They are exactly the book's, optional, and hidden until "Protestations and prayers" is chosen. If he has not answered, leave those two out and say so on the page; the rest can go live.
**Open:** the books give the same Commendation for a LAY person too, with questions before it (1913 pp. 212-214, 1930 pp. 210-213). A priest at a deathbed will most often need that. It is not on the site; the page speaks only of a friar or a sister.

## 3. Burial: READY TO GO LIVE (with my file burial.py); two questions for Joseph, both on the 1930 edition, both told in notes on the page
File: `burial.py` (1308 lines, check() passes). `burial-js-patch.py`: see "To put them in".

**Read:** every Latin line on the page images, both editions: 1913 pp. 188-211, 221-228, 230, 232-233, 264-265, 269-271, 285-292, 302-303; 1930 pp. 186-209, 219-227, 230-232, 263-264, 268, 283-290, 300-302; Ps. 148 of 1930 in the Breviary of 1924, p. 13. No wrong word in the Latin. The English of the psalms compared by script with the site's Douay-Rheims: all the same.
**One real error, corrected:** at the carrying of a friar to the church, ℟. Líbera me had two verses. The Breviary of 1909 (pp. 247*-248*, seen) prints them for this very procession: Dies illa, Tremens, **Creátor**, and the responsory again. Done for 1913. For 1930 the text stays (the Breviary of 1924 does not have this procession), with a note.
**The washing of the body** is out; it stands once, in the Commendation. A note at the carrying of the body says so.
**Dropped accents** of the 1930 print are set right with notes, as in the other rites.

**Psalm 148 or 150 (your doubt 5).** What is printed:
| Page | Words |
|---|---|
| 1930 p. 222, a lay person | "Et Cantor Psalm. 148. Laudáte Dóminum de cælis, etc., ut in Laudibus Defunct." |
| 1930 p. 226, a child | "Ps. 148. Laudáte Dóminum in Sanctis ejus, terminando per Réquiem, ut infra, in Laudibus Officii Defunctorum" (number of 148, words of 150) |
| 1930 p. 268, Lauds of the Dead | Ant. Omnis spíritus, Ps. 150 only |
| Breviary 1924 p. 163*, Lauds of the Dead | Ps. 150 only, the same antiphon |
| 1913 p. 224, a lay person, and p. 227, a child | both "148. Laudáte Dóminum de cælis" |
| 1913 pp. 269-271; Breviary 1909 pp. 190*-191* | Pss. 148, 149, 150 under that antiphon, one Réquiem |

So 1930 changed the Lauds, corrected the rubric for the child by half, and left the one for lay people as it was in 1913. Everything but the page itself points to Ps. 150: the reference, the antiphon (its last verse), the twin rubric. That is a conclusion, not something the book says. I left Ps. 148 open with Ps. 150 folded below it, and put the evidence in the note. **Joseph decides which stands first.**

**Open**
- 1930, carrying of a friar: whether ℣. Creátor is sung too. Joseph.
- The makers' other doubts (questions.md A 1-4, 6-10) are rightly told in notes; the books are silent there and I found nothing more.
- A lay person: the books do not say when the body is laid in the grave.

## To put them in
- `js-patch.py` of the burial stops with an error after `rites_js.patch` of viat: both change the same line of js/rites.js. `burial-js-patch.py` here is the same script made to run after it (tried on js/rites.js as it stood at 13:20).
- anointing.py, section obit, still says that the Commendation "is not on this site yet".

## In the browser
My three files with both patches, 30 pages at phone width (sister only; both editions, short and full rubrics, every kind of burial): no script error, no empty line, nothing wider than the screen, no mark left over. (`page.txt` calls 12 burial pages BAD: that is only the sign ** for the second repeat of the Líbera me, which is meant.)

## Not checked
- The other settings in the browser (friar, priest, bishop, prayers b and c, anniversaries).
- The makers' `rites_js.patch` as code; print, dark mode, English-only view; the chant tables (chants.md).
