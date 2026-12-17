# HANDOFF h2d: sancti24 (phase 1: disputed checker findings; phase 2: whole-year saints) — started 16 Dec 2026
Worktree /tmp/wt-h2 (base 0896e81b). Nothing committed/pushed. Owns tools/office/b24/sancti24.py only.
Baseline copies (before h2d): /tmp/h2d/base_data/, /tmp/h2d/base_dry/, /tmp/h2d/sancti24_start.py, questions_start.json, xcheck_start.json

## Phase 1 (in progress)
## Phase 1: DONE (16 Dec 2026)
Saved: /tmp/h2d/sancti24_phase1.py, questions_phase1.json, xcheck_phase1.json; outputs /tmp/h2d/p1_data/ (= data/office/2027/01-14..31), p1_dry/; hashes /tmp/h2d/p1_data.sha256.
Build 01-14..31 --data twice: byte-identical; data == dry. check54: errors left = the 5 disputed below (all builder-right); WARNs justified below.
Quotes read on the image are in /tmp/pagequotes.md (H2d lines).

### The 4 disputed findings: builder right, checker to change (Claude to review)
1. 01-21 MAT-PSALMS (Agnes, Duplex). § XII.4, p. [22] (pdf 42): "Quod si aliquod ex Festis prædictis proprias vel peculiariter assignatas
   habeat Antiphonas in Matutino, Laudibus aut Vesperis, eas cum suis Psalmis, et ad Matutinum etiam Versibus, retineat; in ceteris
   Horis Psalmi et Antiphonæ dicuntur de Feria occurrenti." p. 1027 (pdf 1103): "Ant. Discéde a me pábulum mortis ... Psalmus Dómine
   Dóminus noster, cum ceteris de Communi unius Virginis et Martyris, pag. 100* et sequentibus." Built 8 18 23 / 44 45 86 / 95 96 97 =
   the Common pp. 100*-106* (text pdf 2000-2006). PROPOSED CHECKER: MAT-PSALMS: when the Proper gives the feast its own Matins
   antiphons (§ XII.4), want the psalms it names with them (here the Common's), not the feria's.
2. 01-23 Compline INCIPIT. p. 431 (pdf 509), after the Saturday Vespers before Septuagesima: "Benedicámus Dómino, allelúia, allelúia.
   R. Deo grátias, allelúia, allelúia. ¶ Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum: sed in princípio Horarum, post V.
   Deus in adjutórium..., Glória Patri..., Sicut erat..., pro Allelúia dicatur: Laus tibi Dómine Rex ætérnæ glóriæ." Compline follows
   those Vespers -> "Laus tibi". PROPOSED CHECKER: INCIPIT: on the Saturday before Septuagesima only the Hours up to Vespers keep
   Allelúia; Compline takes "Laus tibi" (p. 431).
3. 01-24, 01-31 INVIT-VENITE. p. 431 (pdf 509, crop at 300 dpi): "Psalmus 94 / Venite exsultémus Dómino: jubilémus Deo salutári
   nostro." "Venite" printed WITHOUT accent (only this page; pdf 77, 78 and 18 others print "Veníte"). The psalm IS there. Kept as
   printed + new question to Joseph (questions.json, 01-24/01-31 Matutinum "Invitatorium": correct to "Veníte" from p. 2, pdf 78?).
   PROPOSED CHECKER: INVIT-VENITE require /Ven[ií]te,? exsultémus Dómino/ (the rule p. 389 is about the psalm being said).
4. 01-26 SAME-COLLECT (feria III post Septuag.; Vespers of S. John Chrysostom, Duplex by the label, pdf 1131). § VI.2, p. [19] (pdf 39):
   "Dicenda item est eadem dominicalis Oratio ad singulas prædictas Horas in singulis ejusdem hebdomadæ Feriis usque ad Sabbati sequentis
   Vesperas exclusive, cum de Tempore agitur"; § XVIII.1, p. [26] (pdf 46): "Festum Duplex, nisi a nobiliore Festo præcedenti (juxta
   § XXVIII, n. 1) impediatur, incipiet a Capitulo." (§ XVII semiduplex and § XVI simplex the same). PROPOSED CHECKER: SAME-COLLECT:
   skip Vespers when they are of the following feast (a Capitulo).

### Builder fixes made in phase 1 (sancti24.py only)
- ut_supra(): "R. vij. In circúitu ut supra." etc. (Commune plurimorum Martyrum, alt. Gospel, p. 73*, pdf 1973) -> the responsory of
  that number printed in full in the Common's III Nocturn (pp. 66*-67*, pdf 1966-1967; cue must match its first words, else stop).
  01-20 R. vij-ix now whole (R. ix has its Glória) -> UT-SUPRA and NOCT-GLORIA gone.
- en_final(): over every row of a sancti24 day (shared rows too), an English line with a Latin accent/ligature or identical to its
  Latin line -> "English in preparation" (<r> label kept). Exempt: <h> headings (site labels), Allelúia/Amen-only lines, bare
  references ("Cap. 5", "Eccli. 45", "I Tim. I": Joseph's open question). Idempotent with wt-h1's new english(). EN-LATIN 124 -> 0.
  Only English lines changed (317 lines over 18 days) + 01-20 R. vij-ix (Latin).
- Question added (01-24, 01-31): "Venite" unaccented on p. 431.

### WARNs left, justified (none from sancti24 code)
- DOUBLED-WORD (18): p. 51 (pdf 129) prints "et requiescámus in in pace" (seen); shared assemble24.compline; open question to Joseph.
- PRETIOSA-GOSPEL (15): p. 21 (pdf 99): "¶ Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non
  habuerint, dicant: Secúndum Joánnem. Cap 1 In princípio erat Verbum ..." (seen); lead's 17 Dec choice; open question to Joseph (NOW § 5).
- PSALM-LABEL (5): p. 8 (pdf 84) heads Ps 9 "Exsúrge, Dómine Deus" "Psalmus" with no number; p. 195 (pdf 273) prints "Psalmus 101,"
  with no numeral (both seen). Heading is shared (assemble24.psalm_rows / psalter24.heading), not sancti24.

## Phase 2 (in progress) — label-driven saints
Code: end of sancti24.py, section "the whole year: feasts set up from the labelled Proper of the Saints": lix/label_of/unit_blocks
(position-aware: pdf 1139 reading order puts a full-width "Die N" heading between the columns), com_refs/fam_of_title, names_of
(RUL_N: 2nd -us/-ius, 1st -a, 3rd -es only; every printed form must share one accented stem; else not handled), iii_of (III Nocturn
Homily located in the named Common by its Gospel incipit), auto()/_auto() -> F (Office from the Common, § XII.6) or BIG (own antiphons /
TD I-II class) entries (alias key+'@auto' when a January table already holds the key), auto_day, auto_mem (Memoriae), in_jan
(17 Dec-31 Jan never auto). Hooks: DAY0, builds(), vesp_of, vespers_spec, tempora_I (+WEEKF Sexagesima/Quinquagesima weeks,
sun_resps), sec_hour (Monday None split off Sext, pdf 159), resolve (cue to a cue -> Common), common3_unit (C3RNG fallback).
Dry runs write questions.json/xcheck.json: restore from /tmp/h2d/q_keep.json, x_keep.json after each Feb run.

## Phase 2: STOPPED at the 3-hour mark (16 Dec 2026, ~23:40). State: works, verified, partial coverage.
Saved: /tmp/h2d/sancti24_phase2.py (= worktree file now). Tools: /tmp/h2d/tools/monthrun.py (dry-build + check54 a month, per class;
restores questions/xcheck), /tmp/h2d/ddiff.py (line diff of day files), inv.py.
- January 14-31 after phase 2: data/office byte-identical to phase 1 (sha256 list /tmp/h2d/p1_data.sha256), questions.json and
  xcheck.json identical to phase 1.
- February 2027 dry (two runs byte-identical; results /tmp/h2d/feb_run1.txt):
  D: 7 days -> 02-08 John of Matha CLEAN (WARNs only: DOUBLED-WORD p. 51, PRETIOSA-GOSPEL p. 21); 02-05 Agatha FAILING only on
  MAT-PSALMS = same § XII.4 case as Agnes (p. 1073, pdf 1149: "Psalmi de Communi unius Virginis, pag. 100* et sequentibus", seen)
  + Memoria SS. Vedasti et Amandi missing (plural Confessors' Common not set up); 02-09 Cyril INCOMPLETE (Memoria S. Scholasticæ:
  Virgin non Martyr Common not set up for Memoriae); 02-01 Ignatius not handled (its Vespers are I Vespers of the Purification);
  02-12, 02-15, 02-23 not handled (Lent).
  TD2 3 (02-02 Purification: "In Festis B. M. V." Common not set up; 02-13, 02-24 Lent). TD 3 (02-04 Translation of St Catherine:
  label 04-30 is not its entry; 02-11, 02-22 Lent). SD 4 (all Lent). 3L 1 (02-03 Blaise: three-lesson feasts not set up).
- Whole year, set-up stage only (auto(), no build): D 20/63, SD 12/46, TD2 3/34, TD 0/18, TD1 0/23, S 0/12, 3L 0/8. Being set
  up does NOT mean built: F-path feasts without their own I Nocturn need the Scripture of the occurring feria (tempora_I knows only
  Septuagesima/Sexagesima/Quinquagesima weeks), and every day needs its next day's Vespers and its Memoriae.
- Worktree side effects: new dry files tools/office/b24/dry/2027/02-05, 02-08, 02-09.json (test output, do not push).

## Not done / next (phase 2)
1. Lent feasts (23 days): commemoration of the feria + "In Quadragesima Homilia Feriæ cum suis RR." (e.g. p. 1081, pdf 1157).
2. Scripture of the occurring feria for every other week (Proper of the Time labels_1924_tempora) -> tempora_I.
3. Commons not set up: In Festis B. M. V. (p. 1*), plural Confessors, Abbots as own family, VNM/NVM for Memoriae and the F path,
   PM/MNP in the BIG path; Offices of three lessons (§ XV, p. [25]) and Simplex (§ XVI); TD without own antiphons (§ XII.4 + § XIX.1).
4. Names stopped on purpose: "María/Mariæ" accent variants (5), 3rd declension without printed nominative, mixed "Joannes/Joánnes".
5. Translation feasts (tfeast S0430) and other entries the label does not match (03-25 Annunciation label vs 04-06 transfer).
6. Book pages for pdf 1142-1900 come from the machine-read running head (book_rh, offset 60-90); verify a sample by eye.

## Phase 3 (from 22:40 UTC; deadline 01:00 UTC)
- DONE (Lead's ruling): "Venite" -> "Veníte" on 01-24/01-31 (and wherever p. 431's Psalm 94 is used: sunday_office inv_rows), note
  "(the book's misprint corrected: ... p. 431 (pdf 509) ...; the right form on p. 2 (pdf 78): "Veníte exsultémus Dómino: Jubilémus
  Deo salutári nostro")" (p. 2 read on the image). The question removed (questions.json 83 -> 81 rows). Only 01-24 and 01-31
  changed (1 Latin line + cite each; xcheck rows of those 2 dates). NEW January baseline: /tmp/h2d/p1v_data/ + p1v_data.sha256,
  questions_p1v.json, xcheck_p1v.json. Copy: /tmp/h2d/sancti24_phase3.py.
- F1b's tempora24 locator (c64106b9) copied to /tmp/h2d/ext/tempora24.py (outside the worktree) for testing.
- Scan of Mar-Dec on a frozen copy (/tmp/h2d/scanrepo, results /tmp/h2d/scan0/m*.txt).
- Stable point (sancti24_phase3.py, January = p1v baseline): + Trinity-season Scripture via F1b's locator (tempora_I branch; T24()/loc_of();
  needs F1b's stream24+tempora24, absent in wt-h2 -> those days stop there until integration; tested in /tmp/h2d/devrepo*, copies with
  F1b's two files); Commons matched on plain text and by page (COMPP; AP 28*-41*); Apostles/Evangelists (AP; no names: the AP Common
  prints no "N."); VNM in FAM; ABB -> CP + its own III Nocturn (pp. 97*-98*); own III Nocturn ('own'); CP Common to its "Aliud
  Evangelium" (p. 87*); nocturn V. with its R. in a separate block (v_with_r); names optional unless an "N." is left (NRX check in
  auto_day); Simplex through the Common path (no I-Vespers responsory: § XVII "præterquam quod in primis Vesperis post Capitulum
  dicendum est Responsorium"; § XVI.1 read on the image); stop in Advent and Paschaltide; AUTO cache per (key, date).
- Stable point 2 (sancti24_phase3.py; January = p1v baseline, checked by hash): + MNP/DOC/NVM/PM Commons for feasts with own parts
  (FAMU/FAMLABEL/BFAM; "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita" p. 53*; "Omnia fiant ut in Communi unius
  Confessoris Pontificis ... præter hic notata" p. 88*), title-less feasts take the one Common their entry names, page-less "de
  Communi unius Confessoris" resolved by the title's quality, fam_of_title on whole words (MARTINI is no Martyr); feasts of three
  lessons: auto3/three_office/matins3 (§ XII.7 p. [23], § XV.1-2 p. [25], the Commons' "IN FESTO TRIUM LECTIONUM" pp. 87*, 52*-53*,
  71*: their Invitatory; 9 feria psalms + V. of the III Nocturn; Lectio I-II + RR of the feria; III of the feast + R. iij/vj/ix of
  the Common by weekday; no Te Deum; Lauds I place of the feria; Pretiosa: the Rule, p. 395 "Ceteris vero diebus legendum est de
  Regula" + shared pretiosa_regula) -- only per annum, Vespers 'next', Commons CP/MP/PM; NOT yet exercised on a real day (2027 has
  none whose dependencies are met); I Vespers of a 3-lesson feast stop (§ III not read).
- Book misprint for the lead: p. ? (pdf 1654), 9 Sept: "Omnia ut in Communi unius Martyris, pag. 33* pro Festis trium Lectionum"
  (seen on the image; p. 33* is the Apostles' Common; Blaise, pdf 1146, has "p. 53*"). Left unresolved (day stops).
- SAFETY FIX (23:15 UTC): the Purification (02-02) had been set up from the Commune unius Virginis (title "...BEATÆ MARIÆ VIRGINIS"
  read as a Virgin; its page-less "Psalmi de Communi unius Virginis" resolved) and 02-01's Vespers took it. Now: is_bvm(title) or the
  rubric "in Festis B. M. V." anywhere -> not handled; the title's quality must agree with the Commons the entry names (GRP); a title
  with no Saint's quality (feasts of the Lord, Angels, Cross ...) -> not handled. Any earlier scan result for such days is void.
