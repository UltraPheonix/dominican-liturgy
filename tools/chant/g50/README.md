# The reader for the Graduale O.P. of 1950 (24 Dec 2026)

Sets every note of a Mass chant of ours (GABC) on its printed staff, so that a flat can hold "usque ad finem lineæ" (../FLATS.md), and
shows every note that is not on the page. The scans (two PDFs) and the Mac's reading of the words are not here (paths at the head of the files).

1. `g50.py`, `g50m.py`: printed page number -> page of the PDF. `g50_pages.json`: the page each chant's header names.
2. `st50.py`: the staves of a page (bend of the paper followed), each made straight; `al50.py`: the notes by their place on the staff, and the
   alignment with the GABC.
3. `sg50.py`, `tp50.py`: the shapes of the flat and the natural, learned from 874 and 139 printed signs; `de50.py`, `cf50.py`: the sound of
   every B from the signs on its line, against the file; `wr50.py --write`: into the files.
4. `un50.py`, `ex50.py`: our notes that are not on the page, printed notes that we have not. `sh50.py`, `zm50.py`, `rnd50.py`: pictures to look at.
5. `plant.py`: mistakes put into copies on purpose: of 600 wrong, missing or superfluous notes 591 were found; of 120 signs taken away
   118 made no difference to the sound read from the page. Liquescent half-notes are not seen. So every disagreement is looked at on the page.
6. The other 683 chants (v673): the same tools with `g50_pages2.json` (`nt50.py g50_pages2.json`, `cf50b.py`); `zi50.py OUT PKL PAGES idx...` enlarges the
   places of `nt50.py`; `ur50.py` shows the few B's where page and file differ. All 290 places marked were looked at enlarged: 61 mended (`notes.txt`), the rest are
   what the reader does not see (liquescent half-notes, flats on a ledger line, the turn of a line) or rubrics counted as notes.

## The strokes (bars), 24 Dec 2026, v693
`bars_mb.py` (was /tmp/qc/mb/mb.py) reads every stroke of the page by its two ends, in steps of the staff (0 = lowest line, 6 = highest):
`:` 6-0, `::` double, `;` 5-1, `;3` 5-2, `;4` 4-1, `;1` 3-0, `;2` 2-(-1), `;6` 6-3, `;5` 7-4, and sets it beside ours between the same two notes.
999 files, 975 aligned well. 282 strokes in 105 files had another shape than the page and were changed (only the stroke, no note);
24 strokes were missing in 15 files and were put in, each seen enlarged. `bars_pit.py OLD_DIR` = no note or flat of the others changed.
`bars_show.py` / `bars_show2.py` make sheets of cut-outs of one kind of difference; `bars_see.py`, `bars_big.py` enlarge a place.
Left as they are, because the print is broken there and ours is one of the possible shapes: 4295, 4762, 4872, 4880, 4900, 5009, 5170, 5336,
5620, 5706, 5784, 5861, 6145, 6155, 6179, 6227, 6256, 6261, 6283, 6294, 6556, 6650, 6712, 6865, 6869, 7096, 7231, 7297, 7304, 7306, 7542, 7870, 8003, 8151.
To do: the files the reader could not lay on their page (4292, 5072, 5102, 5710, 5742, 6111, 6336, 6843, 6847, 6895, 6938, 7303, 7321, 7324,
7979, 8039 and op-g50: circumduxit-co, ego-autem-oliva-in, jam-hiems-tr, laudes-ergo, magnificat-of, o-patriarcha-al, quasi-stella-fr-gr,
sanctitatis-se); the small ornamental notes (liquescents).
