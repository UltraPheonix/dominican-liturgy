# The chant reader for the Antiphonarium O.P. of 1862 (two volumes)

Runs on this Mac (Control Centre, section "Chant reader") or in the cloud. The scans are not here. Order:
1. `b62.py`: a page -> its staves, clefs, notes (measured against the lines), bars, flats, the custos, and the letters under the staff with their places (Tesseract).
2. `strips.py`, `pack.py`, `chant_train.py` (`train.sh`: with LM Studio's PyTorch, nothing installed): the small model, taught by the lines whose custos
   agrees with the next line. `apply.py`: the model reads every staff; a note is doubtful where the two readers differ.
3. `al62.py`: a known text -> its place in the book -> the notes under its syllables (GABC). `prod62.py`: every piece of the two Offices without notes,
   with the checks (custos of every line, the words against a second reading of the page, the piece begins at its own initial). `write62.py`: the site's files `J<volume>-<pdf page>-<staff>`.
4. Checks: `cust.py` (99.4% of 11,225 line ends agree), `bench.py` and `sylb.py` (against GregoBase's 125 pieces from this book), `look3.py` (the page
   with the reader's syllables over it), `doubt.py` (the notes on which the two readers differ: of 128 looked up, the model was right on all but bits of letters outside the staff).
