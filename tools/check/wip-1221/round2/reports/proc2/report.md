# proc2: Processions page, Processionarium 1913 pp. 96-123 (22 Dec 2026)

**State: all of pp. 96-123 stands on the page, with chant, whole Latin and whole English. Ready for the second reader. Nothing pushed.**

Four new sections (ids): `sanctorum-ordinis` (pp. 96-110, 14 Saints of the Order), `sanctorum` (pp. 111-118, Apostles, one Martyr, several Martyrs, Confessor, Virgin, Widow), `belli` (pp. 118-119), `tedeum` (pp. 119-123). 62 chant files.

## Files
- New: `tools/proc/proc_saints.py` (all text), `tools/proc/gen_saints.js` (all chant), `tools/proc/gabc/sa_*` and `tone_sa_*` (62).
- Changed: `tools/proc/build_proc.py` (import of the new sections; a new line in a text = a new strophe; an id on a heading; a small list of links to the Saints) and the built `processions.html`: see `proc2.patch`.
- To join with proc1 / proc3: keep all the imports in `build_proc.py`, sort by first page, build again. Do NOT merge `processions.html` by hand.
- **For all who build this page:** the live `processions.html` had things put into it by hand which a new build throws away: the chant player (`play.css`, `js/play.js`). My `build_proc.py` now writes them. The build also brings the flats of *O lumen* that were corrected in its gabc file (c23cada0) but never reached the page.
- After the merge run `tools/search/build_search.py` (the new sections are not in the search yet) and put the new chants in the Library (not done here).

## How the chant was read
- Read by me from the page of 1913, staff by staff, enlarged, with the letter of each line beside it; every stroke measured by the machine reader; then a second time from the edition of 1930 (pp. 112-120, enlarged). The hymns: 1913 enlarged, 1930 at reading size only.
- Compared note for note (by a script) with the files of the site: hymns 4696, 5373, 5824, 6387, 5548, 5310, 5968, 5363, 6531, 5168, 6587, 4943, 6678, 6018; the rest 6716, 6750, 5106, 4941, 6297, 5590, 6075, 7239, 6544, 6853, and 18467 (GregoBase). **All the same notes**, but the strokes of the page are others, so each piece has its own file here.
- **Not the same as the site's file:** 5106 (Gloriosus) has one note too few at "N."; Nc155c (Fallax gratia) lacks four notes in "laudabitur"; J2-255-2 (Congregati sunt, 1862) differs at "illos", "Domine", "alius", "cognoscant". The page of 1913 is followed; 1930 agrees with it.
- Te Deum: the notes of `td13` in tools/rites/chant.py (read there from three books) used as they are; not read again by me.
- Versicles and prayers have no notes in the book: set to its own tones (Regulae Cantus pp. 395-396, 407-408), as on the rest of the page.

## Decided from the book, please look
1. **"Et" after the verse of Sancte N. (p. 116)**: both editions print it a third too low. Given as at the first "Et", with a note on the page.
2. **"fecérunt" (p. 114)**: the last note of the group is missing in the print of 1913; given from 1930 (and 1933).
3. **Flats**: the book says a flat holds to the end of the staff (p. 329). Our lines end elsewhere, so a flat stands in every syllable it governs (as was done for O lumen), and a natural where the next staff of the book has no flat.
4. **"Ista est Virgo, pag. 156"** is really on p. 160. The rubric stays as printed, the antiphon is given whole, with a note.
5. Hymn strophes 2 and following have no notes in the book: set to the notes of the first. Where a verse has a syllable too many, two vowels are sung as one (‿); the Office files of the site do it otherwise.
6. St Catherine de' Ricci: neither edition prints Amen; none given.
7. Written out from other pages of the same book: "Ut digni etc.", "Per Christum...", "Qui tecum vivit.", "Qui vivis. etc."; the English follows.

## 1930 beside 1913 (noted on the page)
Same rubrics, words and notes. Differences: Gaude Mater is called tone VIII (1913: VII); versicles of Peter, Pius, Antoninus, Catherine of Siena with allelúia; "digno cedro" for "digna cedro" (Raymond); "sátius" for "sánctius" (Catherine); Te Deum with a shorter title and rubric, without "in victoria contra inimicos Fidei"; Ista est Virgo printed in place. Not noted on the page: accents and commas; "cæléstis" for "cœléstis" (Rose); "tormentórum" without the small tail; one ℟. for ℣. (Peter), a misprint.

## English
Hymns, responsories, antiphons and Te Deum: the English of the site for the same Latin, corrected in a few places (Thomas strophe 3, Hyacinth strophe 4, "Eructávit" after the Douay, Te Deum 22 joined). Rubrics and the 15 prayers: my own, literal (the site's published prayers say "You"). No person has checked it.

## Not done, not sure
- Pius and Agnes, "dignátus es:": where the voice falls before a one-syllable word is not clear from the rule (p. 405).
- The stations send to *Virgo parens* (p. 83) and *O spem miram* (p. 74): those are proc1's pages; a link can be set when its headings have ids.
- The strokes of the Te Deum were not measured again.
- Hymns of 1930 not compared enlarged.

## Browser
Width 390, 1000 and 1300: all 62 chants drawn, none wider than the page, no sideways scroll, no errors. The responsories, Beati eritis, some hymns, tones and the start of the Te Deum looked at as drawn; the other chants only counted. The page now has over 130 chants; they are drawn as they come into view, as before.
