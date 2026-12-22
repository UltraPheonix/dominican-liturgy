# Second reader: Processions page, proc1 and proc2 joined in /tmp/wt-p (22-23 Dec 2026)

**proc2 (pp. 96-123): YES, may go live after the fixes. proc1 (pp. 1-5, 34-45, 73-89, All Souls): YES, may go live after the fixes. Neither before.**

## What to do, in this order
1. `fixes.json`: 31 text changes (`old` stands exactly once in the file of /tmp/wt-p) and 27 whole gabc files (`old` = "(whole file)", `new` = path in `gabc/` here).
2. `python3 tools/rites/build.py` (writes data/rites/chant.json and gabc/op13-tedeum.gabc), `node tools/proc/gen_saints.js`, `node tools/proc/gen_book1.js`, then `python3 tools/proc/build_proc.py`.

I did exactly this in a copy: the generators write the same files as those in `gabc/`, only chant.json changes in data/rites, and the page builds.

## Found
| what | where |
|---|---|
| **B sung natural where the book has B flat.** These files gave the flat only where it is printed; in the book it holds to the end of the staff (p. 329). 1930 prints the flat again in several of these places. proc2 had done it right. | proc1: Felix namque, Dum esset, Ave Maria, Virgo parens, Alma, Speciosa, Ave Regina, Ne recorderis, Libera me, O spem (T. P.). **Live now: Regina cæli**, also at the Litany of Loreto |
| **The endings of the 8 Gospels of All Souls** were not those of the book (p. 418, 6°; p. 426) | ani_ev1-8, gen_book1.js |
| Strokes left out, or of a wrong length or place | Te Deum: 3 left out, 11 wrong (also in the Te Deum of the rites). Vidi aquam, Regina cæli, Felix, Virgo parens, Recordare, Speciosa, Domine quando, Libera |
| **Two wrong notes** (CORRECTED 23 Dec: I first wrote "none"; proc3 found them, I had overlooked them) | Ave Regina cælorum, p. 88: "Ex qua" and "Super" are e-f, not d-e. Every note of proc1 and proc2 was then tested again for ink at its exact height: no other |
| English not exact, or milder | Pius 4 ("possessed"), Raymond 5 ("disaster"), Louis 5 (praise TO the citizens of heaven), Vincent 2, Christus resurgens, Ave stella, first rubric of St Dominic (the antiphon was left out), Te Deum. St Dominic's prayer stood in two versions |
| Not said on the page: what is set by rule and not printed; the notes supplied at "fecérunt" and in the Alleluia of Recordare | notes added |

## The doubtful places
- **Recordare, Alleluia (p. 87):** right. The head is missing in 1913, its stroke is there; 1930 p. 88 has the note.
- **"fecérunt" (p. 114):** right, from 1930 p. 115.
- **Sancte N., last "Et" (p. 116):** both books print it a third lower; given as at the first "Et", and the note on the page says so. Right.
- **O gloriosa Domina:** allowed, not an inference. The Antiphonarium of 1933 (pp. 8*-9*, seen) prints this hymn with these very notes. "The same metre" was no ground; the source is now named. (That book has a second tone for Saturdays and lesser days.)
- **Other strophes, Amen:** the strophes compared with the first by script; Amen agrees with p. 401.
- **"dignátus es:" (Pius, Agnes):** stays open. The rule of p. 405 does not say whether the last accent is "-ná-" or "es".

## To decide (lead or Joseph)
1. O spem miram, T. P. Alleluia: B flat after the staff of 1913 (as in the fix, with a note), or natural as in 1930?
2. Te Deum: 12 verses made exact instead of the Prayer Book English. The same English stands elsewhere on the site: change all or none (if none, take these 12 out of fixes.json).
3. quæsumus or quǽsumus: one way for the whole page?

## How it was checked
- Chant: every staff of every piece with printed notes looked at on the page of 1913, with our notes written above the note heads; notes and strokes also measured by the reader of staves, and a second search for thin strokes which that reader misses.
- Words under the notes: on the same pictures. Pages 1, 2, 5, 34, 42, 44, 45, 73, 76, 77, 80, 81, 84, 85, 96-111, 288-292, 299, 300 read as pages, and parts of 43, 75, 117-119, 123. Pp. 96-123 also by machine text against ours: nothing missing.
- After the fixes: 11 changed chants drawn in the browser, 6 of the drawings looked at. The rest of the changed files: words and notes compared with the old ones by script.

## Not checked
- pp. 293-298: the words of the stations (older text of the page) not read again; of the 8 Gospels only the endings and one drawing.
- Rubrics of pp. 3 and 4: by machine text only.
- 1930: only the places in doubt, not every page.
- The older chants of the page (Salve Regina, Purification, Ascension, Corpus Christi) may have the same two faults as Regina cæli. Salve Regina has the same signs for the strokes. Worth a job of its own.
- js/mtones.js: a Gospel whose last sentence has a semicolon may get the same wrong ending on the Mass page. Seen in the code, not counted, not changed.
- The whole page after the fixes, and phone width.

## Left over
tree/ in this folder (32 MB) is my temporary copy of the page and can go.
