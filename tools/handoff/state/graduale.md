# Graduale O.P. 1928: work blocked on the Graduale (state at 2 Dec 2026, evening)

Helper task: everything in README/RULINGS listed as blocked on the Graduale. Order: Kyriale first, then the G28
Masses, then the rest. Standing rules apply (README "Standing rules", RULINGS.md): quote the rubric and page for every decision; use
Dominican books only; read every note from the scan and never infer it; test everything; do not push.

## State in one line
The index is built (below). No chant has been transcribed and no repo file has been changed, apart from this note.

## Sources (NOT in the repo)
- Graduale 1928 DjVu: /home/claude/books/grad/graduale_juxta_ritum_1928_paredes.djvu (an indirect DjVu: 399 component files
  0001_0001.djvu … 0399_0001.djvu in the same folder; dLibra/PSNC download). OHS 1965: /home/claude/books/ohs (165 files).
  **If /home/claude/books is gone, ask Joseph to re-upload them.** The older path in the README and g28_four_masses.md
  (/home/claude/dl/grad351/x/…) no longer exists. It is the same book.
- /home/claude/books/render.done exists, but /home/claude/books/grad/png/ is EMPTY: the 150-dpi render produced nothing.
  Render pages yourself (it is fast, about 0.3 s a page):
  `ddjvu -format=pnm -page=N <djvu> out.pnm` gives the full spread, 5616x3744. The left printed page is x 0-2808 and the right is
  x 2808-5616. For more detail: `ddjvu -format=png -page=N -scale=400 <djvu> out.png`.
- Text layer (OCR, words only, the notes are garbage): `djvutxt --page=N <djvu>`, or the saved copy
  tools/handoff/scratch/g28pages.json (798 entries {djvu, half, lines}; half 0 = left page, 1 = right).
- Helpers already in the repo: tools/g28/blobs.py (note heads → gabc letters, given the staff-line ys), tools/g28/staff.py (staff crop
  with a pitch grid and the text-layer words), tools/handoff/scratch/g28w/{crop,crop2,staffs,lines,bars}.py,
  tools/handoff/scratch/omr/notes.py. Usage is in tools/handoff/g28_four_masses.md, "How to resume".

## PAGE INDEX (printed page → djvu page), from the running heads of the text layer. Do not rebuild it.
Each djvu page is a two-page spread. Let k = 2*djvu + half (half 0 = left, 1 = right):
| printed pages | rule | example |
|---|---|---|
| front matter | djvu 1-11 | 3r title; 4r Master's letter; 6l "De signorum usu"; 6r Asperges; 10l "Modi communes" (Paschal Alleluia after the Office), 10r "Cantus Alleluia post Offertorium vel Communionem" + Errata |
| 2 … 462 | k = p + 22 → djvu = (p+22) div 2, even p = left | p. 2 = djvu 12 left (Adv. I); p. 380 = djvu 201 left |
| 463 … 472 | k = p + 24 | p. 463 = djvu 243 right |
| 474 … 598 | k = p + 28 | p. 567 (Guardian Angels) = djvu 297 right |
| 599-600 | the bound-in S.R.C. supplement leaf of 1933 (St Albert): djvu 314 right and 315 left | |
| 601 … 604 | k = p + 30 | p. 601 = djvu 315 right |
| 2* … 160* | k = p + 634 → djvu = (p+634) div 2, even p = left | p. 117* = djvu 375 right; p. 160* = djvu 397 left |
| end | djvu 397 right to 399: library stamp/blank. **The book has no index; the scan ends at p. 160*.** | |
(Runs checked: offset 22 holds for djvu 12-242, 24 for 243-248, 28 for 251-313, 30 for 315-317, and 634 for 318-397.)

