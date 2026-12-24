# Checking the notes of the rites on the pages
bb.py draws the staves of a page with the letters the reader sees; alb.py lays every score of burial_chant.py on its staves, note by note and bar by bar (`alb.py b13`, `alb.py b30`; `alb.py b13 draw OUT libera ...` writes our letters and syllables over the staves);
bk.py says on which staves each piece stands; pr.py cuts the pages of the Processionaria of 1913 (13:page of the pdf:staff) and 1930 (30:printed page:staff). They use the reader of tools/chant/flats (st50, al50) and tools/chant/abl/second.
The paths are those of the work place (/tmp/qc/bur). burial_states.js opens the burial in every state (both books, who is buried, phone and computer) and counts the scores that are drawn.
