# Verdict of the second reader: chap (nine rites, prayers.html) and proc3 (six rites)

62 fixes in fixes.json (the same in fixes.tsv; there \n is a line break): 31 for chap, against /tmp/wt-c; 31 for proc3, against /tmp/wt-proc3. "tree" says which. Apply them in order, each stands exactly once. Then `python3 tools/rites/build.py`, and for chap `python3 tools/prayers/build_prayers.py`. Tried on scratch copies: both builds pass.

| rite | may go live after the fixes | what was wrong |
|---|---|---|
| #chapter | yes | two rubrics left out (1924 p. 22; 1909 p. 199* = 1924 p. 174*); notes for "Benedicite" that no book gives for the Chapter; the fall of the voice at "Israël" (1924) |
| #gencap | yes | nothing |
| #election | yes, joined with proc3 (below) | "holy" missing |
| #excom | yes | "puta" = for instance |
| #magister | yes | nothing |
| #visit | yes | 1924: stop and capital in John 1, 3; "everlasting" health; two page numbers |
| #nuptial | **NO** | the prayers were never seen on a page. The Missal of 1939 is not on this machine as pictures (only its machine text) |
| #refectory | yes | on Maundy Thursday and Good Friday the page still told the Prelate to say "Fidelium"; the Easter antiphon could not be chosen on a fast day; Psalm 50 page numbers |
| #rules | yes | passed over nn. 1877-1881, 1883-1885, 1888 without saying where they stand |
| prayers.html | yes | four prayers sent to a text of the Missal that differs in some words; vesting prayers left out without a word |
| #convent | yes | need: "Processionals" not in the book |
| #legate | yes | need: "another Bishop" for "vel alius"; one quotation cut short |
| #prince | yes | mode 5 for mode 2 (1913 p. 141); five signs ¶; need as above |
| #prelate | yes | "kinsfolk" for familiares; "vestments" added to "ornamenta" |
| #master | yes, joined | nothing in the Latin or English |
| #prior | yes, joined | said that no book prints the tone "ad Pretiosa": both do (1913 p. 388, 1930 p. 399). The fixes set the psalm to it for a Provincial, and leave it read for a Conventual Prior |

"Yes" speaks of text, English, rubrics and chant. The changes in js/rites.js were only checked for syntax, not in a browser.

## The elections: how to join
Two rites, #master and #prior, each with three books to choose from: 1869, 1913, 1930. No separate #election.
1. chap's #election is split: its lines elec=mag become the edition 1869 of #master, its lines elec=prov,prior the edition 1869 of #prior.
2. The settings become one: pres = proc3's mag (yes, no); elec=prov, prior = proc3's pri (prov, conv).
3. The edition 1869 needs an era of its own ("cae"; now it has "old", which is 1913). edOf() and the row of the books in js/rites.js already take what they find in "editions"; on other rites "cae" falls back to the first book. The row is to be called "Book of".
4. Never mixed: the two rubrics of the Cæremoniale that proc3 put into #prior (caer(1844 ...), caer(1845 ...)) come out of 1913 and 1930: they stand whole in the edition 1869. (Two of my fixes complete n. 1844; they fall away then.)
5. The old address #election leads to #master.
6. What the Cæremoniale names by its first words stays marked as from the Breviary of 1909, as chap has it.

## For the lead
- chap and proc3 both changed js/rites.js, tools/rites/build.py, chant.py, need.py. My fixes are against each one's own tree; the joined tree has not been built.
- tools/hw39/gen_quad6h_prime.js still says "No Dominican book gives a tone" for Psalm 116: untrue (as above).
- burial.py has the same "kinsfolk" for "familiares" (live). The blessing of the table shows 1924 p. 174* for "Ad cenam vitæ", which stands on p. 175* (live). Not changed: not my work.
- For #nuptial: pictures of the Missal of 1939, pp. 96*-97*, are needed. Its Cæremoniale part is read and right; three fixes for it are in the file (n. 362 whole; "contacts").

## Not checked
- The nuptial prayers (above). Libera, Requiem, Psalms 50 and 129 in #prelate (the burial's work). Te Deum and Veni Creator (habit's). Media vita, Veni Sancte Spiritus, Regina cæli (scores already on the site). The last staff of the Salve Regina, 1913 p. 90. The bars of the 1930 chants (the notes were compared with 1913 by script).
- The page in a browser; print; a phone. proc3's processions (not mine).
