# HANDOFF S3 (16-17 Dec 2026, stopped ~01:45): season24.py (Proper of the Season, Septuagesima - Pentecost octave). Nothing committed/pushed.
Worktree /tmp/wt-s3 (detached at F1b checkpoint 86fd5367). tools/office/b24/sancti24.py there = COPY of /tmp/wt-h2's, sha256 4251fc947fcfa7d2 (refreshed 23:06 UTC; outputs unchanged)
(refreshed 01:40; was f9642f51a32f1556; both give byte-identical output for my days). Not edited.
NEW FILE: tools/office/b24/season24.py (546 lines). Imports assemble24 + sancti24 helpers (P, add, cite, cap_add, hymn_add, v_add, cant_add,
oratio_add, opening, invitatory, lesson_text, bened9, memoria_add, mem, nlessons, pa_ants, restanza, group_psalms); changes neither (it only
appends its own reader's slips to A.SLIPS at import, as proper24 does).
Run (laptop or here): python3 tools/office/b24/season24.py DATE ... [--data]   -> unbuildable dates print "NOT BUILT: reason", rest built.

## RESULT (updated 17 Dec ~23:05 UTC)
GATE PASSED in /tmp/wt-s3 (--data; data == dry) for 9 days: 2027-02-26 (Feria VI hebd. II Quad.), 03-14 (Dominica in Passione),
03-15 (Feria II hebd. Passionis), 03-25 (Feria V in Cena Domini), 03-26 (Feria VI in Parasceve), 03-27 (Sabbato Sancto),
03-28 (Dominica Resurrectionis), 03-29 (Feria II infra Oct. Paschæ), 03-30 (Feria III infra Oct. Paschæ). office_page.py: 0 problems (72 pages).
 NOTE on the byte-identical test: the English index reads orig/ only, and write() creates a day's orig/ file AFTER the first --data build,
   so the first --data build of a new date differs (English) from later ones; compare the 2nd and 3rd builds (done: identical).
 - two rebuilds (second shuffled, PYTHONPATH=/tmp/h1/shuf B24_GLOB_SEED=7, dates in reverse order): day files byte-identical; questions.json
   and xcheck.json the same rows (row order follows the order of the dates given, as in assemble24.main).
 - orank_rules54.js: 0. office_page.py (port 8813): problems 0 (48 pages).
 - check54: errors left are all CHECKER issues, each with the page (PROPOSALS, checker not edited):
   * SAME-COLLECT Vespera (02-26, 03-15): p. 457 (pdf 535, image) "Orationes in singulis Feriis ad Laudes positæ dicantur ad Tertiam,
     Sextam et Nonam ... ad Vesperas autem dicantur propriæ per singulas Ferias notatæ" -> exclude Vespers on ferias Ash Wed - Cena Domini.
   * COMPL-PSALMS (Triduum): "dicuntur Psalmi de Dominica" (p. 558, pdf 636; p. 576, pdf 654 "dicant Psalmos de Dominica"; p. 591, pdf 669
     "Dicantur tres Psalmi de Dominica"); Good Friday + Ps 50 ("dicat Psalmum 50 Miserére mei Deus, pag. 570", p. 576, pdf 654).
   * ANT-REPEAT Compline (Triduum): the antiphon after the Nunc dimittis only, as printed ("deinde Ant. Christus factus est", p. 558; "Ant.
     Allelúia, allelúia, allelúia, allelúia" after "Canticum Nunc dimíttis, cum Glória Patri", p. 591); false positives on antiphons named
     inside rubrics ("subjungendo in fine Ant. Ne reminiscáris", "omittitur Ant. Salve Regína").
   * LESSON-END (question level): no Tu autem in the Triduum (pp. 539-540, pdf 617-618; p. 390, pdf 468).
   * PSALM-LABEL warn 03-14 (Ps 9 division heading, shared Psalter data, same on H2's Sundays).
   * Easter octave: MAT-HYMN/LAUDS-CAP/LAUDS-HYMN/VESP-CAP/VESP-HYMN: the book omits them ("Hac die, et per totam Hebdomadam ... nullus
     dicatur Hymnus", p. 592, pdf 670; "non dicatur Capitulum, neque Hymnus", p. 595, pdf 673). ANT-REPEAT: with no chapter after the psalms
     the checker's scan runs into the Hours' ending (Salve Regína, Pie Pater) and the Memoriae (Regína cæli), and counts "Ant. Angelus" in
     the rubric "Dicta post Psalmos Ant. Angelus" (pp. 601, 606). COMPL-PSALMS 03-29/30: "Idem modus dicendi Completorium servetur usque ad
     Sabbatum" (p. 599, pdf 677) = the Sunday's psalms ("Dicantur tres Psalmi de Dominica", p. 598) -> ENGINE fix too: completorium.psalms
     should be 'dom' in the Easter octave (engine gives 'feria').
 - Questions recorded (questions.json): Triduum antiphons printed only after the psalm (shown before too by the 16 Dec ruling); the Lauds
   "Christus factus est" rite shown as printed rubric lines; Prime preces as printed (standard).
 - Files to take: tools/office/b24/season24.py; data/office/2027/{02-26,03-14,03-15,03-25,03-26,03-27}.json; tools/office/b24/orig/2027/ the
   same 6 (new, the former files); dry/2027/ the same 6; questions.json / xcheck.json rows of those 6 dates (merge rows).
 - NOTE for integration: season24 imports proper24, whose import splits the Psalter's Monday Sext/None in psec24's shared SEC (proper24.py
   line 23) and appends its reader's slips to A.SLIPS; season24 is written to give the same output either way.
HELD: 2027-03-21 Palm Sunday builds, but its Memoria of St Benedict from sancti24.mem_list is WRONG: Martyr pieces (Lauds Ant. "Qui vult
  veníre post me", V. "Coróna áurea"; Vespers Ant. "Hic est vere Martyr ... sanguinem suum fudit", V. "Glória et honóre coronásti eum") for
  "S. BENEDICTI ABBATIS, Totum Duplex" (p. 1165, pdf 1241, prints only the Oratio). -> H2d. Days with a Saint's Memoria wait for H2d.
ALSO for H2d: sancti24.bvm_sun_v() (Sunday II Vespers, Our Lady) drops the R. "Ut digni efficiámur promissiónibus Christi" (printed in its
  own block, p. 45, pdf 123) and keeps "T. P. Allelúia" in the antiphon; bvm_sun() (Lauds) keeps "T P. Allelúia" in the antiphon. season24 has
  its own bvm_sun_vesp()/bvm_sun_laud() for this.
ENGINE (orank.js) vs BOOK: Easter Sunday-Tuesday Vespers: "Hoc triduo ... sequitur R. Christus resúrgens ... Deinde dicatur Ant. Regína cæli"
  (p. 598, pdf 676, image) = engine right for 03-28..03-30. From Wednesday the book: "Omittatur Memoria de B. Maria Virgine" (pdf 688, 691, 694);
  engine 03-31..04-02 gives no BVM: consistent. Lent Saturday I Vespers: engine gives "De B. Maria V."; the book gives the Sunday
  Memoria of Our Lady only in the Sunday's own Vespers: p. 398 (pdf 476) "fiat Memoria de B. Maria V. in ij Vesperis ut in Psalterio pag. 45";
  Psalter p. 45 (pdf 123), in the Sunday (II) Vespers; the Saturday (I) Vespers section (pp. 200-205, pdf 278-283) has no such rule; the
  Rubricæ generales none -> ENGINE FIX: no Memoria "De B. Maria V." at the Saturday Vespers before a Sunday (season24 will follow the book).

NOT BUILT in scope (2027-01-24..06-04, 66 dates):
 - Lent ferias with Vespers a capitulo of the next day's feast (02-18, 03-03, 03-05, 03-11, 03-16): need that feast's I Vespers from sancti24
   (H2d phase 2), plus the feria's Memoria at those Vespers (Ant. ad Magnificat, V., Vespers prayer: the pattern printed p. 459, pdf 537 for
   Ash week "fiet de ea Memoria per Ant. Thesaurizáte, V. Dirigátur, et Orationem Inclinántes se" + § XXXII.6) -- to confirm, not built.
 - Lent Saturdays 02-20, 02-27, 03-13: I Vespers of the Lent Sunday not built. QUESTION: engine puts a Memoria "De B. Maria V." at these
   I Vespers; the book seen gives it "in ij Vesperis" (p. 398, pdf 476) and in the Psalter's Sunday (II) Vespers (p. 45, pdf 123); no rule for
   I Vespers found. Saturday Lauds Memoria of Our Lady (Officium parvum, Lent form) and Saturday Compline (R. In pace) not built;
   02-27 also needs B. Villana's Memoria (H2d). 03-13 also Compline Ant. Média vita with its V. (p. 53, pdf 131) not built.
 - Wednesday Matins "de 2 loco" (p. 438, pdf 516) and the Lent-week Monday invitatory ("Quo dicto, sequitur in Psalmo") not built (no 2027 date
   needs them now).
 - Every other kind: no builder yet (Sundays of Septuagesima-Passiontide incl. Quinquagesima 02-07: all have Saints' Memoriae at Lauds/Vespers
   (H2d pieces) except Passion Sunday 03-14; Ash Wednesday; Holy Week; Easter octave; Paschaltide; Ascension; Pentecost; Trinity; Corpus
   Christi; Sacred Heart (not found in the Proper of Time headings pdf 500-1000; to look in the Proper of Saints/appendix)).
 - Engine oddity to check: Easter Sunday and its octave days give Vespers Memoriae "De Cruce" and "De B. Maria V." -- verify against the book.

## Pages read on the image (all appended to /tmp/pagequotes.md): pp. 457, 468, 469, 470, 486, 515, 517 (pdf 535, 546, 547, 548, 564, 593, 595);
Psalter pp. 53, 78, 81, 84 (pdf 131, 156, 159, 162).
Reader's slips fixed (image): p. 81 (pdf 159) "ságuinum" -> "sánguinum"; p. 486 (pdf 564) "protectionióne" -> "protectióne".
Kept as printed (image): Psalter short responsories without the asterisk, pdf 156 (Erue a frámea), 162 (Sépties in die; Declára; Príncipes).

## Proposed shared-code changes (not made)
1. psec24: Monday's None is not cut ("AD NONAM Hymnus" is read as Text, p. 82, pdf 159): SEC has no ('f2','non'); season24.hour_sec() splits
   ('f2','sext') at "AD NONAM" locally. assemble24.build_feria_advent / sancti24 use SEC[(f, hk)] and would KeyError on a Monday None.
2. sancti24.vespers(): no Preces slot; Lent ferias need Vespers Preces ("Et dicuntur Preces cum Oratione Feriæ", p. 88, pdf 166) -> season24
   renders feria Vespers itself.
3. assemble24.compline(): the R. br. "In manus" is one line with the V. inside (vr, not resp_lines) on every built day; layout only.
