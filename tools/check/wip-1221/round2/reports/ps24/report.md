# ps24: the Psalter of the 1954 Office against the page of the Breviarium S.O.P. 1924 (22 Dec 2026)

## Result
- 293 psalm texts (3,435 verses) are used by the 1954 Office from the 1924 Psalter. All 293 were read by eye against the page image, line by line.
- `fixes.tsv`: 17 places where the site differs from the page. `misprints.tsv`: 26 places where the book itself seems wrong or worn, each with a proposal; none is decided here.
- `coverage.tsv`: every text, page, days of use, read or not.
- Also read: Ps. 94 (six printings), Te Deum, Athanasian Creed, Gloria Patri (p. 4). One error in them: Te Deum "Et laudamus" for "Et laudámus" (339 days).
- Nothing on the site was changed.

## The errors that matter most
1. Te Deum, "laudámus" (339 days).
2. Ps. 62 at Sunday Lauds, p. 11 (190 days): the flex after "inaquósa" stands as a star, and the star after "tibi" is missing, so the verse is divided in the wrong place. "exultatiónis" is printed there without s.
3. Five flexes missing: Ps. 45:9, 71:4, 106:2, 17:9, 91:10 (p. 190). In Ps. 150:5 (p. 188) a star stands in place of the flex, so the verse has two stars.
4. Canticle of Habacuc (5 days): "jurauénta" for "juraménta", "colum" for "collum".
Page numbers: pdf = page + 76 up to pdf 88 (pdf 89-90 are second scans of pp. 13 and 12), then page + 78.

## How it was checked
1. Each printed line was cut from the scan and set above the site's own words for that line; every line was read (page images, not machine text). Batches b000-b007 (Compline, the little Hours, Sunday Lauds, Vespers and Matins, and the beginning of Monday Matins) were read twice; the rest once.
2. To measure the reading, 282 false signs were planted unseen in the sheets: 268 were noticed (95%). Of the 14 missed, seven were a comma or stop left out or changed, four an accent, three a letter.
3. Because of those misses, programs then compared (a) every flex and star on the image, by shape, with the site: this found no flex beyond those the eye had found; (b) every punctuation mark and added accent with the second machine reading: 191 differences, seen on the image, no new error; (c) every verse with the same verse elsewhere in the 1924 Psalter: 147 differences, seen on the image, none wrong on the site; (d) every word form with the 1909 and older psalters.
4. Beginning and end of every part, with its heading and what follows it, were on the sheets: no part begins or ends in the wrong place.
5. English: number and order of verses agree in all 293; none is empty. The psalms were compared by program with the Douay verse of the same number and the 257 weakest matches looked at; the canticles likewise, those of Tobias and Anna by eye. No verse stands beside another verse's English.

## Doubtful
- Ps. 3:6: page 5 prints "exurréxi", the site "exsurréxi" (as the feasts print it, by machine reading). It is in fixes.tsv because the page is the rule.
- Ps. 1:6: what the site took for a comma after "impiórum" is a blot below the line.
- Ps. 2:10 "erudímini." and 24:1 "Deus meus." are commas that have lost their tail, or stops; the site prints stops, as they look.
- Three corrections already on the site are not in the project's list of noted misprints: Ps. 92:5 Dómine, Dan. 3:59 cæli, Ps. 102:17 Misericórdia; also Ps. 94 at Septuagesima, Dómino.
- Ps. 9: the first and fourth parts are headed only "Psalmus 9" on the site; on the page the numerals are worn away (pp. 6, 8).

## Psalms printed again in the feasts
The site uses the text of the Psalter there too. By machine reading only, the feasts and the Office of the Dead (pdf 332-2187) mostly leave out the commas around a vocative and write "exsultáte", "hereditátem", "exsultábunt" (Ps. 2:11, 2:8, 50:10). Seen on the image: two misprints of the book, "gloriámini omnes recte corde" (Ps. 31, pdf 2063) and "Fiat misericórdia tua Dómini" (Ps. 32, pdf 1815); the site has neither. The other feast pages were not read by eye.

## Not checked
- The old text of six past days (8, 10, 22, 27, 28 Nov, 16 Dec 2026): 174 texts, not read.
- The psalms in the feasts (above). Ps. 94 of Septuagesima and Passion Sunday: the pictures cut off the last letters of the lines.
- Ps. 88 whole on 31 Oct 2027: found by program to be the same words as the three parts in the Psalter, which were read.
- With 95% seen in one reading, a lost comma or accent in the parts read only once may still remain, although the programs went over the same ground.

## Files
`findings.tsv` (raw list), `reading.tsv` and `recall.tsv` (what was noted per batch, and the planted signs), `feasts.json`, `parallel.json`, `tool/` (scripts; `tool/deliver.py` makes the three lists).