### The Kyriale of 1928, where each part sits (pp. 115*-160*, from the text layer; check each on the scan)
Pro Defunctis: Sanctus 115*-116*, Agnus 116*, Communio Lux aeterna 116*, Requiescant 116*.
"ORDINARIUM MISSÆ":
- **I. In Festis solemnibus, 1** — Kyrie 117*; Gloria 117*-119*; **Credo I** 119*-121*; Sanctus 121*-122*; Agnus 122*; Ite 122*.
- **II. In Totis Duplicibus communibus et Dominicis majoribus** (rubric 123*: "Etiam Dom. infra Oct. sol. et supra; Diebus Oct. sol.
  et supra; et Dom. in quibus mem. Totius Duplicis vel Oct. sol. facta fuerit") — Kyrie 123* (+ rubric "In Dominicis Adventus et
  Quadragesimæ cantari potest Kyrie, pag. 152*"); Gloria 123*-125*; "Credo ut in Missa præcedenti, vel ut pag. 156*" (125*);
  Sanctus 125*; Agnus 125*-126*; Ite "vel Benedicamus Domino" 126*.
- **III. In Duplicibus et Dominicis minoribus, 1, et infra octavas solemnissimas et solemnes** — Kyrie 126*; Gloria 127*-128*;
  Sanctus 128*; Agnus 129*; Ite vel Benedicamus 129*; rubric "Eisdem diebus cantari etiam potest Ordinarium, pag. 153*" (129*).
- **IV. Tempore Paschali in Dominicis et Duplicibus et supra** — Kyrie 129*-130*; "Gloria in excelsis, etc., juxta solemnitatem
  diei, vel ut pag. 150*" (130*); "A Sabbato Sancto usque ad Sabbatum sequens inclus." Ite, missa est, alleluia, alleluia (130*);
  "Ceteris diebus Ite, missa est, cantatur juxta solemnitatem diei" (130*). (No Sanctus or Agnus is printed in IV.)
- **V. Sabbatis, Festis et Octavis B. M. V.** — Kyrie 130*-131*; Gloria 131*-132*; Sanctus 133*; Agnus 133*-134*; Ite 134*.
- **VI. In Semiduplicibus et Simplicibus, infra Octavas simplices et in Missis votivis** — Kyrie 134*; Gloria 134*-136*;
  "Sanctus, et Agnus Dei, ut pag. 128*-129*, vel ut pag. 156*" (136*); Ite vel Benedicamus 136*.
- **VII. In Festis Trium Lectionum** (136*) — "Kyrie, et Gloria, ut in Missa præcedenti, pag. 134*. Sanctus, Agnus, et Benedicamus,
  ut profestis diebus."
- **VIII. Profestis diebus** — Kyrie 136*; Sanctus 136*-137*; Agnus 137*; Benedicamus 137*.
- **Modus respondendi in Missa** — Ad Orationes and "In fine" 137*; Ad Evangelium 138*; Ad Præfationem in tono solemni 138*;
  in tono feriali 138*-139*; Ad Pater noster et Pax Domini 139*.
"CANTUS EX GRADUALI ROMANO DEPROMPTI" (140*-160*):
- **IX. In Festis solemnibus, 2** — Kyrie 140*; Gloria (with the alternative "vel Gloria" intonation) 140*-142*; Sanctus 142*;
  Agnus 142*-143*; Ite 143*.
- **X. In Festis Solemnibus, 3 (De Angelis)** — Kyrie 143*-144*; Gloria 144*-145*; **Credo II** 145*-148*; Sanctus 148*-149*;
  Agnus 149*; Ite 149*.
- **XI. Tempore Paschali** — "Kyrie, ex Ordinario IV. Extra Tempus Paschale Kyrie, ex Ordinario II." (150*); Gloria (with a "vel"
  intonation) 150*-151*; Sanctus 151*-152*; Agnus 152*.
- **XII. In Dominicis Adventus et Quadragesimæ** — Kyrie 152*-153*; "Credo III. Sanctus, Agnus et Benedicamus, ex Ordinario II." (153*).
- **XIII. In Duplicibus et Dominicis minoribus, 2** — Kyrie 153*; Gloria (with a "vel" intonation) 153*-155*; Sanctus 155*;
  Agnus 155*-156*; "Ite, missa est, ex Ordinario III." (156*).
- **XIV. In Semiduplicibus et Simplicibus, infra Octavas simplices et in Missis votivis** — Sanctus 156*; Agnus 156*-157*.
- **Credo III** 157*-160*.
- Final rubric, p. **160*** (djvu 397 left): "Qualislibet cantus hujus Ordinarii superius in una Missa positus adhiberi potest etiam
  in alia, Feriis tamen exceptis; Kyrie de Tempore Paschali vero aliis anni partibus cantari non solet, neque Tempore Paschali in
  Ordinariis de B. M. V. et de Angelis, neque in Semiduplicibus et infra."

### How the site stands now (js/app.js, read only, not changed)
- The Ordinary is picked by kyriale39() (1939, from the 1928 headings above, lines ~1086-1110), autoKyriale() (1960),
  paschalKyrie(), and ordinaryIds() (~1154-1199). Parts come from D.kyriale in data/masses.js: GregoBase **G50** chants with
  **G50 page numbers** (G50 = G28 + 9 pages throughout the Kyriale, e.g. Kyrie I G50 126* = G28 117*; Credo II 154* = 145*).
  The three files gabc/opX-{gloria,sanctus,agnus}.gabc are added at the top of app.js.
- Missing from D.kyriale (and from GregoBase source 14): all of Mass IX; the Gloria, Sanctus and Agnus of X (the opX files only);
  Credo III; the Paschal Ite of IV (7310 "Ite IV" is G50); Ite IX. ORD_FALLBACK (app.js l. 1073) borrows parts from other Masses
  where they are missing.
- **Citations to correct:** app.js l. 1133 and l. 2638 cite "p. 155*" for "neque Tempore Paschali in Ordinariis de B. M. V. … neque in
  Semiduplicibus". On the scan this rubric is on **p. 160***. The chants' `pg` fields in masses.js are G50 pages, not G28.

## Done
1. The page index and the Kyriale map above.
2. Checked: djvused, ddjvu, djvutxt and gregorio are installed (/usr/bin). gregorio must run from /tmp with a relative output (README).

## Left to do (exact order)
A. **Kyriale, transcribed from the 1928 scan** (Joseph: "Do whatever the missal says, transcribe everything"), one gabc per part:
   I (Ky, Gl, Credo I, Sa, Ag, Ite); II (Ky, Gl, Sa, Ag, Ite/Benedicamus); III (Ky, Gl, Sa, Ag, Ite/Benedicamus); IV (Ky, Paschal Ite);
   V (Ky, Gl, Sa, Ag, Ite); VI (Ky, Gl, Ite/Benedicamus); VIII (Ky, Sa, Ag, Benedicamus); the responses 137*-139* (7 pieces);
   IX (Ky, Gl, Sa, Ag, Ite); X (Ky, Gl, Credo II, Sa, Ag, Ite); XI (Gl, Sa, Ag); XII (Ky); XIII (Ky, Gl, Sa, Ag); XIV (Sa, Ag); Credo III.
   That is about 59 pieces.
   - Proposed naming, following the existing op-g28-* pattern: gabc/op-g28-ky-<mass>-<part>.gabc (e.g. op-g28-ky-I-gloria,
     op-g28-ky-II-ite, op-g28-credo-III). Put a header comment naming the source: "Graduale O.P. 1928, p. N* (djvu D left/right)".
   - Method: render the staff, read every note on the scan with the tools/g28/blobs.py pitch list as an aid, and write the gabc.
     Where GregoBase G50 has the piece (ids in the D.kyriale list; the G50 page is G28 + 9), compare it AFTER reading the scan, as a
     cross-check only, and log each difference with its page.
   - Wiring: add the new ids to D.kyriale with names in the existing pattern ("Kyrie I", "Gloria IX", "Credo III" …) so that
     part()/find() pick them up. Replace the G50 ids with the G28 ones. Shrink ORD_FALLBACK to the book's own cross-references:
     VI Sanctus/Agnus = III (p. 136*, "ut pag. 128*-129*", or XIV "vel ut pag. 156*"); VII = VI Ky/Gl + VIII Sa/Ag/Benedicamus (136*);
     XI Kyrie = IV in Paschaltide, II outside it (150*); XII = Credo III + II Sa/Ag/Benedicamus (153*); XIII Ite = III (156*).
     Add Credo III to the Options Credo list (the l. 3138 regex picks it up once it is in D.kyriale). js/app.js is shared with another
     helper, so make only small Edit-tool edits and run `node --check js/app.js` after each one.
   - Test: gregorio compile; tools/check/overlap_check.py; the Mass page in Chrome (bash /tmp/srv.sh, port 8765), checking at least
     one day for each Mass I-VIII and Paschaltide.
B. **The four G28 Masses** (Guardian Angels, Teresa, Raphael, Albert). The gabc files gabc/op-g28-{angeli,teresia,raphael,albertus}-*
   exist, and git log v226 says "G28 saints' Masses". **Not verified this session:** first check whether g28_four_masses.md's "Left to
   do" (the second pass on every file; Teresa al/of/co; Raphael gr/co; Albert gr/al) was finished and wired (corrections.json `set`).
   Pages: Angels 567-571 (djvu 297 right to 299); Teresa 586-588 (djvu 307-308 left); Raphael 589-590 (djvu 308 right, 309 left);
   Albert p. 601 (djvu 315 right) + the 1933 leaf (djvu 314 right, 315 left).
C. **EpiDom1 / PentDom1** (README 1960 section; app.js LACK_EN, showLacking): the 1st Sunday after the Epiphany / after Pentecost
   in 1960 (M65 pp. 27, 199). Find their chants in G28: Epi1 (Sunday within the octave) and Pent1 Masses in the Temporale (use the
   index above).
D. **The Pentecost Ember Saturday Alleluias** (Pent0s; ruling: G28 pp. 261-262 → djvu 141 right and 142 left); **C104s** Gradual
   (ruling: G28/G50 pp. 104*-105* → djvu 369 left and right, Missal p. 90* "Misit Dóminus … de morte eórum"); **S0609b** (plural
   Introit); **S1119**.
E. **Votive chants that are text-only now** (the votive Masses added on 2 Dec: Trinity 39*, Sacred Heart 44*, Passion 47*, Holy Name
   50*, Angels 61*, Guardian Angels 62*, St Joseph 62*, Peter & Paul 63*-64*; the feasts' votive forms). These are Missal pages;
   look each up in G28.
F. **The Paschal Alleluias for C64s, C93s and Peter & Paul; the Guardian Angels votive Tract; the Seven Sorrows Alleluia.** Also
   README: "js should take the LAST item of season.asc.al (M2 note)".
Before starting C-F, grep the "propers not available yet" markers (js/app.js showLacking ~l. 3106, booklet.js l. 829) and the masses
whose parts carry no gabc. Text-layer searches in g28pages.json find the pages quickly (normalise ae/æ, j/i, u/v).

## Files changed
- tools/handoff/state/graduale.md (this file, new). No other repo file was touched.
- Scratch outside the repo (can be deleted): /home/claude/books/grad/work/{idx.py, idx.tsv, p375.pnm, p117s.png, p117s_small.png}.

## Questions for Joseph (page numbers in the 1928 Graduale)
1. p. 123* (Mass II): "In Dominicis Adventus et Quadragesimæ cantari potest Kyrie, pag. 152*" (XII). Should the site use XII on those
   Sundays by default, or only offer it as an option?
2. p. 129* (Mass III): "Eisdem diebus cantari etiam potest Ordinarium, pag. 153*" (XIII); p. 140* ff., IX and X as "Festis solemnibus,
   2/3". Should these be offered as alternatives (Options), with I/II/III as the default?
3. p. 125* (Mass II): "Credo ut in Missa præcedenti, vel ut pag. 156*". The text layer reads 156*, but Credo III begins on p. 157*.
   Check the scan; it may be a printer's slip for 157*. Is the default Credo I, with Credo III as the "vel"?
4. pp. 129*-130* (Mass IV): no Sanctus or Agnus is printed, and the Gloria is "juxta solemnitatem diei, vel ut pag. 150*". Should the
   Sanctus and Agnus in Paschaltide follow the day's rank (as the Ite does: "Ceteris diebus … juxta solemnitatem diei")? Or should
   those of XI (pp. 151*-152*) be used?
5. p. 160*: "Qualislibet cantus … adhiberi potest etiam in alia, Feriis tamen exceptis". This allows free choice of the Ordinary
   except on ferias. Should Options allow any part from any Mass, except on ferias?

## How to resume ("continue")
1. Check that /home/claude/books/grad exists (otherwise ask Joseph to re-upload the Graduale 1928 DjVu zip and the OHS 1965).
2. Read README.md, RULINGS.md, this file and g28_four_masses.md.
3. Start item A with Mass I (p. 117*, djvu 375 right): `ddjvu -format=pnm -page=375 <djvu> /tmp/p375.pnm`, crop x 2808-5616, find
   the staves (tools/handoff/scratch/g28w/staffs.py with XA=3300, XB=4700 for a right page; 700/2250 for a left page), and read
   staff by staff.
4. Send the coordinator a short status message after each Mass of the Kyriale.

## 2 Dec 2026, 21:25: the Kyriale is under way (Joseph: "work on the kyriale with the remaining usage credits")
Three helpers transcribe it from the 1928 scan. Each writes gabc/op-g28-ky-<MASS>-<part>.gabc, op-g28-credo-<N> and
op-g28-resp-<name>, and keeps a manifest of finished pieces in tools/g28/kyriale/{A,B,C}.json:
- A: I, II, III, IV
- B: V, VI, VIII, VII cross-references, the responses
- C: Credo III, IX, X, XII, XI, XIII, XIV

To resume, read the manifests and finish whatever piece is missing. Then do the wiring, which the coordinator owns:
- D.kyriale ids;
- ORD_FALLBACK from the book's cross-references;
- Joseph's rulings: XII is the default on the Sundays of Advent and Lent; IX, X and XIII are offered as alternatives;
  Sanctus and Agnus in IV follow the day's rank; free mixing except on ferias.

The p. 155* citations in app.js are now p. 160*.
Wiring done by the coordinator (local, 2 Dec, 21:45):
- **Loader:** js/app.js has a KY28 loader (top of file). `python3 tools/g28/kyriale/wire.py` fills its list from the manifests;
  it wires only files whose gabc exists, and each 1928 file replaces the 1950 GregoBase piece of the same name.
- **Kyrie XII** is the default on the Sundays of Advent and Lent (p. 123*, Joseph).
- **"Mix parts (p. 160*)"** in Options: four selects, Kyrie, Gloria, Sanctus, Agnus, from any Mass. They are off on ferias
  (Missa VIII). In the address they show as `kyp=ky.XIII,sa.IX`. Tested in Chrome on Adv1, S1203 and Quad1m.
- **Still to do:** run wire.py when the manifests are complete; check one day per Mass; mass_sweep.
21:45: Joseph ran out of credits and the helpers were stopped. The manifests tools/g28/kyriale/{A,B,C}.json list what is finished
(A: I, II in progress; B: V, VI, VIII, responses in progress; C: Credo III, IX in progress). To resume, carry on from each manifest's
last piece in the same order, then run wire.py, the Chrome check, mass_sweep, and push when Joseph says.
