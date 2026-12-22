# chant33: chants of the two Offices from the Antiphonarium O.P. 1933 (22 Dec 2026)

**State, 22 Dec, evening: ready for the second reader. Nothing is on the site yet; nothing outside this folder was changed.**
All 89 drawings were compared with the page by eye, sheet by sheet: no wrong note, bar, flat or clef found.
(For 17 of the 89 (the Marian feasts with another first word) the drawing was read against its model, whose sheet had been compared with the page.)

## For the second reader
1. Open `sheets/<name>.png`: page on the left, our drawing on the right. Read the page first, then the drawing. The page and pdf page stand on top.
2. Begin with the 25 files `A33-...`: these rest on this work alone. The other 53 have GregoBase as a further witness.
3. Look hard at: A33-5ss (the third "allelúia"), the bar strokes (3 or 4 spaces, and at what height), and the words of the T. P. endings. On the sheet of 6639 the words of the page are cut off: read them on pdf 925-926.
4. When it passes: copy gabc/*.gabc to data/chant/op/ and add ties_ready.json to data/chant/office.json. No key of it stood in office.json at 17:35.
   20 of the 78 files stand on the site already with the same notes; only 5232 changes there ("núpi-tas" becomes "núpti-as"). So 58 files are new.
   7 files (5232, 5513, 5945, 6275, 6512, 6639, 7002) are not in ties_ready.json: they belong to classes B and C of tie_only.tsv (a word differs, or the site's text must be mended first).
5. Do not put adapted/ in without a decision; held.tsv stays out.

## First, the cause
**The tie tool has been stopping with an error.** `python3 tools/chant/match_offices.py` ends in `IndexError: list index out of range` (`b[4]`), because some entries of
office.json have only three fields (e.g. `["J1-714-2","4",0]`). Nothing has been tied since. Mended, the tool ties 56 of the missing texts by itself
(4 of them wrongly): their scores are on the site or in tools/gregobase/gb_op.json (GregoBase, mostly from this same book). `match_offices.patch` mends it (one line).
**Caution:** a run with `--write` also takes about 40 ties of Matins responsories away (it prints "not a responsory, untied: ..."), and makes 4 wrong ties
(class D of tie_only.tsv). Safer: put in `ties_ready.json` (key -> entry of office.json) and the files of `gabc/` (to data/chant/op/).

## What is here
| file | what |
|---|---|
| gabc/ (78) | 25 new files `A33-<page>-...`: 23 read from the page, 1 cut from GregoBase 5677 (A33-993), 1 from 5839 with the sign of the verse put in (A33-137s); 53 files named by their GregoBase number, compared with the page and mended where needed |
| ties_ready.json | 77 missing texts with their entry, ready for office.json (27 to the new files, 50 exact ties) |
| list.tsv | the 27 texts that get a new file: file, page, pdf page, mode, differences of wording |
| tie_only.tsv | A: 50 exact; B: 4 with a word that differs (for variants.json, with the note); C: 4 exact after a slip of the site's text is mended; D: 4 wrong ties to avoid; E: 17 from other books, not compared |
| held.tsv | 30 texts: near this book but not in it as the Office has them; 11 of them have a proposal in adapted/ |
| adapted/ (11) | Visitátio, Præsentátio, Desponsátio where the page has the notes for "(Solémnitas)" only. NOT PRINTED with these names: needs a decision |
| not_in_book.tsv | the other 319 texts: not in this book |
| sheets/ | page (left) and the site's drawing (right), for the reviewer |
| match_offices.patch | the one line for the tool |

455 different texts are missing (missing.json has 596 rows without the Matins responsories; most stand twice, 1954 and 1909). By far the most are Matins antiphons,
invitatories, Matins hymns and the feasts of 1909 that the later books dropped: this book of the day Hours does not have them.

## How it was read and checked
1. Place: the machine text of all 1,290 pages (overnight/wip/am33_vision.tgz) searched for every missing text, and the indexes (pdf 1254-1284) besides; then the page image.
2. First reading by eye from the page image, staff by staff, at the full resolution of the scan (about 45 chants).
3. Second reading by a reader of the staves written for this (it measures each note head and each bar stroke against the four lines): it knows nothing of the first. Each difference was looked at again, enlarged four times.
4. Third witness: where GregoBase has the piece from this book, the notes were compared one by one: 58 pieces.
   My first readings had 4 bar strokes wrong (none of the notes); GregoBase has these faults, mended in the files:
   6364 "In Cruce" g-f-e for g-f-d; 6468 the Amen e-f for d-e; 5806 a bar stroke; 5681 "Virginis" without accent; 7000 "Prománus" for "Promámus"; 5232 "núpi-tas" for "núpti-as".
   Also 6378 (not on the site): "tibi símilis" k-j for j-i.
5. Every chant drawn with js/chant.js and set beside the page (sheets/), and all 89 compared by eye.

## Doubtful, plainly
- A33-5ss-alleluia-haurietis, third "allelúia" (p. 5**): on -lú- the last sign is a note with two strokes and a small hook, without a second head; written `h>` (as this book's plica elsewhere). It could be a worn `hg~`.
- A33-107s-pia-mater is the tone "In Festis II classis". For other ranks the page (107*) orders the tones of the hymn of one Martyr (pp. 46*-49*): the site has one entry for each text only.
- Hujus obténtu, Quæ vox, Olívæ binæ are strophes of hymns on the site, cut out with "!k" (as 5042!k.0.100 already is). The cut and the notes were compared with the staff reader and by eye (pdf 1153, 1124-1125, 847): they agree.
- 1909, 6 and 24 April ff.: the endings "T. P." are kept as the page has them; js/chant.js leaves them out outside Paschaltide.

## Errors of the site's TEXT found on the way (each seen on the page image unless said; 1 and 4-8 looked up again at 17:35 at commit d8be0e71: words still in the data)
1. **1909, 14 and 21 March 2027, Matins:** the antiphon shown is "Magíster dicit., pag. 15.", a page reference. The text is on p. 15 of vol. 1 (pdf 101): "Magíster dicit: Tempus meum prope est: apud te fácio Pascha cum discípulis meis" (cum discípulis meis: from the machine text; the rest seen on the image).
2. **1909, 19 April 2027, I Vespers (St Agnes):** "... ad núptias Agni: accúmbit"; in Paschaltide vol. 1 (pdf 1178) has "Agni, allelúia : accúmbit ... suo, allelúia".
3. **1954, 3 May 2027, Lauds and Prime:** "Vita fuit, allelúia, allelúia"; the Breviary of 1924 p. 1260 has one allelúia.
4. 1909, 4 Feb. 2027, Lauds and Sext: "óperam dabit" for "dabat" (vol. 1 p. 613); Matins: "in córporo suo" for "córpore" (pdf 695).
5. 1909, 26 Feb. 2027, Matins: "induménttum" for "induméntum" (pdf 713); "considísti saccum" for "conscidísti" (pdf 718).
6. 1909, 23 May 2027, None: "cæli firmát sunt" for "firmáti" (vol. 2 pdf 252: the i is lost at the end of the line).
7. 1909, 2 Oct. 2027, Vespers: "virginitáti sancta" for "virginitátis sancta" (vol. 2 pdf 909).
8. 1909, 7 Nov. 2027, Lauds: "Dómimine": a misprint of the book itself (vol. 2 pdf 447, "Dómi-mine"); to be corrected with a note.

## Not done
- The great part of the missing chants needs other books (Matutinum 1936, Antiphonarium 1862, the Offices of 1909): class E of tie_only.tsv names what lies ready.
- No psalm endings (Euouae) were written, only named in the headers of the new files.
- 13 old files `OP33-*` in data/chant/op are not used by anything; those with clef c3 are written two steps too high (seen on "In loco páscuæ", pdf 228): they should not be tied as they are.
