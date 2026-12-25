# Rubric audit of the 1954 Office (16 Dec 2026)

Joseph, 16 Dec: "Do a rubrics check, make sure the rubrics are followed completely, also please make sure that rubrics for each
day are followed completely."

Sources: Breviarium juxta ritum S.O.P. (Theissling, Rome 1924), Rubricae generales pp. [17]-[52] (text: the reading in
/mnt/attach/outputs/Breviary_rubrics_1924_1909_Latin.txt, same as tools/office/b24/rubricae_generales.txt; Tabella II p. [50]
read from the page image, pdf part01 p. 70); the Advent page rubrics pp. 214-215 and 238 (pdf 292-293, 316, read from the
images); Officium B. M. V. in Sabbato p. 129* (text layer, djvu 1014). Ordo O.P. 1944 (tools/ordo44/ordo1944b.json; the Polish
Province's Ordo, so a few feasts are higher there) as the witness of practice. Cited "§ n.m, p. [x]"; "Notanda n" = the Notanda
after the Tabellae, pp. [51]-[52].

Method: every paragraph of §§ I-XLII, Tabella II and the Notanda, against js/orank.js and js/mrank.js (occurrence). Evidence =
function + a date of 2026-27 run in node. Rule probes: `node tools/check/orank_rules54.js [FROM TO] [--list]` (31 rules, each
with its citation; output of 2026-11-01..2027-12-31 in tools/check/out/orank_rules54.txt). Verdicts: **OK**, **WRONG (fixed)**
(clear-cut by a cited rubric, fixed in js/orank.js today, each change commented with § and page), **WRONG (open)** (not fixed:
needs Joseph or a page not yet read), **NOT IMPL.** (the engine gives no output for it), **N.A.** (belongs to the text
assembler tools/office/b24/assemble24.py and the data, not to the engine; the machine-checkable ones are in
tools/check/rubric_spec54.json).

Before/after (2026-11-01..2027-12-31): the rule probes failed on 238 day-checks before, 1 after (an open question); the same
probes on 1944: 0. The engine's own comparison with the Ordo 1944 (tools/office/compare_ordo44.py) is unchanged: Vespers
302/314, Compline 115/119, Preces 43/45 (same disagreements as before). The fixes change the output of 374 of the 426 days
(mostly the Vespers Memoriae).

---------------------------------------------------------------------------------------------------------------------------
## 1. Paragraph by paragraph

| § | verdict | evidence (function; test date) | note / fix |
|---|---|---|---|
| I.1 | OK | mrank officeOf; 2026-12-17 Feria | |
| I.2 | N.A. | assembler | |
| I.3 | WRONG (fixed) | celebration(); 2026-12-30 | the Office of the Sunday within the octave of Christmas on 30 Dec. (§ XXIX.x3) was taken for a feria: 3 lessons, preces at Lauds/Hours/Vespers, no Te Deum. Now a Sunday: 9 lessons, no preces, Te Deum |
| II.1 | OK | celebration() SUN1/SUN2/SUN; mrank PV; 2026-11-29, 12-06 | |
| II.2, II.x2 | OK | mrank temporal(); Advent, Lent, Ember Sept., Rogations major; Ash Wed., Holy Mon-Sat privileged; 2026-12-11 Damasus (Simplex) over the feria | |
| II.3, II.x4 | OK | mrank computeRange: Saturday anticipation 2027-10-30; Vigils of Christmas/Pentecost/Epiphany | open question Q6 (vigils without a Mass) |
| III | WRONG (fixed) | celebration(); 2027-04-25 | feasts in Paschaltide had `lessons: 9`; now 3. The Alleluia (antiphons, versicles, RR.) is not an engine output (assembler) **25 Dec 2026:** the Alleluia stands in the day files: every antiphon and versicle of 28 Mar.-22 May 2027 read through; the ones said after the Hours (Salve Regina, Pie Pater and their versicles, 279 Hours) lacked it and have it now (p. 623, "In omni Officio"; aftertp54.py) |
| IV.1 | OK | preces(); Saturdays | |
| IV.x1, IV.2 | OK | mrank markResumptions/markAnticipated (Mass audit 3 Dec) | |
| V | N.A. | assembler (Historia of the month) | |
| VI.1 | WRONG (fixed) | addMem; 2027-05-08, 05-29, 06-05 | "neque Memoria Dominicae fit" at the Saturday Vespers within the octaves of Christmas, the Epiphany, the Ascension, Corpus Christi (+ the Sacred Heart: Ordo 1944, 17 Jun. "nihil de Dominica"); the engine commemorated the Sunday |
| VI.2-3 | N.A. | spec SAME-COLLECT | |
| VII.1-6 | OK | mrank markResumptions; DIFF in orank.js (the Homily is read, no Memoria) | |
| VIII.1-2 | N.A. | assembler | |
| IX.1 | N.A. | assembler; 2026-12-17 responsories still "in praeparatione" | Joseph's ruling of 16 Dec (Mon/Thu first three, Tue/Fri middle, Wed/Sat last; not on Ember days) is exactly § IX.1 and p. 215 |
| IX.2, X, XI | OK / N.A. | mrank adv1 | |
| XII.1 | OK (after III) | celebration() lessons | |
| XII.2-7, x7-x12, 10, x16 | N.A. | assembler; spec ADV-LAUDS-2LOCO, PRIME-4TH-PSALM, ANT-REPEAT | |
| XII.3 (Compline) | OK | complinePsalms(); day-by-day: 74 checks, 3 disagreements (all context, see § 2) | |
| XII.8-9 | OK | vespers() `how` | |
| XIII | OK | ranks | |
| XIV.1 | WRONG (fixed) | day() vm; 23 days, e.g. 2027-01-15 (St Maurus, St Paul hermit at II Vespers) | Memoriae "in primis Vesperis et in Laudibus": the engine also put them in the II Vespers (Ordo 1944, 14 and 28 Jan.: not there) |
| XIV.2 | WRONG (fixed) | laudsMemoriae TD1/TD2; 2026-11-08/09 St Theodore | omitted in TD I cl.; in TD II cl. at Lauds only (Ordo 1944, 8-9 Nov.) |
| XV.1 | OK | hasI/hasII; preces | |
| XV.2 | OK | teDeum() | **25 Dec 2026:** Benedicamus with Alleluia at Lauds 28 Mar.-22 May and Vespers 28 Mar.-21 May 2027 |
| XV.3 | WRONG (fixed) | addMem; 1944-09-10 (Ordo: no Memoria after a Sunday that commemorated a Duplex) | no Memoria of a following feast of three lessons was ever made; now after a Sunday (without TD/Duplex Memoria), Simplex, Semiduplex, simple octave day |
| XV.4 | WRONG (fixed) | laudsMemoriae TD2; day() | TD II cl.: only three lessons were Lauds-only; their octave days and the Memoriae too now (Notanda 5; Ordo 1944, 8-9 Nov.) |
| XV.5 | OK (TD1) / WRONG (fixed) (Triduum) | 2027-03-27 St John Damascene at Lauds of Holy Saturday | |
| XVI.1, x1 | OK | | |
| XVI.2 | WRONG (fixed) | 2027-03-24 St Gabriel at the Vespers of Holy Wednesday | "Feria vero quarta, solum in primis Vesperis et Laudibus" |
| XVI.3 | OK (after the XXXII fixes) | | |
| XVI.4 | WRONG (fixed) (Triduum) / N.A. (Easter/Pentecost Mon-Tue: no case in 2026-27) | | **25 Dec 2026:** no case in the range |
| XVII, XVIII.1-3, XIX.1-2, XX.1 | OK | | **25 Dec 2026:** RR. Horarum with the double Alleluia: all 1,645 of the range checked against the rule (rr_horarum54.py); Compline by allel24.py |
| XX.2 | OK | mrank queue; 2027-04-06 Annunciation (Holy Thursday) | |
| XXI.1, 3 | OK | bvmSaturday; 2026-12-05 (Advent: p. 129* "PER ADVENTUM"); 2026-12-19, 2027-02-20 Memoria | |
| XXI.2 | WRONG (fixed) | hasI(); 2027-11-26 | the Saturday Office of Our Lady had no I Vespers: p. 129* "Feria sexta praecedenti in Vesperis Psalmi feriales ... Capitulum"; Tabella II column "S. Mariae in Sabbato" (Memoria after Semid./Simplex, nothing after Duplex+) |
| XXII.1-6 | WRONG (fixed) | gradeOf(); 2026-12-07, 2027-01-02/03, 07-01, 08-17, 09-04 | the octave days of St Andrew, St Lawrence, St Augustine (solius Memoriae), St Stephen, St John (three lessons), St John Baptist, the Dedication (simple) were all ranked as solemn octave days (order 3): wrong order, kept at Vespers in TD I cl., blocked the Athanasian Creed and Our Lady's Sunday Memoria (2027-06-27) |
| XXII.7 | OK | PRIV | |
| XXII.8 | N.A. | | no non-Roman octave falls 17-24 Dec., Ash Wed.-Low Sunday, Vigil of Pentecost-Trinity in 2026-27 **25 Dec 2026:** no case in the range |
| XXIII.1-2 | WRONG (fixed) | 2027-08-17 octave day of St Lawrence at II Vespers | they end "per Memoriam in Laudibus diei Octavae" |
| XXIV.1 | WRONG (fixed) | hasII(); 2027-01-04 | "Earum Officium in die Octava durat per totum diem": the octave day of the Innocents had no II Vespers ("of the feria"); Ordo 1944, 4 Jan. "VF. (de die oct.), m. B. V." |
| XXIV.2 | OK | | |
| XXV.1 | OK | teDeum, preces | |
| XXV.2 | WRONG (fixed) | vespers() `how`; 2027-11-07 | I Vespers of an octave day "a Capitulo sine Responsorio" (Ordo 1944, 7 Nov.); those of the Lord's octave days left "integral" (Ordo 1944, 12 Jan. "Vesp. (sine R.) seq.": whole Vespers) |
| XXV.4 | WRONG (fixed) | 2027-07-01 (octave day of St John Baptist in the Precious Blood); 2026-12-27/28, 2027-01-01 | simple octave day in a feast of the I class: Lauds only; "Memoria vero diei infra Octavam omittitur ... Festi I et II classis": also the days within the octaves of three lessons (Ordo 1944, 27-28 Dec. "m. Nat." only, 1 Jan. none) |
| XXV.3, 5 | N.A. / no case | | |
| XXVI.1-5 | WRONG (fixed) | 2026-12-12..15 | XXVI.4 (solemn octave in Advent on the Sunday) OK 2026-12-13 **25 Dec 2026:** RR. Horarum checked (rr_horarum54.py); Compline's R. In manus on the Sundays within Corpus Christi (p. 717 "Eodem modo dicatur Completorium per totam Octavam") and the Sacred Heart, 30 May and 6 June 2027, had been left without it |
| XXVII | WRONG (fixed) | 2027-05-29 | the Trinity octave on the Saturday within Corpus Christi "in Laudibus tantum" (Ordo 1944, 10 Jun.) |
| XXVIII.1-3 | WRONG (fixed) / OK | laudsMemoriae PRIMARY_LORD; 2027-06-04 | the Sacred Heart is "TD I cl. secundaria" (p. [33]) and Christ the King a feast of the Lord "sub peculiari titulo" (p. [35]): St Francis Caracciolo (Duplex) is now commemorated at Lauds on 4 Jun. 2027 |
| XXIX.1-2, 4, 7, 8, 10, 11 | OK | mrank (Mass audit 3 Dec; Ordo 1944) | |
| XXIX.3 | WRONG (fixed) | 30 Dec. (see I.3) | |
| XXIX.5-6 | WRONG (fixed) | Triduum; three lessons I Vespers+Lauds | |
| XXIX.9 | OK | 2027-08-22 | the Immaculate Heart (TD II) and the octave day of the Assumption, the same Person: § XXIX.9 omits the Memoria; data/kalendar39.js notes "Octava Assumptionis then commemorated" (supplement). Q1 **25 Dec 2026:** Joseph, 16 Dec 2026 (Q1): follow § XXIX.9, no Memoria; so it stands on the live day |
| XXX | OK / N.A. | | |
| XXXI.1-3, 6-10 | OK (after fixes) | | |
| XXXI.4 | WRONG (fixed) | nobility(); 2027-11-07 | a minor Sunday keeps its Vespers against the octave day of All Saints (Tabella II; Notanda 8 for the privileged octave days of the Lord) |
| XXXI.5 | OK (superseded) | 2027-06-03 | after 1928 the Ordo 1944 (15 Jun.) gives the Vespers to the Sacred Heart, "nulla mem."; the engine follows the Ordo |
| XXXI.11 | OK | vespers() 26-30 Dec. | |
| XXXI.12 | WRONG (fixed) | sameOctave(); 2027-01-06..12, Ascension, Corpus Christi, Sacred Heart octaves; 2027-04-03; 2027-06-29 | each day of a privileged octave commemorated the next (19 days); Easter Saturday commemorated at Low Sunday; SS. Peter and Paul commemorated the Commemoration of St Paul (Ordo 1944, 29 Jun. "Vesp. nulla mem.") |
| Tabella II (p. [50]) | WRONG (fixed) | orank_rules54 TAB2: 39 days -> 0 | chiefly code 1: TD I/II cl. after a Duplex/Semid./day within a non-privileged octave commemorated it (2026-11-14, 12-07, 2027-01-02, 03-18, ... 16 days) |
| XXXII.1 a-c, 2 a-c | WRONG (fixed) | addMem, day() | (a) I Vespers of TD I/II: see Tabella; (b) the I Vespers lost the Memoria of today's impeded Office "etiam a nobiliori impedito" (2026-11-08 octave day of All Saints, 12-20 St Dominic of Silos, 2027-04-04 St Isidore; Ordo 1944, 23 Apr.); (c) the II Vespers lost the Memoria of tomorrow's impeded Office (Ordo 1944, 18 Nov. St Elisabeth, 13 Jan. St Felix, 26 May St Bede; Holy Week) |
| XXXII.3 | WRONG (fixed) | as VI.1 | |
| XXXII.4 | WRONG (fixed) | addMem; 2026-12-16; 2027-09-15 | a second, untitled Memoria of the following feria (20 days); the September Ember feria was commemorated: "aliis vero temporibus nulla" (Ordo 1944, 20 and 23 Sept.) |
| XXXII.5 | OK | | |
| XXXII.6-7 | N.A. | assembler (antiphon, versicle, prayer of each Memoria) | |
| XXXII.8 | OK / question Q3 | | |
| XXXII.9 | WRONG (fixed) | 2026-12-27..31; 2027-01-07..12; Easter | Our Lady's Memoria from 27 Dec. instead of from the octave day of St Stephen (Ordo 1944, 29 and 31 Dec. without it); missing on the days within the Epiphany octave (Ordo 1944, 8 Jan. "m. B. V."); missing at the Vespers of Easter, Monday, Tuesday (Ordo 1944, 9-10 Apr.) |
| XXXII.10 | WRONG (fixed) | 2027-04-17/18; Easter week | the Cross on a Semid. and a Sunday within the solemn octave of St Joseph; missing at the Vespers of Easter week (Ordo 1944, 10 Apr. "m. Cruc. et B.M.V.") |
| XXXII.11, Notanda 10 | WRONG (fixed) | 2026-11-01, 11-02 | the octave of All Saints was commemorated in the Office of All Souls, and All Souls in the Vespers of All Saints (Ordo 1944, 1 Nov. "Vesp. nulla mem.") |
| XXXIII.1-2, x2 | WRONG (fixed) | orderOf (octave days); day() sort | the following day's Office before the preceding's at equal order |
| XXXIV, XXXV | OK | KAL; mrank placeFeasts | |
| XXXVI, XXXVIII, XL | N.A. | | |
| XXXVII.1, 3 | OK | | |
| XXXVII.2 | WRONG (fixed) | 2026-12-07 Vigil of the Immaculate Conception, 2027-10-30 | "Dimittitur Homilia, sed non Missa Vigiliae": no Memoria of a vigil in an Office of nine lessons (Ordo 1944, 7 Dec., 31 Oct.) |
| XXXIX.1 | WRONG (fixed) | 2027-05-30, 07-04, 11-07 | the Creed was said with a Memoria of a solemn octave (day within it) |
| XXXIX.2 | N.A. | | |
| XLI.1-2 | OK | | prostrations: no engine output; they follow the preces of the Hour (XLI.1 = XLII.3), plus "quando facta fuerit Memoria Festi trium Lectionum et supra". Proposed: export `prostr` beside `preces` **25 Dec 2026:** the prostrations stand in the day files (posture.py: Caeremoniale nn. 751 ff., § XLI, by the Hours that have Preces) |
| XLII.1 (+ p. 238) | WRONG (fixed) | preces(); 2026-12-17, 18 | "Et tunc in Vesperis nec Preces dicantur nec prostrationes fiant, etiam si Officium de Feria fuerit" (p. 238; Ordo 1944, 18 Dec.) |
| XLII.2, 4, 5 | OK | preces() | |
| XLII.3 | WRONG (fixed) | day(); 2026-11-10 and 10 other days | None without preces on the eve of a feast of nine lessons (outside Lent), not only on a Vigil Office: Ordo 1944, 5 and 19 Dec. "usque ad Nonam exclus." |
| XLII.6-8, x8-x9, terminandi | N.A. | assembler | |
| Notanda 3, 6, 11 | OK / N.A. | | |
| Notanda 4, 5, 12 | WRONG (fixed) | see XIV, XV, XXI | |
| Notanda 7 | see XXIX.9 | | |
| Notanda 8 | WRONG (fixed) | nobility() | |
| Notanda 9 | WRONG (fixed) | noSunday(); 2026-12-27, 2027-01-03, 01-10 | no Memoria of the Sunday on 25-28 Dec., the Circumcision, the Holy Name, the Epiphany; the Holy Family holds the Sunday's place (Ordo 1944, 9 Jan. "de qua nihil"); also the Trinity (Ordo 1944, 4 Jun.; not the Rosary, which keeps "m. Dom.", 1 Oct.); the I Vespers of the Circumcision now keep only a preceding TD II cl. (§ XXXII.2 a, § XXIX.10) |
| pp. 214-215 (Advent ferias) | engine OK (preces); rest N.A. | spec ADV-INVIT, ADV-LAUDS-2LOCO, ADV-PRIME-V, PRIME-4TH-PSALM, RESP-HISTORIA, TEDEUM | |

Counts (87 rows; a row may group paragraphs, and a row with two verdicts counts under both; brought up to date 25 Dec 2026): **OK 38**, **WRONG (fixed) 38**,
**WRONG (open) 0**, **NOT IMPL. 0** (what the rank engine leaves out - the Alleluia, the Benedicamus, the RR. Horarum, the prostrations - stands in the day files and was checked there),
**N.A. 17** (two of them have no case in 2026-27: XVI.4 Easter/Pentecost Mon-Tue, XXII.8).

---------------------------------------------------------------------------------------------------------------------------
## 2. Day by day, 2026-11-01 .. 2027-12-31, against the Ordo 1944 (tools/check/office54_days.py -> tools/check/out/office54_days.json)

342 of 426 days matched to the same liturgical day of 1944 (84 not: feasts new since 1944 or on another rank/date). After the
fixes:

| check | compared | disagree | what the disagreements are |
|---|---|---|---|
| rank | 267 | 36 | all looked at: OCR ("Tot. Alb. Dupl. i. cl"), Polish propers ("P.P.", St Hyacinth I cl., St Casimir), or the matched 1944 date held another Office (1 Sept. B. Bronislava, 8 May St Stanislaus). None traced to the engine |
| vespers | 157 | 7 | 2027-01-18 and 05-03: the same disagreements compare_ordo44.py already lists for 1944 (Cathedra 18 Jan. "Vesp. m. seq."; 3 May octave of St Joseph) - Q8; 12-06 OCR ("a cap^"); the others another context (23 Dec. 1944 before a Sunday; 31 Aug./1 Sept. 1944 Polish feast) |
| vesp_mem | 106 | 24 | counting noise (OCR, "SS. Vitalis et Agricolae" counted as two) and context (1944 neighbours); none left that the fixes did not address |
| lauds_mem | 96 | 21 | same; real ones found and fixed today: 27-28 Dec., 1 Jan., Trinity, 17 Aug. |
| preces | 49 | 4 | context: 1944 within the octave of St Joseph (27 Apr.) / not within the Ascension octave (11 May); St Margaret of Hungary canonized 1943 (TD II in 1954) |
| tedeum | 56 | 4 | **Holy Innocents 28 Dec. (Ordo: "Omitt. Te Deum et repet. ult. R.") - Q4, settled: p. 293 (pdf 371), fixed in teDeum()**; **Vigil of Pentecost (Ordo 27 May: "Dic. Te Deum") - Q5**; 17 Jul. context |
| compline | 74 | 3 | 16 Nov. (B. Lucy of Narni) and 27 Sept. Ordo "Compl. Dom." against "fer.": not explained - Q8 |
| creed | 1 | 0 | |

---------------------------------------------------------------------------------------------------------------------------
## 3. The day built from 1924: 2026-12-17 (data/office/2026/12-17.json)

`python3 tools/check/check54.py 2026-12-17`: 38 checks, 0 errors, 3 questions. Read Hour by Hour against pp. 214-215, 238 and
the Rubricae:

- Matins: Invitatory Regem venturum (p. 215: ferias, not Ember days) OK; hymn Verbum supernum OK; nine psalms of Thursday under
  nine antiphons, third versicle only (§ XII.x12) OK; three lessons of the current Scripture (Isaias) OK; "Non dicitur Te Deum"
  OK. MISSING: the three Benedictions and the three responsories ("in praeparatione"). Today's rulings (responsories by § IX.1:
  Thursday = the first three of Sunday III; benedictions by the same order) agree with § IX.1 and p. 215 and contradict no
  rubric; note that § XII.x12 makes the single versicle that of the THIRD nocturn, so "benedictions of the I Nocturn on
  Thursday" is Joseph's choice, not a rubric (Q9). Lessons ii and iii end "Haec dicit..." (the book's abbreviation of "Haec
  dicit Dominus Deus: Convertimini ad me, et salvi eritis", written out at lesson i) and lack the "R. Deo gratias" printed after
  lesson i on p. 215 (Q10).
