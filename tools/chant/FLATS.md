# Flats and naturals (23 Dec 2026)

**The Order's rule** (Processionarium 1913, De cantu, p. 329 = pdf 345; so also 1930, pdf 178; the preface of the Antiphonary of 1933
sends to the rules of the Processionarium): "Signum b molle ... Effectus autem ejusmodi signi se extendit usque ad finem lineæ, nisi
prius ♮ quadro evictus fuerit." A flat holds to the END OF THE PRINTED LINE, across bars and double bars, unless a natural takes it
away. The Roman use (and so GregoBase, exsurge, Gregorio) lets it fall at the next bar or the next word.
It can be seen in the books: "Astitérunt" (Good Friday): Triduum 1927 p. 135 has *terræ ... convené-runt* on one line with ONE flat;
the Antiphonary of 1862 (t. I p. 376) breaks the line before *vené-runt* and prints the flat AGAIN; both give the same sounds.

**What we do**
1. The FILE says how every B sounds, with signs that every program reads right: the flat again after a bar or at a new word, a
   natural at the first natural B after a flat. The sound is read from the page: which B stands on the line of the flat.
2. The SCREEN draws the Order's way: js/flats.js turns the signs into exsurge's soft signs. Each line on the screen has one flat before
   its first flat B, and a natural only where the B is natural again on that line. A file with an "open" B (the two readings differ and
   nobody has looked at the page) is drawn as before.

**Tools**
- flats_write.py: states(body) = the sound of every B; fix(body, want) = the file with the signs for the sounds wanted.
- flats_cadence.py: the four Passions (Christ all B flat; the flat of a cadence to the next bar). Run after gen_passion.
- flats_hymns.py: every stanza of the hymns sung whole (op-hyf-*, C49-telucis-*) sounds like the first. Run after tools/hymns/build_full.py.
- flats_test.js: draws every score with and without js/flats.js at 330, 520 and 720 px: no pitch may change, and a singer who follows
  the rule above must read the sound of the file. Must say 0 / 0 / 0.

**Done (v650)**: the 1933 Antiphonary (517 pieces looked through, 239 files changed; second reader: 549 places and 140 other pieces),
the Matutinum of 1936 (10), the Nocturnale (47, by the rows of its PDFs), Thompson's Antiphonary (20, the same; compared with the
books of the Order where they have the piece), the Passions (171 files), the Tenebrae lessons, the washing of the altars, the Exsultet,
the Mandatum, the Pange lingua (Triduum 1927), the hymns sung whole.
**Done (v672)**: 318 Mass chants after the Graduale of 1950 (tools/chant/g50, every B from the signs on its printed line: 732 of 4,221
changed their sound, nearly all to flat). The book itself shows the rule: where the next line begins with a flat B, it prints a small flat beside the custos
AND the flat again at the head of the new line (pdf 1: 17, 254, 346 ...; ten places in these chants), which it would not need if the first one held on.
The same reading showed 27 wrong notes in 21 of these files (list in tools/chant/g50/notes.txt); mended after the page.
As printed, though a sister piece differs: 5315 "di-lé-xi" (p. 466), the second low B stands on a new line without a sign: natural; in 4854 and 6142 it
stands on the same line: flat.
**Done (v673)**: the B's of the other 683 chants of the Graduale of 1950 read too (6,501): one differed (Kyrie of the ferias, 7979: the flat stands only at the last "eléison").
**Done (v694)**: the Graduale of 1928 (tools/chant/g28read).
**Done (v696)**: the pieces of 1862 (J1-, J2-, 717 with a flat): every B that is natural after a flat on the same printed line was compared with the natural
sign on the page; five B's without one became flat: J1-570-5 (S. Agatha, "in-voco", "carná-lem"), J1-678-1 ("viví-fi-cum"), J2-293-1 ("De-i"; the book prints
the flat again before "por-ta" on the same line, though it still holds). Nothing is open now.

**Where the file keeps the melody of the book against the bare line** (the page leaves a sign out, the same melody has it elsewhere):
- 6781 "Elégit Maríam Deus" p. 639: "Ma-rí-" natural. 7121 "O beáta Cæcília" pp. 1041-42: last "Glória" natural.
- 6018 "Solémne laudis" pp. 715-16, stanza 5 "Cælésti-bus" flat, as in the other stanzas.
- Ta2a-649 "Astitérunt": Thompson prints a flat at "Dóminum"; the Triduum of 1927 (p. 135) and the Antiphonary of 1862 have a
  NATURAL there: the Order's books are followed (also "sus" gf).
- Ta3-90 "Confitémini": "ex-célsum" natural, as in the Antiphonary of 1862 (t. I p. 492), where it stands on a new line.
**As printed, though a sister piece differs**: 6918 "allelúia" p. 298 (new line: natural; flat in 17 others), 5349 p. 373, 6661 p. 874,
6544 p. 88* / 7186 p. 762.
**Signs once read as notes** (washing of the altars, r01, r03, r08, r09, r10, a22, a24): mended from pp. 83-106 of 1927; the page numbers
in all 42 files are now those of the book. The rest of these pieces (syllables, notes) still needs a second reading: TODO.
