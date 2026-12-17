# The chant reader for the clean type (Matutinum O.P. 1936) and the big type (Antiphonarium O.P. 1862)

Tools only; the scans are not here. `staff.py` finds the staves, `heads.py`/`read36.py` the notes, bars, flats and words of a staff (1936),
`j62.py` the heads of the 1862 Antiphonary, `asm.py` puts the notes under the known text (GABC).

Psalm 94 (`data/chant/op/Venite-*.gabc`, made by `venite_make.py`, which holds every correction made by eye):
- I, II, IV A, V, VII: Matutinum 1936, Toni communes, pp. 3-17; IV B: the same, In Nativitate Domini, pp. 21-24;
- III, VI A, VI B: Antiphonarium 1862, t. I, pp. 6-8, 15-19.
- In tone II the 1936 book prints "coram Deum, qui fecit nos", a misprint: "coram Dómino" as in its other tones and in the Breviary.
- `cmpT.py`: note by note against Fr Thompson's typesetting of the same two books: every difference was looked up on the page, and the page followed.
- Which tone goes with which invitatory: printed after each one in the two books ("Ps. Veníte, pag. 9"); js/office.js veniteTone().
