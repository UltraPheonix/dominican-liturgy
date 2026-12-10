# Eye pass — round 1 (2026-11-26 evening): helpers' reports, condensed. 46 feasts, fix/b00…b05.json. Nothing was illegible.

Done (key = title): b00 Margarita de Sabaudia (v2 pdf 1098-1100), Jacobus de Benefactis, Barbara, Sebastianus Maggi, Dominicus Sylensis,
Thomas Ap., Maria Mancini, Stephanus Protomartyr · b01 Joannes Ap., Innocentes, Thomas Ep. M., Gundisalvus, SS. Nomen Jesu ·
b02 Stephana de Quinzanis, Antonius Abb., Cathedra Romana, Fabianus & Sebastianus, Agnes, Vincentius, Raymundus ·
b03 Marcolinus, Conversio S. Pauli, Margarita de Hungaria, Chrysostomus, Translatio S. Thomæ, Franciscus Salesius, Octava S. Raymundi
(memoria only), Martina, Petrus Nolasco, Ignatius · b04 Purificatio, Blasius, Agatha, Dorothea, Romualdus, Joannes de Matha,
Bernardus Scammacca, Scholastica · b05 Catharina de Ricciis, Nicolaus Palea, Jordanus, Gregorius X, Laurentius a Ripafracta,
Octava S. Catharinæ, Cathedra Antiochena (extra T.P. form only), Petrus Damianus.

DECISIONS NEEDED (ask Joseph / decide once, then normalise all fix files):
1. Accents. This printing does NOT accent æ (sæculo, quæsumus, præmium), nor y, nor capital initials (Innocens, Ordinis, Angelus).
   Helpers typed as printed (some files mixed with ǽ / Ínnocens from the machine text). The site elsewhere uses ǽ and accented
   capitals. Choose: (a) as printed, (b) site convention (normalise with latdict). Either way make it uniform.
2. Prayer conclusions: 'Per.' expanded to 'Per Dóminum.'; printed full forms kept (Stephen 'qui tecum vivit', Holy Name 'Qui tecum').
3. Memoriae of the Christmas-octave feasts were put under v1.magn (+ versicle in the note); Octava S. Raymundi = memoria only,
   its antiphons under v1.magn / laud.bened / v2.magn → the build needs a proper 'memoria' shape.

MACHINE READING FAULTS FOUND (why unverified machine text is never shown — build.with_proper now uses verified text only):
- Offices missing from propers1909.json, their text merged into the feast before: 02-04 Andreas Corsini (in Blasius), 02-11 Desponsatio
  B.M.V. (in Scholastica), 02-17 Septem Fundatores (pdf 1002-1011, in Gregorius X; has a second T.P. form), 02-19 Alvarus (1012-1013),
  02-21 Aimo (1015-1016), 02-24 Matthias (from 1025, in Petrus Damianus), 11-28 Zedislava (in Margarita de Sabaudia, v2), 01-19
  Andreas a Piscaria (pdf 918-919). → transcribe these directly from the pages (no machine entry needed: fix key = calendar title).
- Lessons misnumbered or missed when the first lesson falls at a page foot (Stephana, Margarita de Hungaria, Franciscus Salesius,
  Petrus Damianus); responsories run into lessons; wrong 'pages' from show.py (Maggi, Stephen, Translatio) — trust the feast title on the page.
- Maggi: machine v1.magn/laud.ant/laud.bened/v2.magn belong to another Office (dropped: unverified machine text is not used).

