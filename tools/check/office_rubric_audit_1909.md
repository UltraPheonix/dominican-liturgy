# Rubric-by-rubric audit of the 1909 Office (16 Dec 2026)

Source: Breviarium juxta ritum S.O.P. (Cormier 1909), vol. 1, **Rubricæ generales tam de Tempore quam de Sanctis**, pp. xxxviiij-lxv
(machine reading in /mnt/attach/outputs/Breviary_rubrics_1924_1909_Latin.txt, lines 1464-2426; page numbers are the book's, as the
reading gives them). In that reading, § XXV ("De concomitantia festivitatum", p. liv-lvj) is printed under § XXIV labels "x19, x20, 2-15".
Here it is cited as § XXV n. 1-15.
Ordo: Ordo O.P. 1913 (labels /home/claude/labels/labels_ordo_1913) and 1916 for comparison. Book pages of the feasts: the labels
labels_breviarium_1909_v1|v2 (pdf page range of each feast's unit).

Method: for each paragraph, ask whether it changes what the site shows, find the code that does it (tools/b09/build.py), and give a test date.
The day-by-day data come from **tools/check/office09_days.py**. It runs build.py in-process into a scratch folder, records how each day's
Vespers were built, and compares every date with the Ordo 1913. Output: tools/check/out/office09_days.json.
Verdicts: **OK** / **WRONG** / **NOT IMPL.** / **N.A.** (does not change what the site shows, or no case in 2026-11-01..2027-12-31).
A verdict with **FIXED** means the code was changed in this pass (see "Fixes" below; every change in build.py carries its rubric and page).

## Summary

**Brought up to date 25 Dec 2026** (the rows below keep the verdict of 16 Dec; this is what became of the thirty that were open):
- built since, and looked at again in the day files on 25 Dec 2026: § III 6-7 (31 Oct., 7, 14 and 21 Nov. 2027 have the resumed Sundays after the Epiphany IV, V, VI and the last Sunday); § VI 1-8, § XXI 9, § XXII 7-8 (the impeded
  Sunday's Homily on the octave day: 12 Apr., 7 May, 11 Aug., 4 Sept., 11 Oct. 2027, each as the Ordo of 1913; not on 6 July nor 8 Nov., as § XXII n. 8 says); § X 5, 8; § X 6 (St Thomas prints his own lessons, vol. 1 pdf 1039: they are read on 7 March);
  § XIII 6; § XXXII 6 (build.py memrota9); § XXXVIII (the Litanies after Compline on the eves of ferias and on Saturdays; prostrations, posture.py)
- built today: the daily Office of Our Lady, § XXI 10, § XXXII 10, § XXXVII (tools/office/bmv; the Office of 1909 says on which days it is due: 14 days of 2027)
- fixed since: § XIV 3 and § XXI 5 (one Nocturn from Easter to the Trinity), § XXXIX x6-x16 (first and last prayer with the long ending, those between with the short)
- no case in the range, since no feria stays free in 2027: § III 2, § VII 2-4, § XIII 8 and 10, § XIV 5-6, § XVII 4-7, § XXII 9, § XXIV 3, 11-15 and 17, § XXXV (each vigil gives way to a transferred Duplex, n. 2), § XXXIX 3
- the three questions: § XII 2 and § XXII 3 follow the rubric (within the octaves of the Ascension and the Trinity no Memoria of three-lesson feasts, but of simple octaves); § XXIV 9: the Holy Name of Mary stands on 12 Sept. 2027

Table rows: 117. One row can cover several numbers of a §; a mixed row is counted by its first verdict.

| verdict | rows |
|---|---|
| OK | 67 |
| WRONG, fixed in this pass | 26 |
| WRONG, not fixed | 0 |
| NOT IMPL. | 0 |
| N.A. | 24 |
| question (rubric and Ordo disagree, or the book is silent) | 0 |

Mixed rows that are partly WRONG and not fixed:
- § II and § X n. 2: the Paschal form (Q1).
- § XXXII n. 9: the Memoria of the Cross on two interim days.

The most important WRONGs (all FIXED unless marked):
1. **Precedence.**
   - St Thomas Aquinas, 7 Mar 2027 (Lent IV Sunday), had been transferred. § III n. 5 keeps him on the Sunday.
   - St Ambrose was kept on Low Sunday, 4 Apr 2027. Low Sunday is the octave day of Easter: § III n. 3, § XXIV n. 2; Ordo 1913, 30 Mar; Ordo 1916, 30 Apr.
   - The Annunciation was placed on 6 Apr and St Vincent kept on 5 Apr. § XXIV n. 13 gives the Annunciation the Monday after Low Sunday as a fixed seat (Ordo 1913: 31 Mar).
   - B. Albert of Bergamo was kept on the octave day of the Ascension, 13 May 2027 (§ XXII n. 2, § XXIV n. 8).
   - Six feasts were kept within the octave of Corpus Christi, 28 May-3 Jun 2027 (§ XXIII, § XXIV n. 4).
   - The Conversion of St Augustine was kept on the Vigil of Pentecost, 15 May 2027 (§ XXIV n. 7).
   - A transferred feast did not take its octave with it (§ XXIV n. 10).
   - Transferred feasts were ordered "Dómini / B. M. first" instead of by § XXIV n. 13.
   - All Souls was treated as a vacant feria.
2. **Te Deum.**
   - It was left out on every Duplex and Totum Duplex from Septuagesima to Passiontide, 34 days (§ XV n. 1 "semper dicitur").
   - It was said in the feast of three lessons, 10 Nov 2026 (§ XIII n. 4 "semper omittatur").
3. **Quicumque.** It was missing whenever a Duplex falls on a Sunday, 14 days (§ XV n. 2).
4. **Memoriae (§ XII).**
   - 26 Memoriae with no Hours in the eye files were said at II Vespers and never at I Vespers. They now follow the book's page: "In j. Vesperis et Laudibus" or "In Laudibus" (St Menna: Lauds only).
   - I-Vespers Memoriae were dropped whenever the Vespers were II Vespers of the day: 8 Jun "SS. Primi", 11 Jun "SS. Basilidis" (Ordo 1913).
5. **Sunday Memoriae.**
   - The Sunday's Memoria was missing at the Saturday Vespers before a feast kept on Sunday, 26 Saturdays (§ XXXII n. 1; Ordo 1913, 12 and 19 Jul).
   - The Memoria of Our Lady was missing on the Sundays of Lent and Passiontide (§ XXXII n. 8; Ordo 1913, 23 Feb, 9 and 16 Mar).
   - The Memoria of Our Lady was placed before the other Memoriae instead of after all of them (§ XXXIII n. 3).
6. **Rogation days.** The Memoria of the feria was missing (§ XXXII n. 2; Ordo 1913, 28-29 Apr).
7. **Anniversaries of the dead of the Order.** They were given as a "Commemoratio" at Lauds and Vespers. None is due (§ XXXII; Ordo 1913, 5 Sept and 10 Nov). They also blocked the Tuesday votive Office. Now a note only.

**Paschal-time form of the Saints (settled from the rubric).** § II (p. xxxviiij): "Tempus Paschale vocatur a Missa Sabbati Sancti in Vigilia Paschæ, usque ad primas Vesperas Trinitatis exclusive. Et tunc sive fiat de Tempore, sive de Sanctis, dicendi sunt tantum tres Psalmi ... et tres Lectiones ad Matutinum". § X n. 2 (p. xlj): "Festa quælibet Simplicia, et supra, tria semper Nocturna habebunt ... præterquam tempore Paschali, quo unicum semper est Nocturnum, cum Psalmis tribus, et tribus Lectionibus, ac Responsoriis tribus". The same is said for the Simplex (§ XIV n. 3), the feast of three lessons (§ XIII n. 3) and octaves (§ XXI n. 5).

So the one-Nocturn form that vol. 1 prints, lessons j-iij (e.g. St Athanasius, v1 pdf 1214), is the form for **every feast from Easter Sunday 28 Mar 2027 to Saturday 22 May 2027** (I Vespers of Trinity exclusive). That is not only late April to mid-May. The vol. 2 summer form (lessons iv-ix) is never said in Paschaltide.

The build still shows 3 Nocturns on 28 Paschal-time feast days (list in office09_days.json, type "rule: PT-form"). Not switched in this pass: the switch needs the vol. 1 Paschal lessons, which are not yet read. Switching without them would put lessons iv-vi of the summer form under one Nocturn. See question Q1.

**Day by day (2026-11-01..2027-12-31, 426 days, after the fixes).** Of 426 days, 264 are the same liturgical day as the Ordo 1913 (the same feast on the same month-day, or the same day of the Proper of Time). The other 162 have a different Office in 1913: 1913 weekdays, 1913 transfers, and the Polish proper feasts of that Ordo (PRP., Cracow, Gródek). On the 264, the disagreements left are as follows. Every one was checked: none is a build error except those listed under "Open".

| type | days | what they are |
|---|---|---|
| lauds missing / extra | 26 / 18 | 1913 octaves of transferred feasts (Antoninus, Annunciation, Joseph), 1913 local Patron/Dedication ("Patr.", "Ded."), weekday differences (Sunday Memoria). The Ascension and Trinity octaves (7 and 9 May, 26 May: "Asc.", "Trin."): NOT IMPL., see § XXII |
| vespers missing / extra | 14 / 4 | the same 1913 local octaves; 25 Jul (St James / St Anne): Ordo 1913 gives Anne I Vespers, Ordo 1916 gives James II Vespers, build = 1916 = § XXV n. 3, 5 |
| vespers form | 4 | weekday differences (1913 Saturday vs 2027 Sunday); 1 Oct 2027: the Guardian Angels' Office is interim |
| rank | 3 | St Casimir TD is a Polish proper rank (PRP.); 4 Jul and 13 Nov: a different Office in 1913 |
| rule: PT-form | 28 | see above (Q1) |
| rule: Te Deum missing / lessons | 12 / 9 | "interim" days: feasts with no Common in the build ("Officium proprium in præparatione; intérim Psalterium de Tempore cum Oratióne Sancti"): Oratio in Monte, Translatio S. Catharinæ, Lancea, Commemoratio Passionis, Sindon, Quinque Vulnera, Pretiosus Sanguis, Compassio, S. Gabriel, Octava S. Agnetis (Paschal), Apparitio S. Michaelis, Angeli Custodes |
| rule: Quicumque said | 3 | interim Sundays: Patrocinium S. Joseph 18 Apr, Purissimum Cor 6 Jun, Rosary 3 Oct 2027 (the psalter of the Sunday is shown; § XVI n. 2 omits it) |
| rule: three-lesson feast on a Tuesday | 1 | 10 Nov 2026: see § VI and § XIII n. 6 (the feria with the Sunday's Homily) |

Before the fixes the same harness counted: Te Deum missing 49, Quicumque missing on a Duplex Sunday 14, no Memoria of Our Lady on a Lent Sunday 5, no Sunday Memoria at Lauds 2, Te Deum in three lessons 2, vespers missing 29.
Its first count of "Quicumque missing on Sundays de ea" (23) was a detector error: the Symbolum is in the psalm shard. It was corrected; the Sundays de ea are OK.

---------------------------------------------------------------------------------------------------------------------------
## The paragraphs

Functions are in tools/b09/build.py. "Ordo" means the Ordo 1913 unless marked.

| § n. | page | verdict | evidence (function; test date) | note / proposed fix |
|---|---|---|---|---|
| I 1 | xxxviiij | OK | main(): Proper of Time unless a feast, octave, votive or Saturday Office; 2026-12-19 | |
| I 2 | xxxviiij | OK | psalter1909.json (order of Dom. I p. Oct. Epiph.) | |
| I 3 | xxxviiij | OK / NOT IMPL. | Sundays 9 lessons (2026-11-29), ferias 3 (2027-02-10); All Souls (2026-11-02, 2027-11-02) "in præparatione" | Office of All Souls not built (TODO) |
| II | xxxviiij | OK (Tempore) / WRONG (Saints) | 28 Paschal feast days with 3 Nocturns, e.g. 2027-04-20, 05-02 | decision above; Q1 |
| III x0 | xxxviiij | OK | celebrable(): a Sunday yields only to Duplex and above; 2026-11-22 (Duplex) | |
| III 2 | xxxviiij | NOT IMPL. | 2026-11-08 (Octava Omnium SS. on Sunday) | "cum solemnitate Dominicæ": Quicumque? Q4 |
| III 3 | xxxviiij | WRONG → FIXED | celebrable(): Low Sunday; 2027-04-04 | St Ambrose → 8 Apr (translatum) |
| III 4 | xxxix | N.A. | Purification not on Septuagesima in range | no code exception (latent) |
| III 5 | xxxix | WRONG → FIXED | sunpriv9(), celeb9(); 2027-03-07 St Thomas Aquinas on Lent IV | Sunday Memoria at Lauds and both Vespers |
| III 6-7 | xxxix | NOT IMPL. | 2027-11-14, 21 titled "Dominica XXIV, XXV post Oct. Trin." | Sundays after Trinity beyond 22 and resumed Epiphany Sundays (Ordo 1913, 16 and 23 Nov: "XXV. P. O. T. (V. p. O. E.)") not built; Q5 |
| IV | xxxix | OK | first_sun9() (Kalends rule as printed) | |
| V 1-3, x3 | xxxix-xl | OK | week_oratio(), TP(); 2026-12-19 | code reading, not every Ember day tested |
| VI 1-4 | xl | NOT IMPL. | _homily_day9() only blocks the votive Office | Homily of an impeded Sunday on the vacant feria with the Office "de Feria currente" not built. Case: **2026-11-10**: Dom. XXII (impeded by Octava Omnium SS.) → Tuesday 10 Nov is the only vacant feria. The Office is the feria with the Homily and Memoria of SS. Quatuor Coronati (§ XIII n. 6); the build shows the feast of three lessons |
| VI 5-8 | xl | NOT IMPL. / N.A. | | |
| VII 1 | xl | OK | noct_of_feria(): Mon/Thu j-iij, Tue/Fri iv-vj, Wed/Sat vij-ix | |
| VII 2-4 | xlj | NOT IMPL. | | Historia of impeded Sundays not redistributed |
| VIII | xlj | OK | adv1() | |
| IX 1 | xlj | OK | effective_calendar() | |
| IX 2 | xlj | N.A. | | guests |
| X 1 | xlj | OK | feast9(), with_proper() | |
| X 2 | xlj | OK / WRONG (PT) | fmat9(); 2026-11-13 (Simplex 3 Nocturns) | Paschal form: Q1 |
| X 3-4 | xlj-xlij | OK | flauds9() LAUDS_SUN; flittle9() antiphons j, ij, iij, v | |
| X 5, 8 | xlij | NOT IMPL. | | I-Nocturn lessons "de Scriptura currente" (TODO § 1) |
| X 6 | xlij | NOT IMPL. | 2027-03-07 | nine-lesson feast on a Lent Sunday: "legentur Lectiones notatæ pro primo Nocturno Dominicæ". Eye check: does St Thomas (v1 pdf 1038-1046) print his own I-Nocturn lessons? Q6 |
| X 7 | xlij | OK | | |
| XI x0-x2 | xlij-xliij | OK / N.A. | RV, CLS9, xlevel9() | Roman equivalences: N.A. |
| XII x0 | xliij | WRONG → FIXED | mem_at9(), MEMAT9, v1mem_post9(); 2026-11-11 Menna (Lauds only), 2027-10-13/14 Callistus | 26 Memoriae: Hours from each feast's page; never at II Vespers |
| XII 2 | xliij | question | | omitted where three-lesson feasts cannot be kept: Q2 (Ordo 1913 conflicts) |
| XII 3 | xliij | N.A. | | no annexed Memoria transferred in range |
| XIII x0 | xliij | OK | vpair9() 'v1' after a feria; Preces at Prime and Compline: preces9() | |
| XIII 2 | xliij | OK | fmat9() three-lesson branch | |
| XIII 3 | xliij | N.A. | | no three-lesson feast in Paschaltide in range |
| XIII 4 | xliij | WRONG → FIXED / NOT IMPL. | fmat9(): no Te Deum; 2026-11-10. flauds9(): first antiphon only (OK) | Little Office of Our Lady not built (§ XXXVII) |
| XIII 5 | xliij | OK | vpair9() 'v2s' (Sunday → three lessons: Memoria only); 2026-11-09 TD → no Memoria | |
| XIII 6 | xliij | NOT IMPL. (case 2026-11-10) | others(), feast_day() | yielding to the Tuesday/Thursday/Saturday votive Office FIXED in code (§ XIII n. 9); the Homily-day case: § VI |
| XIII 7 | xliv | N.A. | | |
| XIII 8, 10 | xliv | NOT IMPL. | | three-lesson feasts are never transferred (15 days) |
| XIII 9 | xliv | WRONG → FIXED (code) | feast_day(): a votive entry ends the search | no 2026-27 case once § VI applies |
| XIV x0 | xliv | OK | fvesp9() psalms of the feria with their antiphons | |
| XIV 2 | xliv | OK | fmat9(), tdeum9() | |
| XIV 3 | xliv | WRONG | see Q1 | |
| XIV 4 | xliv | OK / NOT IMPL. | Preces 2027-06-19 (Simplex); II Vespers first antiphon | Little Office of Our Lady |
| XIV 5-6 | xlv | NOT IMPL. | | Simplex feasts are never transferred: on a Sunday or in Holy Week they are only commemorated |
| XV x0 | xlv | WRONG → FIXED | fmat9(): Te Deum on Duplex in Septuagesima-Lent (34 days, e.g. 2027-02-05); responsory after the I-Vespers Chapter: fvesp9() | |
| XV 2 | xlv | WRONG → FIXED | flittle9() → prime9(quicumque=): 14 Sundays, e.g. 2026-11-22, 2027-05-02 | |
| XVI x0 | xlv | OK | fvesp9() psalms Laudate pueri ...; 2026-11-10 eve of St Martin | |
| XVI 2 | xlv | OK / NOT IMPL. (interim) | Quicumque omitted on TD Sundays (2027-04-11); Trinity has it (2027-05-23); Alleluia of the Hours: note ALLE2_9 (2026-11-11) | interim Sundays: see table above |
| XVII x0 | xlv | OK / NOT IMPL. | sat_bvm9(), satbvm9(); 2026-12-05 | the fifteen Gradual Psalms before Matins: not checked |
| XVII 2-3 | xlv-xlvj | OK | vot_entries9(), vot_time_excl9(); 2026-12-17 | |
| XVII 4-5, 7 | xlvj | NOT IMPL. | VOT_EXTRA9 = {} | Ruling 6 (12 Dec): "always as the rubric says": Wednesday St Thomas (houses with a studium) and monthly St Vincent. TODO § 3 |
| XVII 6 | xlvj | OK | vot_entries9() Memoria | |
| XVII 8 | xlvj | OK | votive9() | |
| XVIII 1-6 | xlvj-xlvij | OK | OCTDEF9 (calendar octave days), MOVOCT9 | |
| XVIII 7 | xlvij | N.A. | | |
| XIX x0, 2 | xlvij | OK (FIXED Hours) | oct_entries9() 'mem'; octave days of St Vincent Mart. and St Andrew: MEMAT9 (I Vespers and Lauds, v1 pdf 955-957, 787-788) | |
| XX | xlvij | N.A. | | within Christmas (proper) |
| XXI x0-4 | xlvij-xlviiij | OK | octE9(), omat9() | |
| XXI 5 | xlviiij | WRONG | see Q1 | |
| XXI 6 | xlviiij | OK | vesp_plan9() (no simple octaves at the Ascension and Assumption) | |
| XXI 7 | xlviiij | N.A. | | |
| XXI 8 | xlviiij | OK | vpair9() 'splitsun'; 2027-08-21 | |
| XXI 9 | xlviiij | NOT IMPL. | | Homily within octaves |
| XXI 10 | xlviiij | NOT IMPL. | | Little Office of Our Lady |
| XXII x0 | xlix | OK | | |
| XXII 2 | xlix | WRONG → FIXED | hard_proper() k = 46 (2027-05-13); Alleluia note also for feasts within solemn octaves (flittle9) | |
| XXII 3 | xlix | question | | Q2 |
| XXII 4-5 | xlix | OK / N.A. | celeb9() Sunday within a solemn octave in Advent and Lent | St Thomas octave in Lent: all days have Duplex feasts in 2027 |
| XXII 6 | xlix | OK / NOT IMPL. | celeb9(); lessons of the Sunday within the octave not built | |
| XXII 7-8 | xlix-l | NOT IMPL. | | Homily |
| XXII 9 | l | NOT IMPL. (latent) | celebrable(): a Simplex on a Sunday is never kept | no case in range |
| XXII 10 | l | OK | vpair9() 'split'; Ordo 1913, 7 Nov | |
| XXIII x0 | l | WRONG → FIXED | hard_proper() k = 60-67; 2027-05-28 .. 06-03 | Office of the octave: Proper of Time "in præparatione" |
| XXIII 2 | l | N.A. | | |
| XXIV x0, 2 | l | OK (+ FIXED Low Sunday) | mov_ents9(), hard_proper() | |
| XXIV 3 | lj | NOT IMPL. | | Simplex transfer |
| XXIV 4 | lj | WRONG → FIXED | hard_proper() 60-67 | the feasts go to the next vacant ferias; the 2027 queue now ends on 23 Dec 2027 |
| XXIV 5 | lj | N.A. | | St John Baptist / Peter and Paul not in the octave in 2027 (no code exception: latent) |
| XXIV 6 | lj | OK | celebrable() Ash Wednesday | |
| XXIV 7 | lj | WRONG → FIXED | hard_proper() k = 48; 2027-05-15 | Conversio S. Augustini → 9 Sep 2027 (first vacant day in the queue) |
| XXIV 8 | lj | WRONG → FIXED | hard_proper() k = 46 | B. Albert of Bergamo → 17 Jul 2027 |
| XXIV 9 | lij | question | | Nomen B. Mariæ (named here and in § XI n. 2, § XXV n. 8) is in neither calendar1909.txt nor mov9(): Q7 |
| XXIV 10 | lij | WRONG → FIXED | OCTSHIFT9, octday_shift9(), octaves9(); St Vincent 6 Apr 2027, octave day 13 Apr | |
| XXIV 11, 12, 14, 15 | lij-liij | NOT IMPL. | | Simplex and three-lesson transfers (15 days) |
| XXIV 13 | lij-liij | WRONG → FIXED | seats9() Annunciation 2027-04-05; pending.sort() Apostles > Saints of the Order > TD with octave | |
| XXIV 16 | liij | OK / FIXED / NOT IMPL. | free-day test; All Souls now not vacant (2027-11-02) | days destined for a Homily or Historia not treated as impeded |
| XXIV 17 | liij | NOT IMPL. (no case in range) | every Duplex and Totum Duplex of the calendar is placed somewhere in 2027 (the last on 23 Dec 2027) | when the year has no vacant feria left, simple octave days, then Simplex feasts, then a Memoria: not coded. Q8 |
| XXV 1-2 | liv | OK | vpair9() | |
| XXV 3 | liv | OK | vpair9() TD-TD, Joseph's ruling 7; 2027-07-25 (as Ordo 1916) | Ordo 1913 differs (Anne had lost II Vespers to a local 1st-class feast) |
| XXV 4 | liv | OK / NOT IMPL. | XN4_9 | Sacred Heart concomitance: Sacred Heart is interim (2027-06-04) |
| XXV 5-8 | liv-lv | OK | xlevel9() with rulings 8-9 | |
| XXV 9 | lv | OK | 2027-04-04: I Vespers of the Annunciation with the Memoria of the octave; 2027-06-03 | |
| XXV 10-11, 13-14 | lv-lvj | OK | _chain9(), ps_from; Ordo 1913 agrees on every matched day (4 form differences are weekday cases) | |
| XXV 12 | lvj | OK / WRONG → FIXED | vpair9() 'sun'; the Sunday's Memoria at the Saturday Vespers before a Sunday feast: v1mem_post9() | 26 Saturdays |
| XXV 15 | lvj | OK / NOT IMPL. | 'splitsun'; the Historia-responsory clause not wired | |
| XXVI-XXXI | lvj-lx | N.A. | | Patron, Dedication, Title, relics, local feasts: no local calendar (TODO § 4) |
| XXXII x0 | lx | WRONG → FIXED | v1mem_post9() (Saturday); interim Sundays at Lauds (main) | Memoria of resumed post-Epiphany Sundays: NOT IMPL. (Q5) |
| XXXII 2 | lx | WRONG → FIXED | feriamem9(): Rogation days 2027-05-03, 04 | Advent and Lent OK |
| XXXII 3-5 | lx-lxj | OK | | |
| XXXII 6 | lxj | NOT IMPL. | | several Memoriae from one Common: the rota of antiphons and versicles is not applied |
| XXXII 7 | lxj | OK | vot_entries9() | |
| XXXII 8 | lxj | WRONG → FIXED | lauds(), vespers(): Lent and Passiontide Sundays; memorder9() | Low Sunday: Q3 |
| XXXII 9 | lxj | OK / WRONG (interim) | memoria_row(); interim days 2027-04-17 (Vespers before a TD) and 2027-05-08 (after the Ascension) still show the Cross | goes away when those Offices are built |
| XXXII 10 | lxj | NOT IMPL. | | Little Office |
| XXXII 11 | lxij | OK | votive9() St Francis; order FIXED (§ XXXIII n. 2) | |
| XXXIII 1 | lxij | OK | hi_lo9(), _mprio9() | |
| XXXIII 2 | lxij | OK / FIXED | votive9() order; "prima Memoria ... de eo, de quo fiet Officium die sequenti" only partly (a three-lesson feast tomorrow is sorted, not first) | |
| XXXIII 3 | lxij | WRONG → FIXED | memorder9() | |
| XXXIV | lxij | OK | E['oratio'], _v1oratio | |
| XXXV | lxij-lxiij | NOT IMPL. | 2027-10-27 (Vigil of SS. Simon and Jude) had been titled "Feria Quarta"; now a transferred Duplex (allowed: n. 2) | vigils with their own Homily not built |
| XXXVI | lxiij | N.A. | | time of Matins, Pretiosa after Prime |
| XXXVII | lxiij | NOT IMPL. | | Little Office of Our Lady |
| XXXVIII 1-7 | lxiij-lxiv | NOT IMPL. | | Litanies after Compline, Confiteor and Miserere prostrate, prostrations super formas: no rubric note in the build |
| XXXIX x0-2 | lxiv | OK | ferial Preces at Lauds, little Hours, Vespers (2026-12-19); Paschaltide only Prime and Compline | |
| XXXIX 3 | lxiv | NOT IMPL. | | no Preces at None on Saturdays and on vigils of nine-lesson feasts (outside Lent): not checked in code |
| XXXIX 4 | lxiv | OK | preces9(), ordpost9() (ruling 6) | |
| XXXIX 5-6 | lxiv | N.A. | | |
| XXXIX x6-x16 | lxv | WRONG (not fixed) | every prayer ends "Per Dóminum." (2026-11-12 Vespers) | Prayers before a commemoration and the last prayer should have the long conclusion; intermediate prayers "Per Christum Dóminum nostrum" (x8-x12). Q9 |

Not in the Rubricæ generales (they are in the Ordinarium, the Psalter and the feasts):
- Hymn doxologies (dox9, hy9t, octx9): not re-audited.
- Paschaltide Alleluias (alla9, tp): OK on the days looked at.
- The Pretiosa (gospel9, p. 300): OK as coded; ruling 4 says re-check.
- The ending of the Hours (conclusio9): not re-audited.

---------------------------------------------------------------------------------------------------------------------------
## Fixes made in tools/b09/build.py (each commented in the code with the rubric and page)

| fix | rubric | example days |
|---|---|---|
| MEMAT9 / mem_at9: Hours of 26 Memoriae from their pages; never at II Vespers | § XII x0 p. xliij; feasts' pages (v1 pdf 912-1016, 777-810; v2 pdf 948-1111) | 2026-11-11 (Menna), 2027-10-13/14 (Callistus), 2026-12-01/02 (Bibiana) |
| v1mem_post9: tomorrow's I-Vespers Memoriae at any Vespers | § XII; Ordo 1913, 8 and 11 Jun | 2027-06-08, 06-11, 07-09, 09-30 |
| v1mem_post9: the Sunday's Memoria at the Saturday Vespers before a Sunday feast | § XXXII n. 1 p. lx; Ordo 1913, 12 and 19 Jul | 26 Saturdays (2026-11-07 .. 2027-11-20) |
| memorder9: Memoria of the Cross, then Our Lady's Sunday Memoria, after all others | § XXXIII n. 3 p. lxij | 14 Sundays (Lauds) |
| Memoria of Our Lady on Lent and Passiontide Sundays | § XXXII n. 8 p. lxj; Ordo 1913, 23 Feb, 9 and 16 Mar | 2027-02-14, 21, 28, 03-14, 21 |
| fmat9: Te Deum by rank | § XV n. 1 p. xlv; § XIV n. 2; § XIII n. 4 | 34 Duplex days 2027-01-25..03-20; 2026-11-10 |
| flittle9: Quicumque on a Duplex Sunday | § XV n. 2 p. xlv; Ordo 1913, 23 Nov | 14 Sundays |
| flittle9: Alleluia note for feasts within solemn octaves | § XXII n. 2 p. xlix | 21 days, e.g. 2026-11-03..06, 2027-08-17..20 |
| interim Sunday feasts: the Sunday's Memoria at Lauds, not Our Lady's | § XXXII n. 1, 8 | 2027-04-18, 06-06, 10-03 |
| Anniversaries: a note, not a Memoria; they do not impede the votive Office | § XXXII (list of Memoriae); Ordo 1913, 5 Sept and 10 Nov | 2026-11-10, 2027-02-04, 07-12, 09-05, 11-10 |
| feast_day / others: three-lesson feast yields to the Tuesday/Thursday/Saturday votive Office | § XIII n. 6, 9 pp. xliii-xliv | none in range (see § VI) |
| sunpriv9: privileged feasts on Sundays | § III n. 5 p. xxxix | 2027-03-06..03-16 (St Thomas 7 Mar; the transferred feasts move up) |
| celebrable: Low Sunday impedes | § III n. 3; § XXIV n. 2; Ordo 1913, 30 Mar; Ordo 1916, 30 Apr | 2027-04-04, 04-08 |
| seats9: Annunciation and St Joseph to their fixed seats | § XXIV n. 13 p. lij; Ordo 1913, 31 Mar and 2 Apr | 2027-04-05, 06, 07 |
| OCTSHIFT9: the octave goes with a transferred feast | § XXIV n. 10 p. lij | 2027-04-06..13 |
| transfer order | § XXIV n. 13 (x13) p. liij | the order of the transferred feasts in 2027 |
| hard_proper k = 46, 48, 60-67 | § XXII n. 2, § XXIV n. 7, 8; § XXIII, § XXIV n. 4 | 2027-05-13, 05-15, 05-28..06-03, and the transferred feasts after them (to 2027-12-23) |
| Ascension octave eve: a capitulo de sequenti, no Cross | § XXII n. 10 p. l; § XXXII n. 9 | 2027-05-12 |
| All Souls is no vacant feria | § I n. 3; § XXIV n. 16; Ordo 1913, 3 Nov | 2027-11-02 (it would otherwise have received a transferred feast) |
| feriamem9: Rogation days | § XXXII n. 2 p. lx; Ordo 1913, 28-29 Apr | 2027-05-03, 04, 05 (Lauds) |

Every changed day file was compared with HEAD (tools/check/office09_days.py facts before and after, plus a per-Hour diff).
Each change falls under one of the fixes above. The one other kind of change: the Constitutions read at the Pretiosa. They are
numbered by the count of Constitution days, so they shift when a day's Pretiosa changes between Gospel and Constitutions (e.g. 2027-12-23).

### Changed day files (data/office1909, compared with HEAD; every file falls under a fix above)

234 day files and common.json changed. By kind of change (a day can be in more than one):
- **Vespers memoriae** (120): 2026-11-07 2026-11-10 2026-11-11 2026-11-13 2026-11-14 2026-11-21 2026-11-23 2026-11-24 2026-11-26 2026-11-27 2026-11-29 2026-12-01 2026-12-02 2026-12-06 2026-12-07 2026-12-10 2026-12-11 2027-01-15 2027-01-16 2027-01-17 2027-01-18 2027-01-19 2027-01-22 2027-01-23 2027-01-24 2027-01-25 2027-01-26 2027-01-27 2027-01-28 2027-01-29 2027-02-04 2027-02-05 2027-02-06 2027-02-08 2027-02-09 2027-02-11 2027-02-20 2027-02-21 2027-03-06 2027-03-09 2027-03-10 2027-03-21 2027-04-07 2027-04-10 2027-04-11 2027-04-13 2027-04-18 2027-04-24 2027-05-01 2027-05-03 2027-05-04 2027-05-11 2027-05-12 2027-05-14 2027-05-24 2027-05-30 2027-06-08 2027-06-11 2027-06-12 2027-06-13 2027-06-14 2027-06-24 2027-07-03 2027-07-09 2027-07-12 2027-07-16 2027-07-22 2027-07-24 2027-07-29 2027-07-30 2027-07-31 2027-08-01 2027-08-07 2027-08-14 2027-08-21 2027-08-26 2027-08-28 2027-08-31 2027-09-04 2027-09-05 2027-09-06 2027-09-08 2027-09-10 2027-09-15 2027-09-16 2027-09-18 2027-09-25 2027-09-30 2027-10-04 2027-10-05 2027-10-09 2027-10-10 2027-10-11 2027-10-13 2027-10-14 2027-10-15 2027-10-21 2027-10-22 2027-10-23 2027-10-24 2027-10-26 2027-11-06 2027-11-09 2027-11-11 2027-11-13 2027-11-20 2027-11-23 2027-11-24 2027-11-26 2027-11-27 2027-11-29 2027-11-30 2027-12-02 2027-12-06 2027-12-07 2027-12-08 2027-12-10 2027-12-13 2027-12-16 2027-12-22
- **office (precedence/transfer)** (41): 2027-03-07 2027-03-11 2027-03-15 2027-03-16 2027-04-04 2027-04-05 2027-04-06 2027-04-08 2027-04-12 2027-05-13 2027-05-15 2027-05-28 2027-05-29 2027-05-31 2027-06-01 2027-06-02 2027-06-03 2027-06-07 2027-06-15 2027-06-16 2027-06-17 2027-06-21 2027-06-25 2027-06-28 2027-07-08 2027-07-10 2027-07-17 2027-09-09 2027-09-11 2027-09-13 2027-10-16 2027-10-20 2027-10-25 2027-10-27 2027-11-10 2027-12-01 2027-12-09 2027-12-11 2027-12-14 2027-12-17 2027-12-23
- **Te Deum** (35): 2026-11-10 2027-01-25 2027-01-27 2027-01-28 2027-01-29 2027-02-01 2027-02-02 2027-02-05 2027-02-06 2027-02-08 2027-02-09 2027-02-11 2027-02-12 2027-02-13 2027-02-15 2027-02-16 2027-02-17 2027-02-18 2027-02-22 2027-02-23 2027-02-24 2027-02-25 2027-02-27 2027-03-01 2027-03-02 2027-03-03 2027-03-04 2027-03-06 2027-03-08 2027-03-09 2027-03-10 2027-03-13 2027-03-17 2027-03-18 2027-03-19
- **Alleluia note (solemn octave)** (21): 2026-11-03 2026-11-04 2026-11-05 2026-11-06 2027-06-30 2027-07-01 2027-07-05 2027-08-09 2027-08-17 2027-08-18 2027-08-19 2027-08-20 2027-09-01 2027-09-02 2027-09-03 2027-10-06 2027-10-07 2027-10-08 2027-11-03 2027-11-04 2027-11-05
- **Vespers form/of** (21): 2027-03-06 2027-03-09 2027-03-10 2027-03-14 2027-03-21 2027-04-07 2027-04-17 2027-04-18 2027-05-12 2027-05-14 2027-05-30 2027-06-06 2027-06-13 2027-06-14 2027-06-20 2027-06-27 2027-07-07 2027-09-12 2027-10-19 2027-10-26 2027-12-16
- **Lauds memoriae** (16): 2026-11-10 2027-02-04 2027-02-14 2027-02-21 2027-02-28 2027-03-14 2027-03-21 2027-04-13 2027-04-18 2027-05-03 2027-05-04 2027-05-05 2027-06-06 2027-07-12 2027-09-05 2027-10-03
- **Quicumque** (14): 2026-11-22 2027-05-02 2027-05-09 2027-06-13 2027-07-11 2027-07-18 2027-08-01 2027-08-08 2027-08-29 2027-09-05 2027-09-19 2027-09-26 2027-11-07 2027-11-14
- **Lauds order** (14): 2026-11-29 2026-12-06 2026-12-13 2027-01-24 2027-04-07 2027-04-27 2027-06-20 2027-06-27 2027-09-12 2027-10-17 2027-10-31 2027-11-28 2027-12-05 2027-12-12
- **Vespers order** (1): 2027-04-17

Browser check (tools/check/office_page.py, 1909 Office, 390x844 and 1300x900, every Hour; SITE=http://127.0.0.1:8793, under
flock /tmp/browser.lock):
- the 207 days changed by the first set of fixes: 3,312 pages, problems: 0;
- the 64 days changed by the last fixes (Rogation days, Vigil of Pentecost, Alleluia note): 1,024 pages, problems: 0.

office_page.py was given an env option, RITES=1909, so that only one Office is checked.

---------------------------------------------------------------------------------------------------------------------------
## Open questions for Joseph (with citations)

Q1. **Paschal form.** Settled by the rubric (§ II; § X n. 2): one Nocturn from Easter to the Saturday before Trinity for all feasts. The vol. 1
    Paschal lessons j-iij (and their responsories) must be read for the 28 days listed under "rule: PT-form" (and the days placed by
    transfer). Until then: (a) keep the summer form (wrong form, right texts), or (b) show the one-Nocturn form with "Lectiones in
    præparatione"? The build has the one-Nocturn branch ready (fmat9, tp and not E['_full']).
Q2. **Memoriae within the octaves of the Ascension and Trinity.** § XXII n. 3 (p. xlix): "exceptis Octavis Ascensionis et Trinitatis, in quibus
    de supradictis Memoria non fit"; § XIII n. 7 and § XII n. 2 (omitted "usque ad eorum Octavas inclusive"). But the Ordo 1913, 19 May
    (within the Trinity octave), has "In L. m. Trin. et S. Pudentianae V." The build keeps the Memoriae (2027-05-10 Gordian, 05-12 Nereus,
    05-25 Urban, M. Magd. de Pazzis). Rubric or Ordo?
Q3. **Low Sunday, Memoria of Our Lady.** § XXXII n. 8 gives it on every Sunday "quando de Dominica agitur". The Ordo 1916, 30 Apr has only
    "In L. m. Cruc. per Ant. Crucifixus". The build gives both (2027-04-04).
Q4. **A Simplex feast or an octave day on a Sunday** (§ III n. 2, "cum solemnitate Dominicæ"): Quicumque at Prime? The Ordo 1913, 28 Dec
    (Innocents, Simplex, Sunday) has "Q."; 6 Jul (Octava Apostolorum, Sunday) prints none. Cases: 2026-11-08, 2027-08-22 (solemn octave days).
Q5. **Sundays after Trinity beyond the 22nd and the resumed Sundays after Epiphany** (§ III n. 7: "vide in Breviario in Rubrica post Dominicam
    xx. et xxj."): the rubric page in the Temporale must be read (eye check). The Ordo 1913 numbers them "XXV. P. O. T. (V. p. O. E.)".
Q6. **St Thomas on Lent IV Sunday, 7 Mar 2027**: does his feast print its own I-Nocturn lessons (v1 pdf 1038-1046)? If not, § X n. 6: "In
    Quadragesima vero legentur Lectiones notatæ pro primo Nocturno Dominicæ".
Q7. **Nomen B. Mariæ**: named in § XI n. 2, § XXIV n. 9 and § XXV n. 8, but not in the build's calendar or movable feasts. Where and on which day
    does the 1909 book print it? (And ruling 13, Patrocinium B. M. V. "following the Ordo 1913": still to be added; the second Sunday of
    November 2026 is the octave day of All Saints.)
Q8. **Feasts that find no vacant feria by the end of a year** (§ XXIV n. 17: simple octave days, then Simplex feasts, then a Memoria on the
    proper day). No case in 2027: the last transferred feast lands on 23 Dec 2027. Note that Advent ferias, Ember days and days within the
    Conception octave now receive transferred feasts (vacant ferias by n. 16). Implement n. 17 before 2028?
Q9. **Conclusions of prayers** (§ XXXIX x8-x14, p. lxv): every prayer is printed "Per Dóminum." (as the book abbreviates). Write out the long
    conclusion for the first and last prayer and the short one for intermediate ones (in choir each commemoration has its own
    Orémus)? Which prayer is "intermediate" in the Dominican commemorations needs your reading of x8-x14.
Q10. **St Menna (TODO § 1).** The TODO said "I Vespers and Lauds". The book says "In Laudibus Memoria S. Mennæ Martyris" (v2 pdf 1051-1057),
    and the Ordo 1913 and 1916 (10-11 Nov) agree: **Lauds only**. Built so. Callistus and Remigius: I Vespers and Lauds (v2 pdf 966; Ordo
    1913, 30 Sept, 13 Oct).
Q11. **S. Joseph, 11 Feb (rank Memoria)**: the 11 Feb unit (v1 pdf 983-989) prints "Ante alias quascumque Memorias, fiat Memoria de S. Joseph". In
    which Office is that, and at which Hours? Left at Lauds only (never II Vespers, § XII). Eye check.
Q12. **Octave day of St Andrew**: the book says "MEMORIA IN I. VESP. ET LAUD." (v1 pdf 787-788); built so. The Ordo 1913 (7 Dec, a Sunday)
    has it also at the Sunday's Vespers and at Lauds on 8 Dec. Presumably that is the 1913 Sunday case; please confirm.

## Eye checks (pdf pages for the lead)
- The 26 Memoria rubric lines used in MEMAT9 (pages in the code). They are machine-read labels, and they agree with the Ordo 1913 where it has the case.
- vol. 1 pdf 1038-1046 (St Thomas, I Nocturn lessons: Q6); v1 pdf 983-989 (S. Joseph, 11 Feb: Q11).
- Temporale rubric after Dom. XXI/XXII post Oct. Trin. (Q5).
