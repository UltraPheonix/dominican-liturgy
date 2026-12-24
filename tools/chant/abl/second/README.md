# The washing of the altars read a second time (24 Dec 2026)

The 42 pieces gabc/op-abl-* set note by note on their printed staves in the Ecclesiasticum Officium O.P. (Triduo ante Pascha) of 1927, pp. 83-111,
and the nine responsories of Matins also on their other printing, pp. 8-34. Paths at the heads of the files are those of the workspace; the scans are not here.

- `t27.py` the pages (book page p -> half of a scanned opening), `run.py` the alignment (uses ../../g50/al50.py, st50.py), `run2.py` against the other printing.
- `bars.py`, `cbars.py` the bars read by machine (half, full, double) and set against the file: on the 42 pieces, looked at by eye beforehand, it found all of
  them; what it marks wrongly are naturals and broken lines.
- `liq2.py` every note with a stem on the left and a small note under it (liquescents), enlarged. `ov.py` every staff with our letters, bars and syllables on it:
  all 154 staves were looked at one by one. A syllable's first note stands over its vowel.
- `off.py` the copies in data/chant/op (Office): the same notes, with the bars of pp. 8-34 (at Matins the book divides more often than at the washing).
Result: 24 of the 42 mended.

The other chants of the book (v691): `run4.py`, `run5.py`, `run6.py` (which piece on which pages), `ov4.py` (every staff with our letters on it), `wh4.py` (a place enlarged), `hw2.js` (holyweek.html: every score drawn). 47 mended.
