# proc3: receptions, elections, weekly and monthly processions

## What stands
**rites.html, six new rites** (new group "Receptions and elections"), files tools/rites/receptions.py, elections.py, chant_rec.py/.txt/.json:
- Reception of a Convent (1913 pp. 135-137, 1930 pp. 138-141); of a Legate or Prelate (138-140; 141-143); of a secular prince (141-143; 144-146), with a setting for lord, King, Emperor, Queen, Empress. Both editions.
- Election of the Master (143-145; 146-148), of a Provincial or Conventual Prior (145-146; 148-149). Both editions.
- Reception of a Prelate after the Roman rite, with the visitation of a parish and its cemetery (only 1930, pp. 459-462).
- Every rubric short and in full, Latin and English; every text the book only names is written out, with its page. Rubrics that the Cæremoniale of 1869 adds are marked with its number.
- Rows "Wear / Have ready / Who may give it" in need.py.

**processions.html, eight new sections** (tools/proc/proc_monthly.py, 47 own gabc files mo_*, ap_*): the weekly procession for the dead (300-302), Rosary (304-305), Holy Name with all its hymns in both melodies (305-320), Blessed Sacrament with Benediction (320-322), altar of the Rosary (323), altar of St Dominic (323-324), Canticle of the Passion (324-327), the Appendix of 1930 (453-459).
- Text of 1913. Where 1930 rules otherwise (weekly procession, Benediction, its footnote on how to bless, exposition not after Mass) its words follow, marked. The same for the Cæremoniale of 1869 (nn. 1731-1753, 1764-1765, 1901, 2001-2003).

## What the Appendix of 1930 holds (pp. 453-462)
Adoro te; Ave verum; Tantum ergo ("Cantus Romanus"); Adoremus in æternum; Cor Jesu; Parce Domine; Salve Regina (simple chant); the antiphon of St Dominic and St Francis after the midday meal; the reception of a Prelate and his visitation.

## Chant
- Read from the pages: Benedic, Cives, Tua est (both books), Ecce Sacerdos, Salve and Ave Regina, O lumen, Qui Lazarum (1930), the 17 hymn pieces, the five printed verses of the Passion, the nine pieces of the Appendix. Each read by eye and by a machine reader; no pitch contradicts, but the machine leaves some small notes unread.
- By rule, not printed with these texts: versicles and prayers (tones of 1913 pp. 395-396, 407-408, as the site does already); the other verses of the Passion canticle in the 2nd and 6th tones (rules on pp. 349, 354-356, 374-375). The page says so.
- Libera, Kyrie, Requiescant and Miserere are from the burial chant work; the dead, Ave maris stella and O spem miram are proc1's files (copied in: take his newest).

## Misprints kept with a note, or found
- 1913 p. 143 sends to p. 48 for Veni Creator; it is on p. 148.
- 1913 p. 324: "Amici mei" has a note too few; the notes of 1930 are used.
- 1930 p. 461: "præténte", "Apostólicas"; the visitation names p. 234 for "Deus cujus miseratióne", which stands on p. 289.
- 1930 p. 456 "inrascáris"; p. 458 "confirmátum".
- Both books: "quo in soliditáte" in the prayer of the Holy Name.
- proc1's bmv_averegina.gabc: "qua" and "per" are e-f on the page (1913 p. 88, 1930 p. 89), not d-e.

## Not done, not sure
- No book here prints the tone "used at Pretiósa" for Laudáte Dóminum at the election of a Provincial, nor a tone for Laudáte púeri after the Holy Name procession, nor notes for the Glória Patri of the St Francis antiphon.
- The tone of the Miserére in the visitation is the one of the burial (1930 p. 207), with a note.
- For the visitation the prayer "Deus, qui inter Apostólicos" is given as p. 234 prints it, for one dead Bishop. The book has no plural.
- The hymns of 1930 have the same melodies (machine comparison only); their bars were not copied. The page shows the bars of 1913.
- Seen in the browser at 390 and 1100-1200 px, both editions, rubrics short and full: everything draws, nothing is wider than the page, no errors. The print view was built, but no paper or PDF was looked at.
- A second reader has not read these pages.

## For the merge
- proc3.patch has the changed files; the new files are in new/. js/rites.js has small additions only.
- build_proc.py takes its frame from prayers.html, which has changed since processions.html was last built (the body class changes and play.css is lost). The page handed over keeps the old frame: `python3 frame.py OLD NEW` after building.
- proc_monthly.py needs small changes in build_proc.py (import and an item kind "html"; the line break in vr() is the same as proc2's).

## To decide
- The Cæremoniale's own chapter on receptions (nn. 1773-1789, pp. 526-530) is not yet on caeremoniale.html. Add it there?
