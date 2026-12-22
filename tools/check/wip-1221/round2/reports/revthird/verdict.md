# Second reading of "third" (Third Order, child in the habit, Confraternities, benefits, Tertiaries), 22 Dec 2026

**May it go live after the fixes in fixes.json: YES. Without them: no.**

How to apply: copy files/, apply third.patch, then the 46 exact replacements of fixes.json (third.py 32, confrat.py 11, need.py 2, js/rites.js 1), then `python3 tools/rites/build.py`. Tried on a scratch copy of 8b9c87f2: every `old` is found exactly once, build.py passes, chant.json does not change. 12 views opened in the browser at 390 px: no error, no sideways scroll, no stray mark.

## Read on the page images, line by line
- Cæremoniale 1869 pp. 541-550 (nn. 1812-1830), whole. Formularium 1913 pp. 74-98, 100, 102-110, 131, whole. Breviary 1909 vol. 1 pp. 131, 147, 202* (what was borrowed).
- The Latin prayers, versicles, forms: no wrong word. One accent supplied without a word (Te Deum, "confitemur", p. 82).
- §§ VIII-XI and Form. pp. 74-97 and 102-110: nothing missing except what is listed next.

## What was wrong (all in fixes.json)
1. Left out: the second "Orémus" (Form. p. 78); two headings (p. 81); the sprinkling of the newly professed when some are clothed and others professed (p. 88); Jandel's footnote in Latin and "(Ord.)" (Cær. pp. 541, 550).
2. Short rubrics that said less than the full: girdle OR scapular (p. 81); the new name at a profession, 1869 (p. 543); the plenary indulgence, "(Indulgéntiam,)", "sæcularibus", "Præter Absolutiones generales" (pp. 89, 91, 92, 131).
3. Benefits (Cær. p. 548): the rule on rising ("Porro in assurgendo") stood only for people of no rank. It is for all. And the book does not say that every "Persona sublimis" is one for whom the Prior rises: now both rubrics stand there.
4. Not said plainly that words are supplied. As the page first opens, nothing showed it (only "About this text"). Now: one plain line at the top of the 1869 forms of #third, #child, #confrat; in #benefits at the place; with the rubrics in full, the supplied words stand in [ ] (one small change in js/rites.js, only for these seven rites). The maker's points 1-3 are now said on the page. "Per Christum Dóminum nostrum. Amen." after the prayer of St Dominic was given as printed on Brev. p. 147; it stands there only after a third prayer.
5. A Latin title for "other Confraternities" (1869) was made up from the book's words: the printed title now stands whole.
6. Wrong or borrowed notes: the Cæremoniale does not "send for the rest" to Jandel's Manual, it takes the rite from it; the Confiteor note quoted another page; the note on "Protege" contradicted itself; "Matris" -> "Patris" is now called our correction.
7. English: "auctoris et inventoris" = author and inventor (not founder); "ex parte mihi concessa" = part (not charge); "sub cujus pennis" = under whose wings (not her). Nothing was found milder than the Latin.
8. Who may receive into the Rosary: "a priest who has the authority from the Master General" ("delegated" is said of the one who erects it).

## For Joseph or the lead
- "vice R.mi Matris N." (1869, p. 543): "Patris" is a conjecture; "Magistri" is also possible. The page says that it is our correction.
- The 1869 forms completed from 1913: I would keep them, now that the page says so.

## Not checked
- The notes of the Veni Creator and Te Deum (taken from the clothing of novices; not read again).
- The Missal and Jandel's Manual: we do not have them. Whether "Miss. loc. pr." means "in its own place" is not certain.
- The remark that the Breviary of 1924 has the same absolution of Tertiaries: taken from what stands on the site.
- The Latin endings of names typed by the user; the real print window; an iPhone; computer width.
- The site's search, status page and What's new do not name these rites yet (the maker says so too).