NOT YET TRANSCRIBED (noted in each entry's 'note'): proper hymns (Gundisalvus 'Ad sacerdótis nova', Catharina de Ricciis, Cathedra
'Jam bone Pastor', Raymundus), Little-Hours chapters/responsories of full Offices, Lauds chapters and versicles, Purification's
Compline antiphons and the prose Inviolata, commemorations printed with a feast (Vedastus & Amandus, Apollonia, Timotheus, Polycarpus,
Julianus, Marcellus, Prisca, Emerentiana, Paulus Eremita, Valentinus…), 'Per Octavam' rubrics, the T.P. forms (Cathedra Antiochena,
Septem Fundatores), 'Post Cineres' rubrics for the I Nocturn lessons, Innocents: Te Deum not said (R. ix repeated) unless Sunday.
New key used by helpers: v1.vr (versicle after the hymn at I Vespers) — supported by the build.
Printed oddities kept as printed are listed in each entry's note (e.g. Margarita de Hungaria vj 'Póntifem', Catharina vi 'Extasum').
PDFs: /tmp/b09/v1.pdf, v2.pdf were symlinks to the uploads, now BROKEN (uploads gone after a container restart); the helpers read
/tmp/b09/b1.pdf, b2.pdf (CMAA scans of the same edition, same pagination — checked: 1577 pages, page 965 identical).

# Eye pass saints-b (branch eyepass-saints-b, 2026-12-10): where it stopped (task changed by the coordinator)
- DONE commune1909_plural.json: the 1909 Breviary prints NO Commune plurium Confessorum / plurium Virginum (index of Commons,
  v1 pdf 1556-1557, book pp. 250*-251*: the only plural Common is plurimorum Martyrum, already in commune1909_eyepass.json).
  Saved instead: the Memoria forms for several Confessors (pdf 1374, 1382) and several Virgins (pdf 1393, 1402; no oratio printed),
  and the Paschaltide memorial rubric (pdf 1431).
- DONE s_marapr2.json: 'S. Joseph Conf. Sponsi B. Maríæ Virg. — Tempore Paschali' (pdf 1069-1073, with Per Octavam memorials) and
  'Octava S. Joseph — Tempore Paschali' (pdf 1074-1076).
- FIXED s_marapr.json 'Octava S. Joseph' lesson vi: 'in verbo pósito' -> 'in verbo propósito' (pdf 1068, 'pro-|pósito' across a line).
- STOPPED AT: St Gabriel Tempore Paschali (pdf 1092-1098, book pp. 1006-1012): pages located and OCR read, NOTHING written yet.
- NOT STARTED: Annunciation T.P. (from book p. 1033) and its octave days (pdf ~1110-1127); St Vincent T.P. (pdf 1155-1163) and its
  octave days (pdf 1148-1154); s_octnov.json; s_decfeb.json (lists of the feasts still missing: run the calendar check against
  fix/*.json; note that h00/h01 entries hold only prayers).

# Eye pass saints-b2 (branch eyepass-saints-b2, 2026-12-10): where it stopped
- DONE s_marapr2.json (March-April leftovers, all read on the page): Gabriel T.P. (v1 pdf 1092-1098); Annunciation T.P. with
  Compline and Per Octavam (1119-1125); Octave day of the Annunciation T.P. (1125-1128) and Lent (1115-1118); days within the
  Octave of the Annunciation, Lent (1109-1115); St Vincent T.P. (1155-1160); St Vincent within the octave T.P. (1160-1161) and
  Lent (1147-1152); Octave day of St Vincent T.P. (1161-1164) and Lent (1152-1155). Fixed s_marapr.json St Vincent (Lent)
  I Vespers antiphon: 'cúriæ' had been dropped (pdf 1140).
- commune1909_plural.json: unchanged from saints-b (no plural Confessor/Virgin Common in the 1909 book).
- s_octnov.json, 1-18 October DONE (v2 pdf 922-977): Eustachius (lessons), Guardian Angels (full), Massias (lessons),
  St Francis (full) + octave day, Raymund of Capua, Bruno, Octave of St Michael (memorials), Carrerius, Birgitta, Dionysius,
  Louis Bertrand (full) + octave day, Leodegarius (oratio), James of Ulm, Edward, Magdalena de Panateriis, Teresa (full), Luke.
- STOPPED AT: 19 Oct S. Petri de Alcantara (v2 pdf 977 R). NOT STARTED: rest of October, November, s_decfeb.json.
