# Fr Thompson's Antiphonale: words and bars set again (24 Dec 2026)

The first reading (decode.py, assemble.py) put each group of notes to the last vowel left of it. Where a group stood a hair to the left of
its vowel it slid to the syllable before, and the next syllable was left without notes and written onto its neighbour ("Dómi(h/h)no").
It also lost the half bars that the typesetter built from two strokes (the strokes that also join notes), and wrote the small second note
of a liquescent before its head (e~f for fe~).

- decode.py (one folder up): now knows the built half bars: two strokes one over the other, 5.5 pt after a note and 4.5 pt before the next.
- underlay.py: every syllable of a line has at least one group; the cheapest setting by distance from the vowel. -> dp_<book>.json
- compare.py: the site's files against that reading: notes, bars, syllables. bars.py: puts in the lost bars (-w writes).
- show.py OUT WIDTH id...: the piece on his own page (PDF), to look at. The PDFs: Drive folder "Antiphons" (a1, a2a, a2b, a3, a4).
- realign.py, split.py: between two double bars, one group to one syllable when they are as many.
- set_1224.py: what was set by hand, from the pages of the Order's books where they have the piece.

**The Order's books decide where they differ from him**: Antiphonary 1862 (Ta1-352, 1-394, 1-498, 2b-621, 3-374, 3-450, 3-47, 3-736, 3-846, 3-959,
3-962, 4-1075; and, earlier, those in ta_check.py), Antiphonary 1933 (1-163 in the Matutinum p. 105, 2b-70 pp. 484-85, 2b-930 p. 1172 pdf, 3-131, 3-215,
3-220, 3-231), Matutinum 1936 (3-211 p. 99, 4-997, 4-998 pp. 206-07).
Not his page but the book: Ta3-374 "Clamavérunt": he has tone III; the book of 1862 (I, p. *27) has t. 7 and another melody: the book's is used.
Left: the 66 pieces of his book that no page of the site shows keep the old setting.
