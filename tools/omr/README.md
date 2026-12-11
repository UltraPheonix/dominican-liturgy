# The chant reader (OMR) for the 1862 Antiphonarium (Jandel)

Runs on Joseph's laptop (~/Desktop/overnight/omr, the scans in ../pdfs). Nothing from it goes on the site until checked.

- `omr_read.py`: staves (also broken or faint lines), clefs (C and F, by the wedges and by templates cut from the book:
  `t_C.npy`, `t_F.npy`; disagreements left as `?`), clef changes in mid-staff, square heads, heads joined side to side or
  corner to corner (split on the staff's pitch grid), rhombi, the custos. Pitches as GABC letters (staff positions).
- `vocr.swift` (compile: `swiftc -O vocr.swift -o vocr`): the Mac's own text recogniser (Vision) for the words under the
  staves, with places. Nothing installed.
- `omr_words.py`: words to syllables (the book's hyphens, else Latin rules), notes to syllables, bars, the initial letter,
  GABC per staff, and a `check` list of what is uncertain.
- `omr_proof.py` (and `omr_proof_all.sh` on the laptop): proof sheets, the reading written onto each scanned page.
- Tests against GregoBase (`jandel_gb.json`, its 125 pieces from this book): `omr_eval.py` (notes), `omr_wcmp.py`
  (syllables and their notes), `omr_errs.py` (kinds of difference).

State (11 Dec 2026): notes 95.9% agree with GregoBase (24 pieces exact); syllables found 80%, of these 80% with exactly
GregoBase's notes. To do: flats; the thin full-height strokes between words (book's own, GregoBase leaves them out: ask
Joseph); initials Vision does not read (classify by the book's own letters); syllable boundaries.