- Lauds: psalms of Thursday 2 loco (50, 89, 35, Cant. Moysis, 146) with the proper antiphons of 17-23 Dec. (p. 215, 239-240)
  OK; chapter, hymn Vox clara, V. OK; Benedictus ant. Vigilate animo OK; preces OK; Sunday's collect Aurem tuam OK.
- Prime: ant. de Adventu (Psalter Feria II), Ps. 22, 71 i-ii and the fourth psalm (97, because Ps. 50 was said at Lauds:
  p. 215, Ordo 1944 18 Dec. "In Prima 4-us Ps.") OK; Capitulum Pacem (ferial) OK; R. br. with V. Qui venturus (p. 214) OK; preces;
  Pretiosa "de Regula" OK, the Rule's reading not printed (in praeparatione).
- Terce, Sext, None: Advent antiphons over the psalms of Thursday, chapters and R. br. of Advent, preces, collect OK; None keeps
  the preces (18 Dec. is a feria, not a feast of nine lessons: § XLII.3).
- Vespers: Thursday psalms, chapter Ecce dies, Conditor, V. Rorate, ant. O Sapientia, no preces (p. 238) OK. The ENGINE said
  preces at these Vespers: fixed today.
- Compline: Ps. 69, 70 i-ii (Thursday), preces (feria, not Saturday), Salve Regina; the antiphon of St Dominic after it is
  "poterit ... addi" (optional) OK.
