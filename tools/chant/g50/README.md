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
