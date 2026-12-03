# 1954 Office helper — state (started 2026-12-03)

Scope: data/office/ (1954), tools/office/, js/office.js (1909 helper told in tools/handoff/state/office.md before any change
that touches 1909). NOT: tools/b09, data/office1909, Mass files, js/shell.js, js/pages.js, shell.css, booklet/holyweek. Do NOT push.
Browser/tesseract only under `flock /tmp/browser.lock`. Server: `bash /tmp/srv.sh` (port 8765).

## What is there now
- data/office/YYYY/MM-DD.json (2026-11-01 … 2027-12-31): Divinum Officium "Ordo Praedicatorum - 1962" engine output, parsed by
  tools/office/parse.py + compact.py (rows of [la, en] block ids; 'p' = priest variants, by row index 'i' or whole 'all'),
  then patched by tools/office/fix_missing.py and compline49.py. The DO engine (/home/claude/src/do) is NOT on disk any more:
  every fix is a post-processor over data/office (idempotent), not a rebuild.
- js/office.js applies runtime seasonal transforms (Te lucis doxologies/tunes, Lent responsory, BVM Compline, Christmas/Easter/
  Triduum Compline, Prime/Compline preces). Ranks come from the 1962 title ("~ III. classis").
- Rank engine for the Mass: js/mrank.js (Ordo O.P. 1944 + Brev. S.O.P. 1924 Rubricae generales § II, VII, XXI, XXVIII-XXX);
  its `_office(d)` already computes the Office of the day (pre-1955 precedence, transfers, resumed Sundays, BVM Saturday).

## What is wrong (tools/check/office.py --rite 1954, 2026-12-03)
1. 164 "missing" = empty rows ['', ''] (DO's omitted Domine labia / Deus in adjutorium on All Souls, Triduum, Easter week).
2. 98 "N." : (a) the Lauds opening versicle "Ora pro nobis, beáte N." on 23 saints' days; (b) Common prayers with N. used for
   saints who have their own Collect in the Missale O.P. 1939 (wrong prayers: e.g. St Catherine of Siena, Agnes of Montepulciano,
   Imelda, Catherine de' Ricci get "Virgo et Martyr"; St Dominic's Translation and Vincent Ferrer get "Confessor atque Pontifex");
   (c) Common lessons with N. (05-24, 09-20); (d) the Pope's name (04-25 Litany prayers) and the Anniversary prayers (07-06).
3. 419 "stray": psalm headings with half-verse letters "Psalmus 44(2a-10b)"; DO macros "$Tu autem" (11-06), "1 Reg7:1-2"
   (06-05), unresolved refs: "Tempora/Quadp3-3:1-4 is missing!" (Ash Wednesday Gospel), "Sancti/01-21:Ant Vespera 3 is
   missing!" (St Agnes), "Alleluia Simplex is missing!" (Transfiguration), "Sancti/01-06:Ant Laudes." (I Vespers Epiphany, garbled
   psalms), typo "promissióibus".
4. The whole calendar is 1962 (classes I-IV, 1962 feasts/commemorations); TODO 12 replaces it with the pre-1955 ranks.

## Order of work
1. tools/office/fix54.py (post-processor, idempotent): drop empty rows (reindex 'p'); strip verse letters in psalm headings;
   names for N. in versicles/lessons; the M39 Collect (data/orations.js, page cited) in place of a Common prayer with N.;
   DO leftovers. Rerun the check. Report to main.
2. TODO 12 rubric engine: js/orank.js (Office) built on mrank.js `_office` (one calendar), adding the Breviary-only rules
   (Te lucis, Compline psalms, preces, Rosary Sunday, commemorations at Lauds/Vespers, Vespers concurrence) with each rule's
   Brev. 1924 § and page. Needs the Breviarium S.O.P. 1924 text (Drive "346_Breviarium…zip") for page numbers.
3. TODO 13-17 in order.