- Antiphons said in full before and after the psalms in every Hour: OK (check ANT-REPEAT).

---------------------------------------------------------------------------------------------------------------------------
## 4. Spec and checker

tools/check/rubric_spec54.json (20 rules: id, citation, conditions, required/forbidden element) and tools/check/check54.py
(`python3 tools/check/check54.py DATE ...`, exit 1 on an error). Engine-level rules: tools/check/orank_rules54.js.

---------------------------------------------------------------------------------------------------------------------------
## 5. The questions, and how each was settled (brought up to date 25 Dec 2026; Joseph's answers of 16 Dec 2026, 18:22, stand in TODO.md)

- Q1 SETTLED (Joseph 16 Dec 2026: follow § XXIX.9, no Memoria; so the live day stands) (§ XXIX.9, p. [37]; Notanda 7): 22 Aug. 2027 Immaculate Heart with the octave day of the Assumption on a Sunday: the
  Rubricae omit the Memoria of the same Person; data/kalendar39.js says the supplement keeps it. Which page of the supplement?
- Q2 SETTLED (Joseph 16 Dec 2026): the Saturday Office of Our Lady in Advent commemorates the Advent feria at Lauds and Vespers
  (§ XXXII.4, p. [41]; § XIII.1, p. [24]). js/orank.js laudsMemoriae(): the feria added (order 11) on Our Lady's Saturday in
  Advent; tools/check/orank_rules54.js Q-BVM-FERIA now passes (2026-12-05).
