# burial2: the burial made whole and exact (22 Dec 2026)

Made from tools/rites/burial.py of origin/main (8be41cbd). `burial.py` here takes its place; it now imports `sick_psalms.py`, which is already in tools/rites.

| file | what |
|---|---|
| burial.py | the rite, 1739 lines (was about 1310); burial.json grows from about 495 to 651 KB |
| changes.tsv | every change: edition, section, place, old, new, page (made by comparing the two files, line by line) |
| js-patch.py | js/rites.js: "a lay person" becomes "one from outside" in the settings, the title and the first page (4 places) |
| ties.tsv | the 183 chant ties of chantbur with the new line numbers (the old number in the last column); the text of every line is the same |
| work/ | the scripts that made it |

## Done
1. **Headings.** Where the book has a heading, it stands in Latin with its own English: del, rec, abs, exa, par, suf, exs (whole: 1913 p. 302, 1930 p. 300). No heading in the book: the watch, the Mass and Office, to the grave, at the grave, the last antiphon, the return; these keep a plain English title. The small headings Oratio, Responsorium, Oratio prima are in too (shown with the full rubrics).
2. **Psalms.** The fifteen Gradual Psalms whole, in a fold, each ended with Réquiem, words from sick_psalms.py. The Psalter: a plain line says that the 150 psalms stand in the Office.
3. **The chapter "Ad Processionem post Missam pro defunctis" whole** (1913 pp. 285-292, 1930 pp. 283-290), a new last section, folded: with the verses and prayers for All Souls' Day, the weekly procession and the Anniversaries of the Order, which the burial had passed over. Written from the page images of both editions.
4. **Short rubrics:** all of them written anew, each against its full Latin; read through again for a sister, a man from outside (three ways of reception), one buried as the friars are, a child.
5. **Words:** church of the laity (the nave), venerable procession, nobles, the friars (the sisters, when a sister is chosen), one from outside. "Sings" only where the book has cantare; "says in a raised voice" elsewhere, with "on the notes that the book gives" where it prints notes.
6. **English:** prisons of hell; ministers of hell; wanton rashness; thy dead servant; whatever sin he hath committed; the horrible vision; "It is indeed rashness"; guilt that deserveth torments; "though now it rot"; the sins that I have committed. In the new section: "do not damn the redeemed".
7. **Notes:** judgments out. The note on Psalm 148 or 150 now only says what is printed where. The two headings that name the sister are named.
8. **One shortened rubric found:** Clementíssime for one from outside had lost its second half (all kneel, all rise; 1913 p. 207, 1930 p. 205). In now, and the prayer after it is written out there.

## To decide or to know
- **Who carries a sister:** where the book says "four friars" in albs, the short rubric says only "the four", so as not to put sisters into albs. "Conversi" becomes "the lay sisters" for a sister. Both are ours; the full rubric keeps the book's words.
- **Exequies:** the page shows the prayers without "anniversárium" for the 7th and 30th day, and those with it for the anniversary. The book has them all under one heading (1913 p. 290, 1930 p. 288). The note says so, and all stand in the last section.
- **Gradual Psalms:** the Processional says each psalm is ended with Réquiem; the Cæremoniale (n. 335) speaks of Glória Patri in the sentence on the Viaticum and adds "likewise" for the burial. The note gives both.
- **Psalm 148 or 150** in 1930 (p. 222): still both, still open for Joseph.
- 1913 p. 290: a blot before "Dómine" in "Deus indulgentiárum"; a comma there cannot be read (note).
- Taken out of the notes, because they were ours: that the book does not say when the body of one from outside, or of a child, is laid in the grave; that it does not go into the maniple of the subdeacon.
- js: headings (H2) inside a fold stand at the very edge of the box; this was so before, but the new folds show it more.

## MISSING: the next piece of work
Chapters of their own, not on this page:
| Chapter | 1913 | 1930 |
|---|---|---|
| In Commemoratione Omnium Fidelium Defunctorum, Ad Processionem: rubrics, nine stations with responsories, Gospels, versicles and prayers | 292-300 | 290-298 |
| De Processione post Missam solemnem pro defunctis singulis septimanis facienda | 300-302 | 298-300 |
| The responsories they send to, with their notes | 245-262 | about 245-261 (not looked up) |
| Officium Defunctorum and the Mass for the dead | 228 ff., 273-285 | 227 ff., 270-283 |

The procession of All Souls from 1913 stands on processions.html (words only).
Not repeated here: the seven Penitential Psalms are printed without the Réquiem after each (the page takes them from psalms.json); the rubric says it.
The two verses Quid ego and Nunc Christe have notes in the books; no gabc has been made of them.

## Checked
- build.py check() and the whole build pass. No Latin of the old file changed, but for the rubric in point 8.
- In the browser, phone width: 12 settings, both editions, all folds opened: no script error, no empty line, nothing wider than the screen.
- Not checked: the other settings in the browser; print; the English by anyone but me.