## Done
- STEP 1 (2026-12-03): tools/office/fix54.py (idempotent post-processor; run after compact/fix_missing/compline49). Check
  1954 now: empty 0, missing 0, stray 0, N 1 (04-25 'Pontífici nostro N.': left for js/names.js at runtime, see Questions).
  * 164 empty rows dropped (p.i re-indexed; verified: the Hours' row sequences, both with and without priest, are unchanged).
  * psalm headings without half-verse letters (16 common blocks + day copies).
  * Lauds versicle 'Ora pro nobis, beáte N.' -> the vocative on 25 dates (1909 Breviary forms 'beate Pater Dominice',
    'beate Petre', 'beata Agnes'; others from the M39 Collect's spelling).
  * 58 wrong Common prayers -> the M39 Collect of the saint (S0115 p.353, S0118 suppl. p.1, S0213 p.382, S0215 p.390,
    S0217b p.385, S0307 p.390, S0320b p.399, S0405 p.408, S0420 p.414, S0429 p.421, S0430 p.423, S0505 p.432, S0510 p.439,
    S0513b p.442, S0524 pp.64*-66*, S0529b p.454, S1201b p.324, S1220 p.338; S0710 from orations.js = DO, no M39 page),
    commemorations from data/memoriae.js (Vedast & Amand, Albinus), English = St Dominic Missal 1959 as on the Mass page.
  * 07-06 Anniversary: one prayer (M39 pp.116*-118*, pro pluribus) instead of DO's whole list; Latin heading fixed.
  * Ash Wednesday Matins lesson 1: Gospel opening Matt 6:16-21 (M39) for the lost DO reference; St Agnes / Transfiguration
    unresolved references removed; '$Tu autem', '1 Reg7', 'promissióibus' fixed; Common lessons 05-24, 09-20 named.
  * tools/office/test_page.py (browser test, 14 days x 8 Hours x 2 sizes, chant on/off): 0 failures.

- STEP 2a (TODO 12, engine) 2026-12-03:
  * Source on disk again: Breviarium S.O.P. 1924 (Theissling) from Drive (public link works with curl:
    https://drive.usercontent.google.com/download?id=1j9UO6JWPRg1WcZAhymvwDjDp3tUwqGPT&export=download&confirm=t)
    -> /home/claude/dl/brev346/x/breviarium_theissling_1924_popr.djvu (1097 djvu pages = 2 printed pages each);
    per-page text /tmp/b24p/NNNN.txt (`djvutxt --page=N`). Rubricae generales (djvu 18-39 = pp. [14]-[57]) saved in the repo:
    tools/office/b24/rubricae_generales.txt (OCR, unchecked; printed page = 2*(djvu-20)+18, +1 after the inner page marker).
    Completorium 1949 (C49) scan: /home/claude/dl/c49/c49.pdf (pdf page 13 = pp. 10-11; no text layer).
  * js/orank.js (new): OPOfficeRank(KAL39, OPMissalRank).day(date) on top of mrank.js `day().office`/`_office` (one calendar;
    DIFF block in the file says where the Office departs from the Missal engine). Gives: title, pre-1955 rank and class,
    lessons, Lauds commemorations in § XXXIII order with § XXXII limits, Vespers (of the day / of the following, integral or
    a capitulo, commemorations; § XXXI incl. tie-breakers of § XXVIII.1, Christmas octave § XXXI.11, Triduum, All Souls,
    Sundays in privileged octaves without I Vespers), preces at every Hour (§ XLII), Compline psalms Dom./fer./proper
    (§ XII.3, 6 + Ordo 1944 for octaves; Compline follows the Office of Vespers; Saturday after Sunday I Vespers = Sabb.),
    Te lucis tune by rank (C49 pp. 13-18), Te Deum (§ XV-XXVI; Sundays: Psalterium p. 9), Athanasian Creed (§ XXXIX.1).
    Each rule cites § and page in a comment.
  * Test against the Ordo O.P. 1944: tools/office/compare_ordo44.py (+ tools/office/orank_dump.js): Vespers 302/314,
    Compline psalms 115/119, preces at Prime 43/45. The remaining differences are Polish feasts of that Ordo (Hyacinth,
    Stanislaus, Bronislava, Chocim thanksgiving, Our Lady of Czestochowa ...), the 1943 Margaret supplement the Ordo lacks,
    and 4 Saturday Compline lines (Question 2).
  * js/office.js (1954 only, 1909 paths untouched): engine instance `ork()`; header shows the pre-1955 rank; when the day's
    text keeps another Office than 1954, a note above the Hour says which Office 1954 has (class o-note o-1954); preces at
    Prime/Compline, the Te lucis tune and the Lent responsory's feast/feria test now from the engine. office.html: script tags
    data/kalendar39.js, js/mrank.js, js/orank.js before js/office.js (ids unchanged). sw.js SHELL needs 'js/orank.js' (main).
  * tools/office/diff54.py -> tools/office/diff54.json: 162 days of the data keep another Office than 1954 (55 Dominican
    Semiduplex blesseds dropped in 1962, 38 days of suppressed octaves, BVM Saturdays, moved feasts: Rosary on the 1st Sunday
    of October, St Thomas 8 Mar. 2027, Margaret 19 Jan., Annunciation 6 Apr. 2027, St Vincent, Cathedra Romana 18 Jan. ...).

- STEP 2b, groundwork (2026-12-03, while main pushed; no writes to data/office, js/office.js, office.html):
  * tools/office/dosrc.py: reader for Divinum Officium source files (sections, '@' inheritance, s/// refs).
  * The whole 1924 Breviary text layer in the repo: tools/office/b24/text.txt.gz ('=== djvu N' markers; OCR, unchecked)
    and tools/office/b24/pages.tsv (djvu page -> printed page and running head: Psalter djvu 39-~200, Proprium de Tempore
    to ~djvu 500, Proprium Sanctorum ~500-~950, Commune pp. 1*-... ~950-1097). Restore per-page files:
    zcat tools/office/b24/text.txt.gz | awk '/^=== djvu /{f=sprintf("/tmp/b24p/%04d.txt",$3);next}{print > f}'
  * KEY FINDING: the 1962-based texts are not the 1924/1954 Dominican texts even where the feast is the same. Example: the
    Rosary. DO (data 2027/10-07) has the hymn "Te gestientem gaudiis", psalms 109... with "Laetare Virgo Mater". The 1924
    Breviary (djvu 861, p. 1645) has at I Vespers the antiphon "Haec est Regina Virginum" over Laudate pueri etc. (p. 28*),
    the Responsory "Sumite Psalterium" after the chapter, and the hymn "Caelestis aulae Nuntius". St Francis (djvu 874,
    p. 1675): DO's I Vespers antiphon has OCR-type slips ("Pater Franciscæ", "requiêvit", "incrêscunt") that the 1924 page
    does not have. So moving DO's 1962 Offices onto their 1954 days (the plan above) would put 1962 texts on 1954 days. I
    STOPPED before building that and ask Joseph (Question 4).

## Doing (3 Dec, after Joseph's 09:59/10:58 rulings: rebuild from the 1924 Breviary)
- TASK 1 (the 162 days of tools/office/diff54.json), started 3 Dec ~13:00.
  * Rule found (Brev. 1924 § XII.6, p. [22]-[23]): on Semiduplex/Duplex/Totum Duplex communis feasts the psalms with their
    antiphons and Matins versicles, and the I-Nocturn lessons with responsories, are of the occurring FERIA; the feast gives
    invitatory, hymns, II/III-Nocturn lessons and responsories, chapters, Bened./Magn. antiphons, Hours' chapters and short
    responsories, prayer. (So the DO 1962 ferial rows can serve for the psalter parts, re-grouped into 3 nocturns.)
  * Eye-check tools: tools/office/b24/draft.py (OCR -> joined paragraphs, --acc accents from the site's data via accent.py),
    /home/claude/b24tools/crop.py DJVU x0,y0,x1,y1(%) WIDTH (page crops; 1000 px per printed page is legible).
  * Eye-checked so far: tools/office/b24/fix/commune_conf.json (Commune Conf. Pont. pp. 75*-87*, non Pont. homily pp. 93*-94*,
    Abbatis pp. 97*-99*; N. -> {voc}/{gen}/{dat} placeholders), fix/sancti_11.json (B. Simon 3 Nov., pp. 1750-1752).
  * NO 1924 text layer for djvu 1017-1096 (Office B.M.V. in Sabbato from p. 136*, Office of the Dead, ...): needs OCR.
  * tools/office/b24/build54.py (assembler, idempotent: DO originals kept in tools/office/b24/orig/): for SD/D/TD/S
    Sanctorale feasts outside Paschaltide whose key has a fix entry: Matins (ferial psalms in 3 nocturns + Psalter versicles
    + 1924 benedictions; lessons by lessons9(): I Noct. = proper / Scripture of the DO feria / Common on homily ferias,
    II Noct. proper, III Noct. = ferial homily (§ VIII.1) / transferred Sunday homily (§ VII.2-3) / Common or proper),
    Lauds (ante-Laudes versicle, ferial psalms, Common chapter-hymn-V, Benedictus, prayer + commemorations), Prime (ferial,
    Martyrology of the date), Terce-None (Common chapters, short responsories), II Vespers when the day's own, I Vespers
    a capitulo on the eve (first_vespers), Compline kept. Commemorations (with_comms): mem:/oct: fix entries, a feast's own
    Office, Advent/Lent feria from the DO feria (unchecked); others "in præparatione". Priest variants for prayer/conclusion.
    Day JSON gets 'k' (page cites) and 'src':'b24'. Run: python3 tools/office/b24/build54.py [--only DATES] (no args = all).
  * Feria psalter rows come from a DO 'per annum' ferial reference day of the same weekday (§ XII.6: ants 'ut per Annum',
    Lauds 'de I Loco').
  * fix files: commune_conf.json (conf_pont, conf, abb, conf_lumbi, conf_pont_homo), psalter.json (benedictiones; Matins
    versicles per weekday), sancti_11.json (S1103b, S1114b, S1126b, oct:S1101, mem:Britius), sancti_12.json (S1201b,
    S1216b), sancti_01.json (S0116b + mem:Marcellus (needs Commune mart_pont)).
  * Built (report sent to main 3 Dec): 25 days - 2026-11-03/14/26, 12-01/16; 2027-01-16, 02-15/16/17/19/25, 03-01/02/04/06/
    10/20, 06-10/12/22, 07-07, 11-03/26, 12-01/16 (+ 9 eves, 'vsrc':'b24'). fix files now also sancti_02/03/06/07.json.
    Tools: /home/claude/b24tools/{crop.py,fcrop.py,stack.py,where.py,prop.sh} (outside the repo; where.py DJVU REGEX gives
    side/height of lines).
  * Browser test (test_page.py) on 11-02/03/14/26: 0 failures. office.py --rite 1954: only the old Pope 'N.' error.
  * Second batch (after the first report): S0713b, S0717b, S0724b, S0728b, S0730b (July); S0811b, S0818b, S0823b (Aug.);
    S0906b_2, S0923b, S0928b (Sept.); S1010b, S1011b, S1021b, S1023b, S1026b (Oct.). Commons added: abb_designavit (p. 97*).
    memoriae read: Christina, Abdon & Sennen, Agapitus, Mark Pope, Sergius & co., Ursula (full), Basilides & co.
    -> 41 days rebuilt in all (+ eves). Every Confessor blessed outside Paschaltide in diff54 is done.
  * Rules added in build54.py: a vigil's homily is dropped on 9-lesson Offices (§ XXXVII.2, p. [46]); per-lesson heading
    'headN' for proper lessons (e.g. Ceslaus I Noct. from 1 Cor.); Paschal '*' division marks removed outside Paschaltide.
  * Still "in præparatione": commemorations whose Common is not yet read (martyrs, virgins: mart, mm, virg_mart, mart_pont),
    octave memoriae other than All Saints (St Dominic's, Rosary ...), vigil memoriae; I-Nocturn Scripture on days whose DO
    data is not a feria (6 days, e.g. 2026-11-14 BVM Saturday in DO).

  * Third chunk (after main's v314 push): Commons virg_mart + virg (fix/commune_virg.json, pp. 99*-115*, eye-read; the
    Virgin-Martyr homily and I-Noct. lessons not yet transcribed); blesseds S1116b Lucy of Narni (1924: 15 Nov.), S0723b Joan of
    Orvieto, S0503b Emily Bicchieri, S0904b Catherine of Racconigi, S1013b Magdalen Panattieri, S1030b Benvenuta; mem: Marcellus
    (4 Sept.) prayer. 48 days rebuilt in all. Joseph wants ONE BIG PUSH at the end: keep the file list below current.
  * office.py 'N' error on 2027-04-25 is a static-check false positive: js/names.js fills 'Pontifici nostro N.' at runtime (v298).
  * prep_lesson on 8 days (2026-11-14, 2027-06-12, 07-24, 08-09, 09-04, 10-07, 10-23, 10-30): the DO day there is not a feria,
    so the Scripture of the day is missing -> read it from the 1924 Proprium de Tempore.

## RESUME HERE (helper 3, wound down 3 Dec ~15:00 on Joseph's word)
Done in this chunk (all tested: office.py --rite 1954 = only the known 04-25 'N.' false positive; test_page.py on 2026-12-23,
2027-12-23, 8 Hours x 390x844/1300x900: 0 failures):
- Commune unius nec Virginis nec Martyris, pp. 119*-125* (djvu 1010-1013), read by eye: fix/commune_virg.json key 'nec'
  (whole Office incl. I-III Nocturn lessons, responsories, Hours; p. 120* misprint 'Qæsívit' kept as printed).
- B. Margaret of Savoy (S1127b, 23 Dec., pp. 1008-1010, djvu 542-543): fix/sancti_12.json; built 2026-12-23 and 2027-12-23
  (proper I and II Nocturn lessons, III Nocturn = Common p. 123*, Advent feria commemorated).
- Eye-read but NOT wired (keys starting '_' are skipped by the builder):
  * fix/sancti_01.json '_pending:S0102b' B. Stephana (2 Jan., pp. 332-333): every text read (I Noct. Romans 9 with
    Christmastide responsories, II Noct., the 4 Lauds memoriae of 2 Jan.). To build it, build54.py needs: (a) a per-feast
    'mem' lookup in comm_of() by engine title (texts in the entry), and conclusion() must accept 'Per Christum.' and
    ', qui tecum vivit.'; (b) 'rr_alleluia': Terce/Sext/None short responsories in the double-Alleluia form printed p. 359
    ('R. A b, * Allelúia, allelúia. A. V. v. Allelúia. Glória. A.'); (c) the Christmastide doxology 'Glória tibi Dómine, /
    Qui natus es de Vírgine, / Cum Patre et Sancto Spíritu, / In sempitérna sæcula.' on every hymn of that metre to the
    Epiphany exclusive (rubric p. 253, djvu 166 R) — also the Lauds hymn Jesu corona virginum and the ferial Prime-None
    hymns taken from the reference day; (d) Prime ℟. Jesu Christe with ℣. 'Qui natus es de Vírgine María' to the Epiphany
    exclusive (p. 268, djvu 173 R). Then rename the key to S0102b and build 2027-01-02.
  * fix/sancti_06.json '_pending:S0609b' BB. Diana, Cecilia and Amata (9 Jun.): p. 1327 read (I Vespers V. and Magnificat,
    prayer, ante Laudes / II Vespers V.); the scan LACKS pp. 1328-1329 (rest of lessons iv-vi). Question 6.
- Not started: the Virgin-Martyr homily and I-Nocturn lessons (pp. 100*-108*, djvu 1000-1005).
Then continue with NEXT below (Martyr Commons pp. 42*-79* with Peter of Ruffia 7 Nov., Paschaltide ...).
Finding: DO's Prime has '℣. Exsúrge, Christe, ádjuva nos'; the 1924 Psalter p. 22 (djvu 55) prints 'V. Exsurge Domine
adjuva nos' — a site-wide 1954 Prime difference (not changed).
Eye-check helper added: /home/claude/b24tools/cols.sh (column crops). A whole printed page at 1000 px wide
(crop.py DJVU 18,7,52,95 1000 / 52,7,88,95 1000) is legible and cheaper than column crops.

## FILES FOR THE BIG PUSH (changed since v314; keep current — final list, 3 Dec ~15:00)
- tools/office/b24/build54.py
- tools/office/b24/fix/{commune_virg.json (new; now also 'nec' = Commune nec Virginis nec Martyris), sancti_01.json,
  sancti_06.json, sancti_07.json, sancti_08.json, sancti_09.json, sancti_10.json, sancti_11.json, sancti_12.json}
- tools/office/b24/orig/** (new originals, incl. 2026/12-23.json, 2027/12-23.json)
- data/office/**: every day `git status --short data/office` lists (57 day files at 3 Dec ~14:30, + 2026-12-23, 2027-12-23)
- tools/handoff/state/office1954.md

## NEXT (in order)
1. Commons: Unius Martyris (pp. 54*-), plurimorum Martyrum (pp. 62*-75*), Virginis Martyris (p. 102*-), Virginis non
   Martyris (pp. 112*-114*), nec Virginis nec Martyris (p. 118*-123*); then their blesseds in diff54: S1107b Peter of
   Ruffia, S1116b Lucy of Narni, S1127b Margaret of Savoy, S0102b Stephana, S0409b/S0410b/S0422b (Paschaltide), S0413b,
   S0417b, S0427b, S0512b, S0609b, S0723b, S0503b Emily Bicchieri, S0904b, S1013b, S1030b.
2. Paschaltide (§ XII.10, p. [24]): one nocturn, 3 psalms; build54.py has no TP path yet (skips season 'pasc').
3. Octave memoriae (St Dominic's octave memoria texts p. ~1490, Rosary octave ...), vigil memoriae.
4. BVM Saturday Office (djvu 1016-1096 have NO text layer: tesseract lat-best in small batches under the lock).
5. Octave days / days within octaves (INOCT/OCTD in diff54), moved feasts (TD1/TD2), then Task 2 (replace 1962 texts).

## Next
- If Joseph agrees: a tools/b24 pipeline like tools/b09 (1909): extract each Office of the 1924 Breviary (Proprium de
  Tempore, Sanctorum, Commune, Psalter) from the text layer, eye-check against the page (djvu page images:
  `ddjvu -format=pnm -page=N file.djvu out.pnm`), apply the supplements 1924-1954 (new feasts in data/kalendar39.js: their
  Offices from the Missal's Collect + the Common the Kalendarium names, until a later Breviary is found), and generate
  data/office/YYYY/MM-DD.json from js/orank.js day by day (same format as now, so office.js needs no change).
- Ferial preces at Lauds, Vespers, little Hours (§ XLII.1) from the 1924 Psalter.
- TODO 13-17.

## Questions for Joseph
1. I Vespers of the Epiphany (5 Jan.): the data has psalms 112, 116, 145, 146, 147 with one antiphon and an unresolved
   'Sancti/01-06:Ant Laudes.'; fix_missing.py cites AM 1933 pp. 367-370 for psalms 109-112, 116 under the five Lauds
   antiphons. I need those AM 1933 pages (Drive) to rebuild it; left as is meanwhile.

2. Saturday Compline: the Ordo 1944 prints "Compl. Dom." on some Saturdays (22 Jan. St Vincent, 13 May B. Imelda,
   22 Jul. St Mary Magdalen, 18 Nov.) and "Compl. Sabb." on others (19 Feb., 20 May, 19 Aug., 25 Nov. St Catherine, 9 Dec.).
   The engine gives Saturday's psalms after the I Vespers of a Sunday. Which is right, or what decides it?
3. Compline within octaves: the Ordo 1944 has the psalms of the feria within the octaves of the Ascension, the Sacred Heart,
   SS. Peter and Paul, and Sunday's within Christmas, the Epiphany and Our Lady's octaves; § XII.3 speaks of "integrae
   Octavae Domini". The engine follows the Ordo (the Ascension and the Sacred Heart: feria). Confirm?

4. The 1954 Office on the site is built from Divinum Officium's 1962 Dominican data. Its texts differ from the Dominican
   Breviary of the 1950s even on unchanged feasts. Example: the Rosary has the 1962 hymn "Te gestientem gaudiis" where the
   Breviarium S.O.P. 1924 has "Caelestis aulae Nuntius", and it lacks the Vespers responsory "Sumite Psalterium". 162 days
   also keep a 1962 Office (blesseds dropped in 1962, suppressed octaves). May I rebuild the 1954 Office from the Breviarium
   S.O.P. 1924 (Theissling; your Drive '346_Breviarium...zip'), eye-checked against the page like the 1909 Office, with the
   feasts added up to 1954 from the Missal? Is a later Breviarium S.O.P. (1930s-1952) available? It would be closer to 1954.
   Meanwhile the site keeps the present text with a note on each day that differs.

5. ANSWERED 13:31 (Joseph): (a) the name as the Common prints it ('Sancte N.' with the name) - as built; (b) Iste Confessor:
   first form everywhere for now; the SECOND FORM (p. 75*) IS PENDING (comment in build54.py). Original question: The Common of Confessors prints "R. Sancte N. Christi Confessor ... V. O sancte N. sidus aureum" and the Magnificat
   antiphon "Confessor Domini N." (pp. 75*, 81*). For a Beatus, is it said "Beate N." or as printed with the name? (Built as
   printed, with the name.) The Common's hymn Iste Confessor has a second form when the feast is not the saint's dies natalis
   (p. 75*); the book does not say which feasts are not; the first form is used.

6. BB. Diana, Cecilia and Amata (9 Jun.): the 1924 scan has no pp. 1328-1329 (djvu 703 ends at p. 1327, djvu 704 begins at
   p. 1330), so lessons iv (from its 3rd line) to vi and anything else on those pages cannot be read. Could you download
   those two pages from dlibra (edition 346)? The 1909 Breviary has the story, but its text and division may differ. Also:
   p. 1327 orders a Memoria of SS. Primus and Felician at I Vespers and Lauds, but the Ordo 1944 (followed by the engine)
   makes no Memoria within the Sacred Heart octave (which the 1924 book predates). The engine follows the Ordo: right?
7. 2 Jan. (B. Stephana) p. 333: "RR. Horarum cum duplici Alleluia". The book prints the double-Alleluia form for Terce,
   Sext and None (p. 359), but not for Prime's ℟. Jesu Christe (p. 294 counts Prime among these responsories). How is Prime's
   ℟. said with Alleluia? Until you answer, Prime keeps its ℟. without Alleluia (with ℣. Qui natus es, p. 268).

## For main (not Joseph)
- sw.js SHELL: add 'js/orank.js' (office.html now loads data/kalendar39.js, js/mrank.js, js/orank.js).
- js/names.js fills the Pope's name for 'Pontífice nostro N.' (ablative) but not the dative 'Pontífici nostro N.' (prayer
  Omnipotens sempiterne Deus, miserere famulo tuo Pontifici nostro N., Litany of 25 Apr.) nor 'thy servant N., our Sovereign
  Pontiff'. names.js is outside my files: one more replace using POPE.dat would do it.

## Joseph answered 3 Dec 09:59 (see RULINGS.md, last section) — apply before resuming

## 10:58: use the 1924 Breviary for all open questions; AM 1933 at /home/claude/dl/am33/am33.pdf (see RULINGS.md)

## Shared files changed (noted in office.md too)
- js/office.js: drawRow prints day.k citations (rite 1954); footer source line for src 'b24' days. 1909 untouched.

## Joseph answered the open questions on 3 Dec 14:12: see RULINGS.md (last section) before resuming