- Q3 SETTLED (Joseph 16 Dec 2026): her Memoria also at the Friday Vespers, unless the Friday is Duplex or higher (§ XXXII.8,
  p. [42]; Notanda 12). The engine already made it when the Friday's Vespers are of the day or of the following Office (e.g.
  2026-12-18, 2027-02-20, 2027-07-23); js/orank.js day() now makes it also when neither Office has Vespers and they are of the
  feria (a Friday of three lessons: 2027-08-13).
- Q4 SETTLED (16 Dec 2026, from the book): the Holy Innocents without Te Deum on a weekday. Proper of the Time, 28 Dec., p. 293
  (pdf 371): "Non dicatur Canticum Te Deum, sed repetatur ix. Responsorium Centum quadraginta quátuor míllia, usque ad Versum Hi
  empti sunt, nisi Dominica fuerit" (Ordo 1944, 28 Dec.: "Omitt. Te Deum et repet. ult. R."). js/orank.js teDeum(): false for
  S1228 (not its octave day) unless it falls on a Sunday.
- Q5 SETTLED (Joseph 16 Dec 2026): the Vigil of Pentecost has the Te Deum: Proper of the Time, Sabbato in Vigilia Pentecostes,
  after the third lesson, p. 677 (pdf 755): "Dicitur Canticum Te Deum." (Ordo 1944, 27 May). js/orank.js teDeum(): true for Pasc6s.
- Q6 SETTLED FOR THE RANGE (the only vigil without a text is that of St Thomas: 19 Dec. 2026 is past, and 20 Dec. 2027 is St Dominic of Silos, a Duplex, where the Ordo of 1944 has nothing of the vigil; the vigils that have a homily are built, js/orank.js § XXXVII.1) (Joseph 16 Dec 2026: keep these vigils, the vigil's homily or Memoria by § XXXVII.1). Found:
  (a) a vigil of a Saint on a Sunday "anticipatur Sabbato" (§ II.3, p. [18]; § XXXVII.2, p. [46]): in 2026 the Vigil of St Thomas
  (Sunday 20 Dec.) goes to Saturday 19 Dec., the Ember Saturday (live, built); (b) the 1924 Breviary prints no homily and no
  Memoria for the Vigil of St Thomas (Proper of the Saints pp. 1002-1008, pdf 1076-1082; Commune Apostolorum pp. 28*-41*; the
  pages before it): the Kalendarium (p. [16]) only names "Vigilia" on 20 Dec.; (c) the Ordo 1944 page for 20 Dec. (p.
  140, Ember Wednesday with St Dominic of Silos, Duplex) has nothing of a vigil (the vigils' fast is the "†"). Before the engine
  keeps them: which text is read on the Ember Saturday (it has its own Gospel and homily), and from which book?
- Q7 SETTLED (Joseph 16 Dec 2026: whole, as the Ordo) (§ XXV.2, p. [29]): the I Vespers of the octave days of the Lord (Epiphany, Ascension, Corpus Christi, Sacred Heart): whole
  Vespers (Ordo 1944, 12 Jan. "Vesp. (sine R.) seq.") or a capitulo like the others? Left whole.
- Q8 READ BY EYE on the Ordo 1944 scan (16 Dec 2026): 18 Jan. (p. 11): "Cathedra Romana S. Petri Ap. Tot. Dupl. ... In Vesp. m.
  seq." - the following day is B. Andreas a Piscaria C.O.N., Semid. (19 Jan.), not St Margaret of Hungary: the Totum Duplex keeps
  its II Vespers with the Memoria of the Semiduplex (§ XXXI.2). 27 Sept. (p. 108): the general entry is "VF. a cap. seq., m.
  praec. - In Compl. Preces."; "Compl. Dom." belongs to the local line "ARCHID. CRAC. - Vesp. seq. (Ps. Laudate.), nulla mem. -
  Compl. Dom.". 16 Nov. (p. 127): "B. Luciae V. O. N. Semid. (15 Nov.) ... VF. (de festo), m. seq. - In Compl. Preces."; "Compl.
  Dom." is on 17 Nov. ("Vesp. seq. (Ps. Laudate.), m. praec. - Compl. Dom.", the eve of the Dedication of the Basilicas). No
  change: the readings were misplaced in the transcription.
- Q9 SETTLED (Joseph's ruling of 16 Dec 2026 on the benedictions; built so) (§ XII.x12, p. [23]): ferial benedictions by the order of the responsories' Nocturn, though the single versicle is always the
  third Nocturn's: confirm.
- Q10 DONE (both are written out in the day files) (p. 215): write out "Haec dicit..." at lessons ii and iii and add "R. Deo gratias" after each lesson?
- Q11 SETTLED (Joseph 16 Dec 2026: confirmed) (§ XV.4; Ordo 1944, 1 Jan.): the Circumcision now has no Memoria of the days within the octaves of three lessons (§ XXV.4,
  as the Ordo); its II Vespers follow the general rules (§ XXXI.11 speaks of the days "infra Octavam"): confirm.

---------------------------------------------------------------------------------------------------------------------------
## 6. Files

js/orank.js (the fixes, each commented "audit 16 Dec 2026" with § and page); tools/check/orank_rules54.js,
tools/check/out/orank_rules54.txt; tools/check/office54_days.py, tools/check/out/office54_days.json; tools/check/rubric_spec54.json,
tools/check/check54.py; this file. js/mrank.js and data/office unchanged.
