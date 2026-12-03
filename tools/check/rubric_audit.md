# Rubric-by-rubric audit of the Mass (3 Dec 2026)

Sources: Missale O.P. 1939 (M39; text layer tools/orat39/m39lin.txt, printed pages given), rubrics.html ids; Missale O.P. 1965
(M65) Rubricae generales, tools/cal60/m65_rubricae_ocr.txt ("R." = O.P. number).
Method per paragraph: does it change what the site shows? -> code that implements it -> test date(s) (browser runs under
`flock /tmp/browser.lock`; tools in tools/handoff/scratch/rubric_audit/: probe.py, yr.py, extract.py, ordorefs.js) ->
verdict. Day-by-day data of 2027 from tools/check/out/year2027_<cal>.jsonl (year_check.py) were re-read for this audit.
The engine was also run in node (js/mrank.js `day()`) for dates outside 2027.

Verdicts: **OK** / **WRONG** (site vs rubric) / **NOT IMPL.** / **N.A.** (does not change what the site shows).
Nothing was fixed; proposed changes are in the notes. "Low" = the Low Mass form (`ordo=low`), "conv" = Conventual.

Functions (js/app.js unless noted): rubricsOf, teDeumDay, credoDay, ownFeriaMass, prefaceOf/seasonPreface, massColor/color39,
prescribed/prescribed0/memoriasOf/seasonPrayers, lastGospelOf39, kyriale39/autoKyriale; js/mrank.js day(), officeOf,
requiemRules39, votiveRules39, omnipotensDay, anniversaries, houseTitle, dayFacts.

---------------------------------------------------------------------------------------------------------------------------
## 1. Rubricae generales Missarum (M39 pp. 46-57)

| id | page | verdict | evidence (function; test date) | note |
|---|---|---|---|---|
| prooemium | 46 | OK | mrank.js day(): Mass by the Office of the day; votives and Requiems in the side panels | |
| tit-i-1 | 46 | OK | mrank.js officeOf (occurrence/transfer from the Kalendarium) | precedence itself is from the Breviary/Ordo 1944 (mrank.js header) |
| tit-i-2 | 46 | OK | prescribed0 "Doubles: only the Memoriae"; 2027-01-21 S0121 1 prayer, 2027-01-14 S0114 2 (memoria) | |
| tit-i-3 | 46 | WRONG (minor) | prescribed0 -> seasonPrayers; 2027-06-17 Pent4 (feria) shows 2 prayers | "tres saltem Orationes": where the 3rd is "ad libitum" ('lib') the select defaults to "None", so the page shows 2. Proposed: show the 3rd-prayer slot as required ("choose one") or default to a fixed prayer Joseph picks (Question Q1) |
| tit-ii-1 | 46 | OK | credoDay (octaves of Christmas, Epiphany, Easter, Ascension, Pentecost, Corpus Christi, Sacred Heart); 2027-05-12 B. Joanna in the Ascension octave: Credo | |
| tit-ii-2 | 46 | OK | mrank.js day() octs/pushC (Ordo 1944 order) | refers to the Breviary; follows Ordo 1944 |
| tit-ii-3 | 46 | OK | prescribed0 (octave day of solemn octave: only memoriae); 2027-01-13 EpiOct 1 prayer; 2027-05-25 Pent1 (simple oct.) 3 | |
| tit-iii-1 | 46 | WRONG | mrank.js day(); node 2023-12-24 (Sunday = Vigil of Christmas): masses = Dec24 only | Vigil in choir is right, but see III.4: the Sunday Mass outside choir and its memoria at private Masses are missing |
| tit-iii-2 | 46 | OK | prescribed0 Quad6 []; Pasc1 2027-04-04: 1 prayer | |
| tit-iii-3 | 46 | OK | mrank.js o.resume; 2027-08-26 Pent14 resumed on Thu (one conventual Mass), Preface Communis, no Gloria | |
| tit-iii-4 | 46-48 | WRONG | (a) 2027-07-28 S0728b Low: feast + memoria + A cunctis, NO memoria of the resumed Sunday Pent10 (same as conv). (b) node 2023-12-24: no "extra Chorum Missa de Dominica" (Adv4). (c) node 2016-05-01 (Dom. IV post Oct. Paschae = Pasc5 impeded by SS. Philip & James): masses = S0511 only, no Pasc5 outside choir | (a) "Missae autem privatae ... aut de Officio diei cum Memoria Dominicae aut de ipsa Dominica cum Memoria Officii diei" (Ordo 1944, 24 Jan.: "aut de festo cum 2-a Or. Dom."). (b) "Si in Dominica IV Adventus evenerit Vigilia Nativitatis Domini, in Choro dicitur Missa Vigiliae, extra Chorum Missa de Dominica proprio ritu" (also p. 16: "fiet Memoria Dominicae in Missis privatis"). (c) "Missa Dominicae IV post Oct. Paschae impeditae ipsa die Dominica dicitur extra Chorum". Proposed in mrank.js day(): `if (t.kind==='sunday' && win.key!==t.key && (vigil&&vigil.key==='Dec24' \|\| t.key==='Pasc5' \|\| sunday cannot be resumed)) add(t.key,'Outside choir: the Sunday')`. Resolution of (a) = general private-Mass fix below (VIII.2) |
| tit-iv-1 | 46 | OK | mrank.js day() feria branch: Sunday Mass, weekly votives; 2027-06-17 | St Thomas Wednesday votive: see V.1 |
| tit-iv-2 | 46 | WRONG | mrank.js day() twoMass; memoriasOf. 2027-02-22: conv OK (Quad2m in choir, S0222 outside, each without the other). Low S0222: only the feast's prayer; Low Quad2m: no memoria of S0222 | "Missae autem privatae ... aut de Feria vel Vigilia cum Memoria Officii diei; aut de Officio diei cum Memoria Feriae vel Vigiliae et ultimo Evangelio Feriae". The last Gospel of the feria at Low is right (lastGospelOf39: S0222 -> Jn 8:21-29). Cause: mrank.js marks these commemorations `privateOnly` (correct), but memoriasOf() drops every privateOnly commemoration at every form, and returns [] for the feria Mass (`if (r.twoMasses && state.key !== r.office.key) return []`). Proposed: in memoriasOf, when `state.ordo === 'low'` keep privateOnly commemorations, and for the feria/vigil Mass at Low add 'm:'+r.office.key |
| tit-iv-3 | 48 | OK (conv) / WRONG (Low, as IV.2) | 2027-09-17 EmbFriSept in choir, S0917 outside | Ember day + vigil 2027-09-20 S0920v not in 2027 test; Ordo 1944 20 Sept. rule coded in prescribed0 |
| tit-iv-4 | 48 | OK (conv) / WRONG (Low) | 2027-04-25, 05-03, 05-04, 05-05: two conventual Masses; Low S0503 last Gospel Lk 11:5-13 (lastGospelOf39) but only 1 prayer | "Memoria Feriae (vel Vigiliae) et ultimum Evangelium Rogationum dicitur in omnibus Missis privatis": the memoria is missing at Low (same cause as IV.2). 25 Apr 2027 last Gospel: open question in year2027_report |
| tit-iv-5 | 48 | NOT IMPL. | - | one conventual Mass for want of friars: no option (see IV.6) |
| tit-iv-6 | 48 | NOT IMPL. | - | "In Ecclesiis ... una tantum Missa conventualis": the Ordo 1944 always prints "Ubi habetur unica Missa conv."; no Options switch. Low priority |
| tit-v-1 | 48 | WRONG (partly NOT IMPL.) | mrank.js day() l. 800-805; 2027-06-17 Thu: C62s, C64s; 2027-09-07 Tue: C64dom; Fri C51cruc; Gloria rules in rubricsOf | Missing: "Feria IV de S. Thomae Aquinate" (the Mass of 7 March, p. 39* heading "Feria IV de S. Thoma Aquin., die 7 Martii"). Proposed: `if (d.getDay() === 3) add('S0307', 'Votive: St Thomas Aquinas')` + treat it as a weekly votive in rubricsOf (Gloria outside Septuagesima, Credo by credoDay) and prefaceOf (St Thomas Preface p. 137). Also not offered: Friday "pro Fratribus mortuis illo anno" and "de S. Vincentio (semel in mense)" (by custom of the Province: low priority) |
| tit-v-2 | 48 | OK | votiveRules39 privata; node: 2027-01-28 Duplex N, 2027-02-03 III lect. Y, 2027-12-17 Ember/17-23 Dec N, 2027-04-13 Semid. Y | |
| tit-v-3 | 48 | OK | votiveRules39 sponsis (C110s); 2027-06-20 Sunday N; 2027-12-17 "in the closed time only with the leave of the Ordinary" | the "Oratio pro Sponsis sub unica conclusione" on barred days is not offered (NOT IMPL., minor) |
| tit-v-4 | 48 | OK (permission) / NOT IMPL. (rite) | votiveRules39 gravis | the permission is shown; the rite of such a Mass (Gloria even on ferias IX.2, Credo XIV, one prayer VIII.3, solemn Preface tone XV.2) has no form on the site |
| tit-v-5 | 49 | NOT IMPL. | grep: no 1939 code for the Pope's anniversaries | README already lists it; 1960 has it (mrank60.js unica, R. 411). RULINGS "Both calendars, same features" |
| tit-v-6 | 49 | NOT IMPL. | as V.5 | Oratio pro Episcopo on the bishop's anniversary: 1960 only (mrank60.js DIOC proEp) |
| tit-v-7 | 49 | N.A. | | follows V.5-6 |
| tit-v-8 | 49 | OK | votiveRules39 cantata; 2027-01-28 Duplex N; 2027-12-17 Ember Y | |
| tit-v-9 | 49 | OK | dayFacts v.oneMass (Candlemas, Litanies) | |
| tit-vi-1 | 49 | OK | mrank.js day(): S1102, S1102_2, S1102_3 (2027-11-02) | |
| tit-vi-2 | 49 | OK | requiemDay/omnipotensDay/anniversaries; 2027-06-16 weekly Requiem (first free day: 13 Sun, 14 Duplex, 15 III lect.); 2027-12-17 Omnipotens; 2027-02-04 Anniversary as 2nd conv. Mass | |
| tit-vi-3 | 49 | OK | requiemRules39 funeral; 2027-01-01 "allowed"; panel rows link C114o | |
| tit-vi-4 | 49 | OK | requiemRules39 funeralPriv; 2027-06-20 Sunday N | |
| tit-vi-5 | 50 | OK | requiemRules39 third (anticipate/transfer noted) | |
| tit-vi-6 | 50 | OK | requiemRules39 founded | |
| tit-vi-7 | 50 | OK | requiemRules39 cemetery | |
| tit-vi-8 | 50 | OK | requiemRules39 dailySung/dailyLow; 2027-12-17 Ember: sung Y, low N; 2027-01-28 Duplex N/N | the daily Requiem's own prayers: see XII.5 |
| tit-vi-9 | 50 | NOT IMPL. | requiemRules39 ignores the "exp" (Exposition) circumstance chosen on the page | minor: Requiem barred "toto expositionis tempore" |
| tit-vii-1 | 50 | OK | mrank.js houseTitle (Title of the house's church, one sung Mass) | patron of the place: only with a diocese |
| tit-vii-2 | 50 | N.A. | | concourse of people, the Ordinary judges |
| tit-vii-3 | 50 | NOT IMPL. | | external solemnity on the following Sunday (Ordo 1944 4 Aug. note for St Dominic/Rosary confraternities). Low priority |
| tit-vii-4 | 50 | OK | mrank.js day() bar4; 2027-06-05 S0605b offered | |
| tit-vii-5 | 50-51 | OK | mrank.js day() bar5; 2027-01-02 S1227/S1228; 2027-07-03 S0629 | |
| tit-vii-6 | 51 | N.A. | | |
| tit-viii-1 | 51 | OK | mrank.js pushC order (Sunday, feria, octaves, feasts, BVM, memoriae), from Ordo 1944 | |
| tit-viii-2 (VIII.1) | 51 | OK | prescribed0 `mem.high`; 2027-01-17 Epi2 + Duplex St Anthony: 2 prayers | |
| tit-viii-3 (VIII.2) | 51 | WRONG (Low) | mrank.js privateOnly (correct for conv/sung); memoriasOf drops privateOnly at every form. 2027-01-03 Holy Name (I cl.) Low: 1 prayer, no memoria of B. Zedislava / Innocents; 2027-03-19 St Joseph Low: 1 prayer | "Sed de his omnibus Memoria fit tantum in Missis privatis" (Ordo 1944, 2 Jan.: "In Missa m. B. Stephanae ... In Missa conv. et cant. omitt."). Same fix as IV.2. Palm Sunday / Vigil of Pentecost "nihil fit": OK (prescribed0) |
| tit-viii-4 (VIII.3) | 51 | N.A. / NOT IMPL. | | only for solemn votives and impeded I-class feasts with concourse (no such form) |
| tit-ix-1 | 51 | OK (rubric) / WRONG (text) | Introit: Gloria Patri omitted Passiontide de Tempore (2027-03-15 Quad5m OK) and in Requiems | Text bug found in passing: the said Introit text shows "in s'aecula" (2027-01-19 S0118, 2023-12-24 Dec24): gabcText() strips `<sp>'ae</sp>` to "'ae". 180 gabc files have it. Proposed in gabcText before the tag strip: `.replace(/<sp>'(ae\|æ)<\/sp>/g, 'ǽ').replace(/<sp>(ae\|æ)<\/sp>/g, 'æ')` (and the same for `'oe`/`oe`) |
| tit-ix-2 | 51 | OK | teDeumDay / ownFeriaMass / rubricsOf; 2027-01-30 Semid. in Septuagesima no Gloria; 2027-02-03 III lect. none; 2027-07-28 Pent10 resumed on a Semid.: Gloria; Quad6h/Quad6s Gloria; weekly votives outside Septuagesima | |
| tit-x-1 (preamble) | 51 | OK | prescribed0 (as many as at Lauds); 2027-01-24 7a: 4 prayers | |
| tit-x-2 (X.1 a-h) | 51-52 | OK (a-g) | prescribed0/seasonPrayers; Advent 2027-12-23; 2 Jan-12 Jan Deus qui salutis (2027-01-07); 4 Jan pro Papa (2027-01-04); Paschaltide de Cruce (2027-05-04); Sept.-Lent Deus qui caritatis; vigils printed (Jan5a); Palm Sunday/Vigil Pent. one prayer; votive Office memoria (memoriasOf vot); h) Ember/feria in choir | 'lib' default: see I.3 |
| tit-x-3 (X.2) | 52 | N.A. | | prayer on the priest's ordination anniversary: personal option |
| tit-x-4 (X.3) | 52 | N.A. | | imperata of the Ordinary: not knowable (1960 has the bishop's) |
| tit-x-5 (X.4) | 52 | N.A. | | order of imperata |
| tit-x-6 (X.5) | 52 | NOT IMPL. | moreControls offers a choice only at 'lib' | extra prayers ad libitum at private Masses (odd number, max 7). Optional; low priority |
| tit-xi-1 | 52 | OK | probe 2027-02-22: "Orémus" before 1st and 2nd only; Secret "Dómine exáudi" (ordo.js) then "Orémus" before 2nd | |
| tit-xi-2 | 52 | OK | data: canon() in tools/audit/apply_fixes.py (each conclusion read on the scan) | |
| tit-xii-1 | 52 | OK | C114o/C114a one prayer; C114s three | |
| tit-xii-2 | 52 | NOT IMPL. | ORATIONS.C114o has only "Deus, cui proprium" | no choice for Pope ("Deus, qui inter summos"), bishop/priest ("Deus, qui inter apostolicos ... pontificali/sacerdotali") |
| tit-xii-3 | 53 | NOT IMPL. | panel row "3rd, 7th and 30th day" links C114o with "Deus, cui proprium" | the rubric's prayer is "Quaesumus Domine, ut animae" (or as for the day of death for Pope/bishop/priest). The panel text says "With the proper prayers for those days" but the Mass shown has the day-of-death prayer: WRONG in effect |
| tit-xii-4 | 53 | NOT IMPL. | | private Requiem for one (Inclina / Quaesumus pro tua + Deus veniae + Omnipotens qui vivorum) |
| tit-xii-5 | 53 | NOT IMPL. | | daily Requiem for all (Fidelium Deus + 2) / for several / unknown: no such Mass key; the panel's "daily Mass for the dead" has nothing to open with these prayers |
| tit-xii-6 | 53 | OK | prescribed0 C114s -> defPM, d38 | |
| tit-xii-7 | 53 | OK | prescribed0 S1113 (Feb defPM, Jul defMis, else defFr) | |
| tit-xii-8 | 53 | N.A. | | |
| tit-xii-9 | 53 | NOT IMPL. | | All Souls funeral: prayer for the deceased under one conclusion |
| tit-xiii-1 | 53 | OK | data (masses.js) + seasonalGabc; Paschal ferias alternate verses (ruling) | |
| tit-xiii-2 | 53 | OK | Litaniis data | not re-read note by note |
| tit-xiii-3 | 53 | OK | Pent0w/Pent0s data (ruling 3 Dec) | |
| tit-xiii-4 | 53 | OK | data | |
| tit-xiii-5 | 53 | OK | data (III lect. feasts) | |
| tit-xiii-6 | 53 | OK | 2027-08-26 Pent14 on Thursday: no Alleluia | but see Q2 (XVII vs XIII.6) |
| tit-xiii-7 | 53 | OK | year.js check (no Tract outside Lent etc., 2027 both calendars clean) | |
| tit-xiii-8 | 53 | OK | data | |
| tit-xiii-9 | 53 | OK | C114s has the sequence ('se' part) | daily low Requiems: see XII.5 |
| tit-xiii-10 | 53 | OK | data/ordo.js Gospel lines | |
| tit-xiv-1 | 53 | WRONG (1 feast) | credoDay CREDO_FEAST; every weekday feast of 2027 listed and checked against the list | 2027-08-27 S. Josephi Calasanctii gets the Credo: the regex `S\. Joseph` matches "S. Josephi Calasanctii". Proposed: `S\. Joseph\b`. All other 2027 feasts agree (Doctors, OP saints, Apostles, BVM, Angels, Dedications; no Credo for St John Baptist, St Laurence, St Anne, as the list) |
| tit-xv-1 | 54 | OK | ordo.js; Secrets same number as Collects | |
| tit-xv-2 | 54 | OK | prefaceOf; 2027-02-22 S0222 Apostles; 2027-02-13 Lent; 2027-06-09 Sacred Heart octave; 2027-05-14 Ascension; Sundays Trinity; 2027-08-26 resumed Sunday Communis; Requiem proper | St Thomas and Sacred Heart inserted leaves per ruling |
| tit-xv-3 | 54 | OK | properCanon() (Communicantes / Hanc igitur) | |
| tit-xvi-1 | 54 | OK | rubricsOf dismiss = Gloria ? ite : ben; Requiescant; ordo.js blessing `if: "!req"` | |
| tit-xvi-2 | 54-55 | OK | lastGospelOf39 (year2027_report: 16 proper last Gospels checked); 2027-02-22 S0222 Low -> Jn 8 | open: 25 Apr 2027 (year2027_report Q1); the "Dominica anticipata" case not placed by mrank.js (RULINGS) |
| tit-xvii-1 | 55 | OK | Sunday Mass on ferias without Gloria/Credo | see Q2 on "uno Versu ... cum Alleluia" |
| tit-xviii-1 | 55 | N.A. | | hour of Mass |
| tit-xix-1 | 55 | N.A. | | |
| tit-xx-1 ... tit-xx-9 | 55 | N.A. | | altar furnishings |

### De coloribus (pp. 56-57; rubrics.html has one id "colores", numbers below are the Missal's)
| para | page | verdict | evidence | note |
|---|---|---|---|---|
| preamble (five colours) | 56 | WRONG | massColor: `if (/^(Adv3\|Quad4)$/.test(key)) return 'rose'` in both calendars; probe: Adv3 12 Dec 2027 and Quad4 7 Mar 2027 -> rose in 1939 | "quinque coloribus uti consuevimus, Albo, Rubeo, Viridi, Violaceo, et Nigro". Rose is 1960 only (M65 R. 122 (131): "Paramenta coloris rosacei adhiberi possunt"). Proposed: `return cal60() ? 'rose' : 'violet'` (Q3 if Joseph wants rose by custom) |
| 1 De albo | 56 | OK | massColor/color39; whole 2027 checked by title | |
| 2 De rubeo | 56 | WRONG (1 Mass) | data/masses.js S0727 "color":"white" | 27 Jul BB. Joseph, Melchior et Soc. MM. (martyrs) shown white; "In omnibus festis sanctorum Martyrum" = red. Proposed: masses.js (via its build script) S0727 color "red". Innocents: violet on a weekday, red on Sunday and on the octave day: OK |
| 3 De viridi | 56 | OK | Epi/Pent Sundays and ferias green; resumed Sunday green (2027-07-28) | |
| 4 De violaceo | 56 | OK | Advent, Septuagesima-Lent, Ember, vigils with fast, Litanies | AscVig violet follows Ordo 1944 / p. 233 although the colour list ("usque ad ... Vigiliam Pentecostes ... praeterquam in Missa Rogationum") would give white: Q4 |
| 5 De nigro | 56 | OK | Quad6f, Requiems | |
| 6 solemnissimis | 56 | N.A. | | |
| 7 processions | 57 | N.A. (Mass page) | | |
| qualitas 1-6 (vestments, dalmatics) | 57 | N.A. / NOT IMPL. | ordo.js has no dalmatic directions | the subdeacon/deacon in alb with stole on ferias (n. 4) is not described in the solemn-Mass directions; low priority |

### Summary, Rubricae generales (1939)
Rows: 93 (tit-xx-1..9 in one row; 7 + 1 colour rows). OK 55, WRONG 12 (incl. 2 "OK conv / WRONG Low" and 1 "OK rubric / WRONG text"), NOT IMPL. 12, N.A. 14 (a row that is both is counted by its first verdict).
WRONG: I.3 ('lib' default gives 2 prayers); III.1/III.4 (Adv IV = Vigil of Christmas, Pasc5 impeded: no Sunday Mass outside choir; resumed-Sunday day: no Sunday memoria at private Masses); IV.2, IV.3, IV.4, VIII.2 (private/Low Masses omit the commemorations reserved to private Masses: one bug in memoriasOf); V.1 (St Thomas Wednesday votive missing); IX.1 text ("s'aecula"); XII.3 (3rd/7th/30th day prayer); XIV (Credo for St Joseph Calasanctius); colours (rose in 1939; S0727 white).

---------------------------------------------------------------------------------------------------------------------------
## 2. Ritus servandus (M39 pp. 26-46: Praeparatio, Modus et Ritus I-XV, De quibusdam observandis I-VI, De officio ministrorum I-XX, De sacra Communione)

Method: every paragraph read against the directions that implement it (data/ordo.js, `adv` = "Full" rubrics, built by
tools/rubrics/ordo_directions.py; conditions evaluated by js/app.js holds()/dayRank()/showLine()/drawOrdo()). Browser probes
(under `flock /tmp/browser.lock`): ProprOP.ordoLinesOf(section) with `rub=full`, 1939, Conventual and Low forms, on the dates
given. Table builder: tools/handoff/scratch/rubric_audit/ritus_verdicts.py.

| id | page | verdict | evidence (function / data; test date) | note |
|---|---|---|---|---|
| praeparatio-i-1 | 26 | N.A. |  | confession and prayers before Mass (personal) |
| praeparatio-ii-1 | 26 | N.A. |  | sacristy: reading the Mass, washing the hands |
| praeparatio-ii-2 | 26 | N.A. |  | chalice prepared in the sacristy; the Low Mass page follows ii-8/9 (at the altar) |
| praeparatio-ii-3 | 26 | NOT IMPL. | data/rubtext.js only | vesting prayers (Impone, Dealba, Praecinge ...) not on the Mass page; optional, low priority |
| praeparatio-ii-4 | 26 | NOT IMPL. | as ii-3 |  |
| praeparatio-ii-5 | 26 | NOT IMPL. | as ii-3 |  |
| praeparatio-ii-6 | 26 | N.A. |  | going to the altar |
| praeparatio-ii-7 | 28 | N.A. |  | reverence on the way |
| praeparatio-ii-8 | 28 | OK | ordo.js chalice.adv[0-3] (!sac / tab / exp) |  |
| praeparatio-ii-9 | 28 | OK | chalice.adv[4-17]; Requiem: water not blessed (adv[5], varia-iv-1); probe 2027-06-16 C114a Low |  |
| praeparatio-ii-10 | 28 | OK | foot.adv[0] (Actiones nostras at the middle, secretly) |  |
| modus-p-1 | 28 | N.A. |  | note on the Missal's lettering |
| modus-i-1 | 28 | OK | foot.adv[16] |  |
| modus-i-2 | 28 | OK | foot.adv[21], [29] (no striking of the breast; tibi pater) |  |
| modus-i-3 | 28 | OK | foot.adv[33], [36] |  |
| modus-i-4 | 28 | OK | foot.adv[41-44] |  |
| modus-ii-1 | 28 | OK | rIn.adv[0-1] (Gloria Patri bow; none in Requiem), rKy.adv[0] |  |
| modus-ii-2 | 29 | OK | rGl.adv[1-3] | "et iterum ad Jesu Christe" (2nd bow) not named: trivial |
| modus-iii-1 | 30 | WRONG | collect.adv[0] (if !sac, every form): "he turns to the people by his left"; probe 2027-06-16 Low | "vertat se ad populum a sinistro latere ad dexterum corporis, id est, per eam partem, quae respicit cornu Epistolae": by his RIGHT (the side towards the Epistle corner; the site's own English of this paragraph says so). Confirmed by vii-5 and xv-2, where turning back he "versus cornu Evangelii perficiens circulum" (only possible if he turned out by the right), and by varia-ii-9 (with the tabernacle he must go to the Gospel side of the middle so as not to turn his back on it). Proposed: data/ordo.js (via tools/rubrics/ordo_directions.py) collect.adv[0] "he turns to the people by his right (towards the Epistle side)" |
| modus-iii-2 | 30 | OK | collect.adv[6-12] | "by the same way": correct once iii-1 is fixed |
| modus-iii-3 | 30 | OK | collect.adv[10] (if flect; flectamusDay = Lent ferias de Tempore, not Sundays, Maundy Thu, Holy Sat: M39 p. 105 "quotidie in Quadragesima in Missa de tempore") |  |
| modus-iv-1 | 30 | OK | collectEnd.adv[0] |  |
| modus-iv-2 | 30 | OK | gospel.adv[0-2] (no Munda/Dominus sit in Requiem) |  |
| modus-v-1 | 30 | OK | gospel.adv[14], [19] |  |
| modus-v-2 | 31 | OK | gospel.adv[25]; genuflexions inside the readings: varia-i-1 |  |
| modus-v-3 | 31 | OK | afterGospel.adv[0] if !req; app.js l. 1734 no afterGospel after a Passion |  |
| modus-vi-1 | 31 | OK | rCr.adv[1-2], [4] |  |
| modus-vi-2 | 31 | OK | rCr.adv[2-4] |  |
| modus-vii-1 | 31 | WRONG | offerDial.adv[0] "At the middle ... he turns to the people by his left" | "ut ad primum": as iii-1, by his right. Same fix in offerDial.adv[0] |
| modus-vii-2 | 31 | OK | offerDial.adv[9], offertory.adv[0-2] (no Quid retribuam in Requiem) |  |
| modus-vii-3 | 31 | OK | offertory.adv[10-12] |  |
| modus-vii-4 | 31 | OK | offertory.adv[19-23] |  |
| modus-vii-5 | 31 | WRONG (minor) | offertory.adv[24-26] (Full rubrics): "says Orate fratres aloud"; probe 2027-06-16 C114a Low | "voce mediocri dicat: Orate fratres" (also varia-v-2, ministri-xii-2). The basic line offertory.lines[8] is right ("in a moderate voice"). Proposed: "aloud" -> "in a moderate voice" in the three adv lines |
| modus-viii-1 | 32 | OK | rPf.adv[0] |  |
| modus-viii-2 | 32 | OK | rPf.adv[0], rSa.adv[0] |  |
| modus-ix-1 | 32 | OK | canon.adv[0], [2]; Pope/bishop names js/names.js, data/bishops.js (ruling 2 Dec) |  |
| modus-ix-2 | 32 | OK | canon.adv[3] |  |
| modus-ix-3 | 32 | OK | canon.adv[5], [7] |  |
| modus-ix-4 | 32 | OK | canon.adv[9] |  |
| modus-x-1 | 33 | OK | canon.adv[11] |  |
| modus-x-2 | 33 | OK | canon.adv[11], [13] |  |
| modus-x-3 | 33 | OK | canon.adv[19] |  |
| modus-x-4 | 33 | OK | canon.adv[19-23] |  |
| modus-xi-1 | 34 | OK | canon.adv[23-24] |  |
| modus-xi-2 | 34 | OK | canon.adv[26-28] |  |
| modus-xi-3 | 34 | OK | canon.adv[30-32] |  |
| modus-xi-4 | 34 | OK | canon.adv[34] |  |
| modus-xii-1 | 35 | OK | pater.adv[0], [8] |  |
| modus-xii-2 | 35 | OK | pater.adv[10] |  |
| modus-xii-3 | 35 | OK | pater.adv[10], [13] |  |
| modus-xiii-1 | 35 | OK | rAg.adv[0], communion.adv[0-4]; pax and kiss dropped in Requiems (if !req; app.js drawOrdo) and on Quad6h/Quad6s (drawOrdo filter, pp. 163, 190) |  |
| modus-xiii-2 | 36 | OK | communion.adv[11-15] |  |
| modus-xiii-3 | 36 | OK | communion.adv[16] |  |
| modus-xiv-1 | 36 | OK | communion.adv[23-25] |  |
| modus-xiv-2 | 36 | OK | communion.adv[25], post.adv[0-8], postEnd.adv[0] | turning "as before": see iii-1 |
| modus-xiv-3 | 36 | OK | post.adv[9] if sp (ORATIONS[key].sp) |  |
| modus-xv-1 | 37 | OK | postEnd.adv[0-6]; Benedicamus and Requiescant facing the altar (nogl includes Requiems) |  |
| modus-xv-2 | 37 | OK | end.adv[0-9] | Requiem: see varia-iv-1 |
| modus-xv-3 | 37 | OK | end.adv[13-19]; proper last Gospels: Rubr. gen. XVI.2 (section 1) |  |
| modus-xv-4 | 37 | OK | end.adv[22-24] |  |
| varia-i-1 | 37 | OK | rGr.adv[0-2] (adjuva, veni), collect.adv[10]; data/readings33.js "Hic genuflectitur" in Epi Gospel, Quad4w Gospel, Phil 2 (Quad6, C51cruc, S0503, S0914); Passions: HW_TEXT "Hic pausatur aliquantulum, et genuflectitur" (M39 pp. 140, 147, 155); Credo, last Gospel |  |
| varia-i-2 | 37 | OK | collect.adv[11], rGr.adv[1], [3] |  |
| varia-i-3 | 37 | OK | ordo.js genuflexion directions |  |
| varia-ii-1 | 38 | N.A. |  | advice |
| varia-ii-2 | 38 | NOT IMPL. | mrank.js day() has no Exposition case | the Mass of the Blessed Sacrament on days of Exposition (or its memoria): the page's "exp" circumstance changes the ceremonies only. Low priority |
| varia-ii-3 | 38 | OK | chalice.adv[2], foot.adv[7] (exp) |  |
| varia-ii-4 | 38 | OK | foot.adv[11], rGl.adv[0], gospel.adv[1], rCr.adv[0], offertory.adv[18], communion.adv[27] |  |
| varia-ii-5 | 38 | OK | collect.adv[2], [8], offerDial.adv[7], post.adv[2], postEnd.adv[2] |  |
| varia-ii-6 | 38 | OK | foot.adv[11], [13], offertory.adv[15], [17] |  |
| varia-ii-7 | 38 | OK | offertory.adv[26], end.adv[11] |  |
| varia-ii-8 | 38 | OK | end.adv[24], [27] |  |
| varia-ii-9 | 38 | OK | collect.adv[1], [7], offerDial.adv[6], post.adv[1], postEnd.adv[1] ("by his right") |  |
| varia-ii-10 | 38 | OK | offertory.adv[25], end.adv[10] |  |
| varia-ii-11 | 38 | OK | tab/exp lines carry m=l/ls |  |
| varia-iii-1 | 38 | OK | foot.adv[14-15] (pope / bp) |  |
| varia-iii-2 | 38 | OK | foot.adv[23-24] |  |
| varia-iii-3 | 38 | OK | foot.adv[39-40] |  |
| varia-iii-4 | 38 | OK | afterGospel.adv[2-4] |  |
| varia-iii-5 | 38 | OK | communion.adv[6-7] |  |
| varia-iii-6 | 38 | OK | end.adv[3-4] |  |
| varia-iii-7 | 39 | OK | end.adv[20-21] |  |
| varia-iv-1 | 39 | WRONG (minor) | probe 2027-06-16 C114a Low (end): "At Per Christum he kisses the altar." then "Completing the circle, he goes to the Gospel corner." | "nec benedictio datur": with no blessing the priest does not turn to the people, so there is no circle to complete (xv-2). Proposed: end.adv[9] if "!sac,!req", and a new line if "req": "He goes to the Gospel corner." All other omissions checked in the same probe: water not blessed, no Gloria Patri, no Munda/kiss of the book, no Quid retribuam, Agnus "dona eis requiem ... sempiternam", no pax/kiss, Requiescant facing the altar, no blessing, In principio |
| varia-v-1 | 39 | OK | rIn, rAg.adv[0], canon.adv[32], pater.adv[10] "Aloud" |  |
| varia-v-2 | 39 | WRONG (minor) | offertory.adv[24-26] | "his duobus verbis Orate fratres ... mediocri": same fix as modus-vii-5. Confession (foot.adv[21]) right |
| varia-vi-1 | 39 | N.A. |  | server's dress and bearing |
| varia-vi-2 | 39 | N.A. |  | server prepares the altar |
| varia-vi-3 | 39 | OK | chalice.adv[4], [10] (Benedicite, if !req) |  |
| varia-vi-4 | 39 | OK | foot.adv[26], collectEnd.adv[1], gospel.adv[0] |  |
| varia-vi-5 | 39 | OK | collectEnd.adv[1] |  |
| varia-vi-6 | 39 | OK | foot.adv[12], offertory.adv[19] |  |
| varia-vi-7 | 39 | OK | rSa.adv[0], canon.adv[14-15] |  |
| varia-vi-8 | 39 | OK | communion.adv[21] |  |
| varia-vi-9 | 39 | N.A. |  | server's attention |
| varia-vi-10 | 39 | OK | end.adv[25] |  |
| varia-vi-11 | 39 | OK | end.adv[25] |  |
| ministri-i-1 | 40 | N.A. |  | vesting of the ministers |
| ministri-i-2 | 40 | N.A. |  | acolytes prepare the altar |
| ministri-i-3 | 40 | NOT IMPL. |  | number of candles by the day (2 at Order votives and Simplex, 4 Sundays and Doubles, 6 at great solemnities): no direction on the Conventual/Solemn page; one rubric line by rank |
| ministri-ii-1 | 40 | OK | rAs.adv[0] (Sundays) |  |
| ministri-ii-2 | 40 | OK | rAs.adv[1-5] (cantors if dup) |  |
| ministri-ii-3 | 40 | OK | rAs.adv[6] |  |
| ministri-ii-4 | 40 | OK (link) | processions.html linked on procession days (ruling 2 Dec night) | the procession after the Asperges itself is not on the Mass page |
| ministri-iii-1 | 40 | WRONG (minor) | foot.adv[1-4]: the "Te decet" wording only `if req`; probe conv 2027-03-14 Quad5 and 2027-03-15 Quad5m: "When the choir begins the Gloria Patri of the Introit" | "Incoepto ... post Introitum Gloria Patri, vel Versu, si Gloria Patri non dicitur": in Passiontide de Tempore the Introit has no Gloria Patri (Rubr. IX.1; section 1 OK). Proposed: a condition "nogp" (Requiem or Passiontide de Tempore, as the Introit code already decides) for the "begins the verse of the Introit" form, with the verse named generically |
| ministri-iii-2 | 40 | OK | foot.adv[5-8], [17], [22] |  |
| ministri-iii-3 | 40 | OK | foot.adv[41], [45] |  |
| ministri-iii-4 | 40 | OK | rIn.adv[2] |  |
| ministri-iii-5 | 40 | OK | rIn.adv[3] |  |
| ministri-iii-6 | 40 | OK | rKy.adv[1-2] if sd (Sunday or Double) |  |
| ministri-iv-1 | 40 | OK | rGl.adv[4-5] |  |
| ministri-iv-2 | 41 | WRONG | app.js holds(): `chky = !gl && sept`; probe conv 2027-03-02 Quad3t, 2027-02-11 5ah, 2027-02-19 Quad1f, 2027-03-22 Quad6m: "During the Kyrie the subdeacon ... brings the chalice" | "Interim dum cantatur Gloria in excelsis in Dominicis diebus, et in festis Duplicibus, vel Kyrie eleison, quando Gloria in excelsis a Septuagesima usque ad Pascha non dicitur": a Sunday rule (Caer. 1869 n. 1022: "vel dum cantatur Kyrie in Dominicis Adventus, et a Septuagesima usque ad Pascha"); on ferias the chalice is carried in at the entrance (iii-1). Proposed: `chky = !gl && sept && dr.sun` (Advent Sundays: Q5) |
| ministri-v-1 | 41 | OK | collect.adv[3] |  |
| ministri-v-2 | 41 | OK | collect.adv[11], collectEnd.adv[3] |  |
| ministri-vi-1 | 41 | OK | collectEnd.adv[4] |  |
| ministri-vi-2 | 41 | OK | collectEnd.adv[5] |  |
| ministri-vi-3 | 41 | OK | collectEnd.adv[5-6] |  |
| ministri-vi-4 | 42 | OK | chalice.adv[7-18] (m=mc) |  |
| ministri-vii-1 | 42 | OK | rGr.adv[3] if veni |  |
| ministri-vii-2 | 42 | WRONG | app.js dayRank(): `thur = sun || dup || /Simplex|Semiduplex|Novem|Octava sol/ || vot || (isTemporal(key) && temporalClass(key, d) <= 2)`; temporalClass is the 1960 class. Probe conv: 2027-12-15 Adv3w, 2027-12-18 Adv3s, 2027-09-17 EmbFriSept, 2027-02-19 Quad1f, 2027-03-22 Quad6m, 2027-03-24 Quad6w: "the thurifer comes", incense blessed; control 2027-03-02 Quad3t: no thurifer (right) | "Thuriferarius adsit in festis Simplicibus, et supra, et in Dominicis diebus, et in tertia Feria, quando fit de B. Dominico, in quarta ... de B. Thoma, vel de alio Sancto Ordinis, in quinta ... de SS. Corpore Christi, et in Sabbato ... de B. Maria Virgine, et in die octava Simplicium Octavarum": no Ember day, Advent feria, Holy Week feria or vigil. Proposed: replace the temporalClass clause by the temporal days that are feasts or in solemn octaves, e.g. `isTemporal(key) && /^(Pasc0\|Pent0\|Dec25\|Jan1\|Epi\|Asc\|CorpusChristi\|SCJ\|ChristusRex)/.test(key)` (Pentecost Ember days are within the solemn octave: keep). Also "alio Sancto Ordinis" on Wednesday: the `vot` regex knows only Dominic/Thomas/Sacrament/Mary (minor) |
| ministri-vii-3 | 42 | OK | rGr.adv[6] if td (cross only at Totum Duplex) |  |
| ministri-viii-1 | 42 | OK | gospel.adv[4-13] |  |
| ministri-viii-2 | 42 | OK | gospel.adv[10-13] |  |
| ministri-viii-3 | 42 | OK | gospel.adv[20], [24] | incensing of the book gated by thur: see vii-2 |
| ministri-viii-4 | 42 | OK | gospel.adv[26] |  |
| ministri-viii-5 | 42 | OK | afterGospel.adv[1-2] |  |
| ministri-ix-1 | 42 | OK | afterGospel.adv[1], [5-7] |  |
| ministri-ix-2 | 42 | OK | rCr.adv[5-6] |  |
| ministri-ix-3 | 42 | OK | rCr.adv[7-8] |  |
| ministri-x-1 | 42 | OK | offerDial.adv[10], offertory.adv[3-9] |  |
| ministri-xi-1 | 42 | WRONG (= vii-2) | offertory.adv[13-14] if full,thur | incensing at the Offertory shown on the Ember days etc.: same cause as ministri-vii-2 (`thur` true on Ember days, Holy Week Mon-Wed, 17-23 Dec, Vigil of the Ascension) |
| ministri-xi-2 | 42 | OK | offertory.adv[14-15] | text right; days: vii-2 |
| ministri-xi-3 | 43 | N.A. |  | relics/images on the altar |
| ministri-xi-4 | 43 | OK | offertory.adv[16] |  |
| ministri-xii-1 | 43 | OK | offertory.adv[20] |  |
| ministri-xii-2 | 43 | WRONG (minor) | offertory.adv[24-26] (m=*) | "solum haec duo verba mediocri voce, ita ut possit audiri a ministris": the Full direction says "aloud". Same fix as modus-vii-5 |
| ministri-xiii-1 | 43 | WRONG (= vii-2) | rPf.adv[1] if full,thur | same cause as ministri-vii-2 (`thur` true on Ember days, Holy Week Mon-Wed, 17-23 Dec, Vigil of the Ascension) |
| ministri-xiii-2 | 44 | WRONG (= vii-2) | rPf.adv[2-3] if full,thur | same cause as ministri-vii-2 (`thur` true on Ember days, Holy Week Mon-Wed, 17-23 Dec, Vigil of the Ascension) |
| ministri-xiv-1 | 44 | OK | rSa.adv[1] |  |
| ministri-xiv-2 | 44 | WRONG (= vii-2) | rSa.adv[2] if thur; probe conv 2027-12-15, 2027-02-19, 2027-03-22: "The subdeacon takes the veil, receives the paten" | "ceteris vero diebus patena a Subdiacono non teneatur": the list is that of vii-2 plus "Octava Solemnis". same cause as ministri-vii-2 (`thur` true on Ember days, Holy Week Mon-Wed, 17-23 Dec, Vigil of the Ascension) |
| ministri-xv-1 | 44 | WRONG (= vii-2) | canon.adv[16-18] if thur | incense at the elevation and paten on the Ember days etc. |
| ministri-xv-2 | 44 | OK | rSa.adv[3] |  |
| ministri-xvi-1 | 44 | WRONG (= vii-2) | pater.adv[3], [6] if thur | on the same days the subdeacon is said to hand over the paten he should not have held |
| ministri-xvi-2 | 44 | WRONG (= vii-2) | pater.adv[7] if !thur | the converse of xvi-1 |
| ministri-xvii-1 | 44 | OK | rAg.adv[1], communion.adv[3-5] (not in Requiems, Quad6h, Quad6s) |  |
| ministri-xvii-2 | 44 | OK | communion.adv[8-9] if sd (Sunday or Double), else only the ministers |  |
| ministri-xvii-3 | 44 | OK | communion.adv[10] if sol (Dec25, Pasc0, Asc, Pent0, CorpusChristi, S0815, S0804, S1101) | "et similibus": no others added (fine) |
| ministri-xviii-1 | 44 | OK | communion.adv[22], [26] |  |
| ministri-xix-1 | 44 | OK | post.adv[3] |  |
| ministri-xix-2 | 44 | OK | post.adv[10] if sp |  |
| ministri-xix-3 | 44 | WRONG (minor) | post.adv[11] (unconditional): "During the last prayers the subdeacon takes the chalice back to the sacristy" | "Si vero unica tantum Oratio dicenda sit, vel sacristia nimis distet ... non reportet, nisi absoluta Missa": with one Postcommunion (e.g. Doubles, 2027-01-21) he carries it at the end. Proposed: a condition on the number of Postcommunions (the page knows it) or add "(if only one prayer is said, at the end of Mass)" |
| ministri-xx-1 | 44 | OK | postEnd.adv[7-8] |  |
| ministri-xx-2 | 44 | OK | end.adv[6], [12], [26], [28] |  |
| ministri-xx-3 | 44 | OK | end.adv[28] |  |
| ministri-xx-4 | 44 | OK | Options "serv" (one acolyte / full); rSa.adv[4] if one | "unus sufficiat": permissive, so a choice is right; default is "full" |
| communio-p-1 | 45 | N.A. |  | tabernacle and pyx |
| communio-p-2 | 45 | N.A. |  | chapter exhortation |
| communio-p-3 | 45 | N.A. |  | number of hosts |
| communio-p-4 | 45 | N.A. |  | hosts to be consecrated |
| communio-p-5 | 45 | OK | ordo.js commConv[0-2] (Conventual default comm=friars) | with Exposition (exp) neither [1] nor [2] shows: minor |
| communio-p-6 | 45 | OK | commConv[3-9] |  |
| communio-p-7 | 46 | OK | commConv[10] |  |
| communio-p-8 | 46 | OK | commConv[10], [13] |  |
| communio-p-9 | 46 | OK | commConv[10] |  |
| communio-p-10 | 46 | OK | commConv[11-12] |  |
| communio-p-11 | 46 | OK | commConv[14] (no blessing within Mass) |  |
| communio-p-12 | 46 | N.A. |  | outsiders; Communion after Mass |
| communio-p-13 | 46 | N.A. |  | remaining hosts |
| communio-p-14 | 46 | N.A. |  | ablution wine (custom) |
| communio-p-15 | 46 | N.A. |  |  |
| communio-p-16 | 46 | N.A. |  |  |
| communio-p-17 | 46 | NOT IMPL. | no code marks the friars' Communion days | Sundays of Advent and Lent, Christmas, Circumcision, Epiphany, Maundy Thu, Easter, Ascension, Pentecost, Trinity, Corpus Christi, feasts of Our Lady, All Saints, SS. Peter and Paul, St Dominic and the Saints of the Order: the Conventual page could default comm=friars on these days only. Low priority |
| communio-p-18 | 46 | N.A. |  |  |

### Summary, Ritus servandus (1939)
Rows: 171. OK 125, WRONG 17, NOT IMPL. 6, N.A. 23. The 17 WRONG rows come from 7 bugs:
1. **Turning to the people "by his left"** (modus-iii-1, vii-1): ordo.js collect.adv[0], offerDial.adv[0]; the rubric is by the right (towards the Epistle side), as the circle "versus cornu Evangelii" (vii-5, xv-2) proves.
2. **Orate fratres "aloud"** (modus-vii-5, varia-v-2, ministri-xii-2): offertory.adv[24-26]; the rubric says "voce mediocri".
3. **Requiem end: "Completing the circle"** after no blessing (varia-iv-1): end.adv[9] needs `!req`.
4. **Entrance at the "Gloria Patri" in Passiontide** (ministri-iii-1): foot.adv[1-4] know only the Requiem case.
5. **Chalice during the Kyrie on Lent/Septuagesima ferias** (ministri-iv-2): `chky` lacks the Sunday condition.
6. **`thur` (incense, thurifer, paten held by the subdeacon) true on Ember days, Holy Week Mon-Wed, 17-23 Dec ferias, Vigil of the Ascension** (ministri-vii-2, xi-1, xiii-1, xiii-2, xiv-2, xv-1, xvi-1, xvi-2): dayRank uses the 1960 temporalClass.
7. (minor) Chalice taken back during the last prayers even with one prayer (ministri-xix-3).
Incidental: probe3 (showMass('C114a') on 2027-06-16, Low) logged `pageerror: Cannot read properties of undefined (reading 't')`; not traced.

---------------------------------------------------------------------------------------------------------------------------
## 3. De defectibus in celebratione Missarum occurrentibus (M39 pp. 23-26)

Method: each paragraph asked "does it change what the site shows?". These rubrics govern the priest's conduct when matter,
form, minister or ministry fail; the site has no form for an accident, so they are N.A. unless they alter an ordinary
direction. Table builder: tools/handoff/scratch/rubric_audit/defectus_verdicts.py.

| id | page | verdict | evidence (function / data; test date) | note |
|---|---|---|---|---|
| defectus-i-1 | 23 | N.A. |  | what is required (matter, form, minister): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-ii-1 | 23 | N.A. |  | defects of matter: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iii-1 | 23 | N.A. |  | defects of the bread: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iii-2 | 23 | N.A. |  | defects of the bread: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iii-3 | 23 | N.A. |  | defects of the bread: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iii-4 | 23 | N.A. |  | defects of the bread: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iii-5 | 23 | N.A. |  | defects of the bread: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-1 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-2 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-3 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-4 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-5 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-6 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-7 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-iv-8 | 23 | N.A. |  | defects of the wine: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-v-1 | 24 | N.A. |  | defects of the form: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-v-2 | 24 | N.A. |  | defects of the form: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-v-3 | 24 | N.A. |  | defects of the form: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vi-1 | 24 | N.A. |  | defects of the minister: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-1 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-2 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-3 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-4 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-5 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-6 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-7 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-vii-8 | 24 | N.A. |  | intention: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-viii-1 | 24 | N.A. |  | disposition of soul: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-viii-2 | 24 | N.A. |  | disposition of soul: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-viii-3 | 24 | N.A. |  | disposition of soul: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-viii-4 | 24 | N.A. |  | disposition of soul: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-viii-5 | 24 | N.A. |  | disposition of soul: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-ix-1 | 24 | N.A. |  | fast / disposition of body: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-ix-2 | 24 | N.A. |  | fast / disposition of body: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-ix-3 | 24 | N.A. |  | fast / disposition of body: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-ix-4 | 24 | NOT IMPL. | data/ordo.js communion.adv[21-25] (one text for every Mass); no case for Dec25_1/Dec25_2 in app.js drawOrdo | "Si plures Missas in una die celebret, ut in Nativitate Domini: in unaquaque Missa abluat digitos super aliquod vas decens, et in ultima tantum percipiat digitorum ablutionem": at the 1st and 2nd Mass of Christmas (and of All Souls, S1102, S1102_2, when one priest says the three) the Full directions still give the usual ablutions. The Missal spells it out in the 1st Mass of Christmas (M39 pp. 19-20, after the Communicantes: "Sacerdos tres Missas celebraturus in hac die, in prima Missa ... primam ablutionem super digitos recipiat in vasculo decente ... infundat in eo vinum et aquam pro secunda Missa ... Eodem prorsus modo faciat in secunda Missa pro tertia: in qua, loco primae ablutionis, recipiat in calice ex vasculo depositas priores digitorum ablutiones"); this rubric is on neither the Mass page nor the Order of Mass (grep data/, js/). Proposed: in drawOrdo, for Dec25_1 and Dec25_2 replace communion.adv[21-25] by that rubric, and for Dec25_3 the first ablution by the one from the vessel. All Souls: ask (Q7). Low priority |
| defectus-ix-5 | 24 | N.A. |  | fast / disposition of body: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-x-1 | 25 | N.A. |  | place and time: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-x-2 | 25 | N.A. |  | place and time: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-x-3 | 25 | N.A. |  | place and time: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-x-4 | 25 | N.A. |  | place and time: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-x-5 | 25 | N.A. |  | hour of Mass ("ab aurora usque ad meridiem"); the site gives no hours (Rubr. XVIII, section 1) |
| defectus-xi-1 | 25 | N.A. |  | Matins and Lauds said before Mass (cf. praeparatio-ii-1) |
| defectus-xi-2 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-3 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-4 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-5 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-6 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-7 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-8 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xi-9 | 25 | N.A. |  | requisites (Office said, vestments, altar, Missal, candles): the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xii-1 | 25 | N.A. |  | the Low Mass form always assumes a server |
| defectus-xiii-1 | 25 | N.A. |  | illness or death of the priest: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiii-2 | 25 | N.A. |  | illness or death of the priest: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiii-3 | 25 | N.A. |  | illness or death of the priest: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiii-4 | 25 | N.A. |  | illness or death of the priest: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiii-5 | 25 | N.A. |  | illness or death of the priest: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiv-1 | 25 | N.A. |  | something falling into the chalice: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiv-2 | 25 | N.A. |  | something falling into the chalice: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiv-3 | 25 | N.A. |  | something falling into the chalice: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xiv-4 | 25 | N.A. |  | something falling into the chalice: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-1 | 25 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-2 | 26 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-3 | 26 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-4 | 26 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-5 | 26 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xv-6 | 26 | N.A. |  | broken host, frozen Blood: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-1 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-2 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-3 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-4 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-5 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-6 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-7 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-8 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-9 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-10 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-11 | 26 | N.A. |  | spilling the Blood, falling host: the conduct of the celebrant in an accident; nothing on the site depends on it |
| defectus-xvi-12 | 26 | N.A. |  | refers to the Ritus servandus (section 2) |

### Summary, De defectibus (1939)
Rows: 79. OK 0, WRONG 0, NOT IMPL. 1 (IX.4: the ablutions at the 1st and 2nd Masses of Christmas, with the Missal's own rubric of pp. 19-20 not shown), N.A. 78.

---------------------------------------------------------------------------------------------------------------------------
## 4. Rubricae generales O.P. 1960 (M65, pp. 6-22; nn. 1-125 general, nn. 241-486 Missal)

Source: tools/cal60/m65_rubricae_ocr.txt (OCR, columns cut at the edges; the Breviary part nn. 126-240 is not in it).
Paragraphs split by tools/handoff/scratch/rubric_audit/m65paras.py (331 numbers found; the gaps, marked "OCR gap", were
read from the raw OCR lines or, where noted, from the Roman code's paragraph of the same number in parentheses: check the
scan /home/claude/dl/m65/M65.pdf before quoting them). "R. n" = O.P. number; the Roman number is in parentheses.
Evidence: node tools/cal60/test60.js (2018-2027, against the printed Ordos), the 2027 day data
(tools/check/out/year2027_1960.jsonl via scratch/rubric_audit/yr.py 1960), and browser probes under `flock /tmp/browser.lock`
(scratch/rubric_audit/probe.py, probe4.py; 1960, Low). Table builder: scratch/rubric_audit/m65_verdicts.py.
Paragraphs about the Office only (Matins, Vespers, concurrence) are N.A.: the site has no 1960 Office.

| R. (Roman) | page | verdict | evidence (function / data; test date) | note |
|---|---|---|---|---|
| 1 |  | N.A. |  | OCR gap. definitions; scope of the rubrics |
| 2 (2) | 8 | N.A. |  | definitions; scope of the rubrics |
| 3 (3) | 8 | N.A. |  | definitions; scope of the rubrics |
| 4 (4) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) | classes of days |
| 5 (5) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) | classes of days |
| 6 (6) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) | classes of days |
| 7 (7) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) | classes of days |
| 8 (8) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) | classes of days |
| 9 (9) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 10 (10) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 11 |  | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) | OCR gap. |
| 12 (12) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 13 (13) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 14 (14) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 15 (15) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 16 (16) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 17 (17) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 18 (18) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 19 (19) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 20 (20) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027 yr60: no resumed Sundays, "Missa dominicae praecedentis" on IV-class ferias; Epi4r 2027-11-03 (n. 18) |  |
| 21 (21) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 22 (22) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 23 (23) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 24 (24) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 25 (25) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 26 (26) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 27 (21) | 8 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); IV-class ferias never commemorated (2027 yr60) | n. 27 (end of the Office): N.A. |
| 28 (28) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 29 |  | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | OCR gap. n. 34 (Office): N.A. |
| 30 (30) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 31 (31) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 32 (32) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 33 (33) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 34 (34) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-08-09 S0809v III cl., 2027-06-23 G494, 2027-05-05 AscVig (II cl.) | n. 34 (Office): N.A. |
| 35 (35) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) |  |
| 36 (36) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) |  |
| 37 (37) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) |  |
| 38 (38) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 39 (39) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 40 (40) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 41 |  | N.A. |  | OCR gap. kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 42 (45) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 43 (47) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 44 (48) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 45 (49) | 9 | N.A. |  | kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 46 |  | N.A. |  | OCR gap. kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 47 |  | N.A. |  | OCR gap. kinds of feasts and calendars (definitions); the site applies them through the Province/Diocese/House pickers |
| 48 (54) | 9 | N.A. |  | who uses the Order's calendar; how it is drawn up |
| 49 |  | N.A. |  | OCR gap. who uses the Order's calendar; how it is drawn up |
| 50 (57) | 9 | OK | mrank60.js DIOC (diocesan patrons, dedication, bishop: the Ordo's Festivitates particulares) |  |
| 51 (58) | 9 | N.A. |  | conforming to the diocesan clergy for Saints of the Order (no case on the site) |
| 52 (39) | 9 | N.A. |  | rules for inserting new feasts |
| 53 (60) | 9 | N.A. |  | rules for inserting new feasts |
| 54 (61) | 9 | N.A. |  | rules for inserting new feasts |
| 55 (62) | 9 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) |  |
| 56 (63) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 57 (64) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 58 (65) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 59 (66) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 60 (67) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 61 (68) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 62 (69) | 10 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-12-27/28 S1227/S1228 with memoria of the octave, 2027-12-29 Dec25_3 II cl. |  |
| 63 (70) | 10 | N.A. |  | refers to the particular rubrics |
| 64 (71) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 65 (72) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 66 (73) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 67 (74) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 68 (75) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 69 (76) | 10 | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 70 |  | OK | seasons: rubrics60() violet test, preface60() date ranges, massColor; 2027 yr60 | OCR gap. n. 70 (OCR gap: Roman n. 77, time after Pentecost): read on the Roman code, not on the scan |
| 71 (18) | 10 | OK | mrank60 bvmSat; 2027-01-02, 01-09 C79s (Gloria, Kyrie V) |  |
| 72 (79) | 10 | OK | mrank60 bvmSat; 2027-01-02, 01-09 C79s (Gloria, Kyrie V) |  |
| 73 (80) | 10 | OK | mrank60 Litaniis; 2027-04-25 (Sunday, St Mark): "With the procession: the Mass of the Rogations (R. 313)" |  |
| 74 (81) | 10 | OK | mrank60 Litaniis; 2027-04-25 (Sunday, St Mark): "With the procession: the Mass of the Rogations (R. 313)" |  |
| 75 (82) | 10 | N.A. |  | procession, supplications, the Office obligation |
| 76 (83) | 10 | N.A. |  | procession, supplications, the Office obligation |
| 77 (84) | 10 | N.A. |  | procession, supplications, the Office obligation |
| 78 (85) | 10 | N.A. |  | procession, supplications, the Office obligation |
| 79 (86) | 10 | OK | Rogation days 2027-05-03, 05-04, 05-05: Litaniis offered with the procession (R. 313) | n. 81 (Office): N.A. |
| 80 (87) | 10 | OK | Rogation days 2027-05-03, 05-04, 05-05: Litaniis offered with the procession (R. 313) | n. 81 (Office): N.A. |
| 81 |  | OK | Rogation days 2027-05-03, 05-04, 05-05: Litaniis offered with the procession (R. 313) | OCR gap. n. 81 (Office): N.A. |
| 82 (889) | 10 | OK | Rogation days 2027-05-03, 05-04, 05-05: Litaniis offered with the procession (R. 313) | n. 81 (Office): N.A. |
| 83 (90) | 10 | N.A. |  | Litanies outside the procession; the Office |
| 84 (91) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 85 (92) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 86 (93) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 87 (94) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 88 (95) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 89 (96) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 90 (97) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 91 (98) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 92 (99) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 93 (100) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 94 (101) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 95 (102) | 11 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling); 2027-04-05 S0325 "Transferred from 25/03 (R. 89)" |  |
| 96 (103) | 11 | N.A. |  | concurrence of Vespers (no 1960 Office on the site) |
| 97 (104) | 11 | N.A. |  | concurrence of Vespers (no 1960 Office on the site) |
| 98 (105) | 11 | N.A. |  | concurrence of Vespers (no 1960 Office on the site) |
| 99 (106) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 100 (107) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 101 (108) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 102 (109) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 103 (111) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 104 (112) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 105 (113) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 106 (114) | 12 | OK | mrank60.js day(); node tools/cal60/test60.js 2018-2027 against the printed Ordos: office differs 0-1 days a year (2019: 15, all naming of Holy Week/Easter/Pentecost-week days; 2027-07-05 a California feast), memoriae 0-2 (St Pudentiana spelling) (memoriae); 2027 yr60: one memoria on I-class days (S0319 + Quad5f), none in Requiems |  |
| 107 (115) | 12 | OK | canon() in tools/audit/apply_fixes.py (conclusions of every prayer, both calendars) |  |
| 108 (116) | 12 | OK | canon() in tools/audit/apply_fixes.py (conclusions of every prayer, both calendars) |  |
| 109 (117) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 110 (118) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 111 (119) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 112 (120) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 113 (121) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 114 (122) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 115 (123) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 116 (124) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 117 (125) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 118 (127) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 119 (128) | 12 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 120 (129) | 13 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 121 (130) | 13 | OK | massColor (1960 branch); 2027 yr60 colours: red for martyrs and Pentecost week, violet vigils/Ember/Advent ferias, white BVM Saturdays | n. 110 (R. 290, colour of the day at low IV-class votives): permissive, not needed |
| 122 (131) | 13 | WRONG | massColor: `if (/^(Adv3\|Quad4)$/.test(key)) return 'rose'` for any date; yr60 2027-12-14 (Tue) and 2027-12-16 (Thu): Mass Adv3 on a III-class feria of Advent shown rose | "Paramenta coloris rosacei adhiberi possunt, dominica III in Adventu et dominica IV in Quadragesima, sed in Officio et Missa diei dominici tantum". Proposed: rose only when d.getDay() === 0 (and, in 1939, not at all: section 1, colours) |
| 123 |  | OK | massColor: black at Requiems, Good Friday (OCR gap: Roman n. 132) | OCR gap. |
| 124 (133) | 13 | N.A. |  | vestments |
| 125 (135) | 13 | N.A. |  | vestments |
| 241 (269) | 13 | N.A. |  | definitions (Mass, sung and low Mass, participation) |
| 242 (270) | 13 | N.A. |  | definitions (Mass, sung and low Mass, participation) |
| 243 (271) | 13 | N.A. |  | definitions (Mass, sung and low Mass, participation) |
| 244 (272) | 13 | N.A. |  | definitions (Mass, sung and low Mass, participation) |
| 245 (273) | 13 | N.A. |  | definitions (Mass, sung and low Mass, participation) |
| 246 (274) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 247 (275) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 248 (276) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 249 (277) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 250 (278) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 251 (279) | 13 | N.A. |  | which calendar a priest follows in which church; the site's pickers let him choose |
| 252 (281) | 13 | OK | Province / House pickers (mrank60.js, data/kalendar60.js) |  |
| 253 (283) | 13 | OK | Province / House pickers (mrank60.js, data/kalendar60.js) |  |
| 254 (284) | 13 | N.A. |  | churches of another rite |
| 255 (285) | 14 | N.A. |  | what the conventual Mass is; its hour; sung or solemn |
| 256 (286) | 14 | N.A. |  | what the conventual Mass is; its hour; sung or solemn |
| 257 (287) | 14 | N.A. |  | what the conventual Mass is; its hour; sung or solemn |
| 258 (288) | 14 | N.A. |  | what the conventual Mass is; its hour; sung or solemn |
| 259 (289) | 14 | OK | mrank60 alternatives on IV-class ferias: "Or (R. 270 b): the Mass of the Memoria", Requiem (R. 260); 2027-06-22, 08-13, 09-17 |  |
| 260 (290) | 14 | OK | mrank60: "The conventual Mass for the dead (R. 260: the first IV class feria)"; 2027-06-21, 08-11, 11-03 |  |
| 261 (291) | 14 | OK | Litaniis offered "with the procession" (R. 313) |  |
| 262 (294) | 14 | OK | mrank60.js l. 476-490: the three Anniversaries (6 Feb., 6 Jul., 5 Sept.) and S1113 |  |
| 263 (295) | 14 | OK | 2027-11-02 S1102 with S1102_2, S1102_3 |  |
| 264 (296) | 14 | OK | 2027-12-25 Dec25_1, Dec25_2, Dec25_3 offered |  |
| 265 (297) | 14 | N.A. |  | bishop's solemn Mass; external solemnity in choir |
| 266 (298) | 14 | OK | mrank60 day().masses: Sunday Mass, "Missa dominicae praecedentis", R. 270 a/b alternatives (2027-12-06, 06-22) |  |
| 267 (299) | 14 | OK | mrank60 day().masses: Sunday Mass, "Missa dominicae praecedentis", R. 270 a/b alternatives (2027-12-06, 06-22) |  |
| 268 (301) | 14 | OK | mrank60 day().masses: Sunday Mass, "Missa dominicae praecedentis", R. 270 a/b alternatives (2027-12-06, 06-22) |  |
| 269 (302) | 14 | OK | mrank60 day().masses: Sunday Mass, "Missa dominicae praecedentis", R. 270 a/b alternatives (2027-12-06, 06-22) |  |
| 270 (303) | 14 | OK | mrank60 day().masses: Sunday Mass, "Missa dominicae praecedentis", R. 270 a/b alternatives (2027-12-06, 06-22) |  |
| 271 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 272 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 273 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 274 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 275 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 276 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 277 |  | OK | rubrics60() festive Masses (R. 269-270, 393 b) and the votive panel (app.js l. 1046, "R. 273-353") | OCR gap. OCR gaps 271-277 (text in the OCR inside other lines, l. 1669-1711) |
| 278 (311) | 15 | N.A. |  | votives of any canonized Saint (permitted at the priest's choice); of Beati only in a triduum |
| 279 (312) | 15 | N.A. |  | votives of any canonized Saint (permitted at the priest's choice); of Beati only in a triduum |
| 280 |  | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" | OCR gap. |
| 281 (314) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 282 (315) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 283 (316) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 284 (317) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 285 (318) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 286 (319) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 287 (320) | 15 | OK | votive panel 1960 (R. 273-353); RULINGS 2 Dec "IV class votive Masses" |  |
| 288 (321) | 15 | OK | massSequence no4 (IV class); no II/III-class votive with a Sequence is offered by the panel |  |
| 289 (322) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 290 (323) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 291 (324) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 292 (325) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 293 (326) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 294 (327) | 15 | OK | preface60 (votives take their own Preface), massColor, votive panel |  |
| 295 (328) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 296 (329) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 297 (330) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 298 (331) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 299 (332) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 300 (333) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 301 (334) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 302 (335) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 303 (336) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 304 (337) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 305 (338) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 306 (339) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 307 (340) | 15 | N.A. |  | I-class votives: consecration of a church, Eucharistic Congresses, canonization/beatification tridua: occasions the site does not offer |
| 308 (341) | 15 | OK | votive panel: second class "R. 308" (mrank60 l. 534) |  |
| 309 (342) | 15 | N.A. |  | blessing of a church, consecration of an altar |
| 310 (343) | 15 | OK | votive panel: second class "R. 308" (mrank60 l. 534) |  |
| 311 (344) | 16 | OK | votive panel: second class "R. 308" (mrank60 l. 534) |  |
| 312 (345) | 16 | N.A. |  | blessing of a church, consecration of an altar |
| 313 (346) | 16 | OK | Litaniis (R. 313) |  |
| 314 (347) | 16 | OK | Litaniis (R. 313) |  |
| 315 (348) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 316 (349) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 317 |  | NOT IMPL. |  | OCR gap. Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 318 (351) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 319 (352) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 320 (353) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 321 (354) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 322 (355) | 16 | NOT IMPL. |  | Forty Hours / Exposition votive Masses and the "oratio de Ss.mo Sacramento" under one conclusion (R. 322); as 1939 varia-ii-2. Low priority |
| 323 (356) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 324 (357) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 325 (358) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 326 (359) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 327 (360) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 328 (361) | 16 | NOT IMPL. | grep mrank60.js: no external solemnity | R. 325: external solemnity by right (Sacred Heart; the Rosary on the first Sunday of October; ...): a votive II class Mass on the Sunday. Low priority |
| 329 (365) | 16 | NOT IMPL. | mrank60 l. 512 adds only the prayer pro Papa (R. 411) | the votive Mass "In anniversario coronationis Papae" (II class) is not offered. Low priority |
| 330 (366) | 16 | N.A. |  | votive pro re gravi by the Ordinary's mandate |
| 331 (367) | 16 | N.A. |  | votive pro re gravi by the Ordinary's mandate |
| 332 (368) | 16 | N.A. |  | votive pro re gravi by the Ordinary's mandate |
| 333 (369) | 16 | OK (prayer) / NOT IMPL. (Mass) | README: Pro Fidei propagatione under one conclusion on the penultimate Sunday of October (R. 415) | the votive Mass itself (II class) not offered |
| 334 (370) | 16 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 335 (371) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 336 (372) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 337 (373) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 338 (374) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 339 (375) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 340 (376) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 341 (377) | 17 | N.A. |  | votives for particular groups, sanctuaries and pious places |
| 342 (378) | 17 | OK | votive panel "sponsis" (mrank60 l. 534) |  |
| 343 (379) | 17 | OK | votive panel "sponsis" (mrank60 l. 534) |  |
| 344 (380) | 17 | OK | votive panel "sponsis" (mrank60 l. 534) |  |
| 345 (381) | 17 | OK | votive panel "sponsis" (mrank60 l. 534) |  |
| 346 (382) | 17 | N.A. |  | 25th/50th wedding anniversary |
| 347 (383) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 348 (384) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 349 (385) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 350 (386) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 351 (387) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 352 (388) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 353 (389) | 17 | OK | votive panel; RULINGS 2 Dec (no Gloria, Alleluia/Tract, Credo, Sequence at IV-class votives; Saturday of Our Lady keeps them); 2027-01-02 C79s Gloria |  |
| 354 (390) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 355 (391) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 356 (392) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 357 (393) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 358 (394) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 359 (395) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 360 (396) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 361 (397) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 362 (398) | 17 | OK | mrank60 Requiem panel (R. 357, 370-387 cited); one prayer (R. 362) |  |
| 363 (399) | 18 | WRONG | massSequence(): `R4 = cal60() && state.date ? rubrics60(...)`; rubrics60 returns votive: 4 for any Mass not of the day, so a Requiem opened from the panel loses the Tract and the Sequence. Probe 1960 Low 2027-06-21: C114o (in die obitus, used for the funeral) and C114a: no Tract, no Sequence; C114s (offered as the conventual Requiem): both. The header still says "Sequence Dies iræ" | "Sequentia Dies irae: a) dici debet tantum in Missis defunctorum I classis" (All Souls, funeral): the funeral Mass must have it; b) "omitti potest" in II-IV class. The Tract is never omitted in Requiems (R. 353 is for votive Masses only). Proposed: `var R4 = cal60() && state.date && !isRequiem(state.key) ? rubrics60(...) : null`; then (optional) drop the Sequence at II-IV class Requiems by a choice |
| 364 (400) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 365 (401) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 366 (402) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 367 (403) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 368 (404) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 369 (405) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 370 (406) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 371 (407) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 372 (408) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 373 (409) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 374 (410) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 375 (411) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 376 (412) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 377 (413) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 378 (414) | 18 | OK | mrank60 Requiem panel (R. 370-375: funeral barred by the tabella and holy days of obligation by the country, RULINGS 2 Dec) | n. 365 (absolution): N.A. |
| 379 |  | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | OCR gap. n. 379 OCR gap (text at OCR l. 2608) |
| 380 (416) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 381 (417) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 382 (418) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 383 (419) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 384 (420) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 385 (421) | 18 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 386 (422) | 19 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 387 (423) | 19 | OK | mrank60 r.third (R. 379-383), cemetery, octave of All Souls, daily (IV class) | n. 379 OCR gap (text at OCR l. 2608) |
| 388 (424) | 19 | NOT IMPL. | ordo.js foot: no case | "omittitur ... una cum oratione Aufer a nobis, quoties alia actio liturgica immediate praecesserit" (Candlemas, Ash Wednesday, Rogations after the procession): the Mass page still shows the prayers at the foot. Low priority |
| 389 (427) | 19 | OK | Introit Gloria Patri (none in Passiontide de Tempore and Requiems: section 1 IX.1); Paschal alleluia (seasonalGabc) |  |
| 390 (428) | 19 | OK | Introit Gloria Patri (none in Passiontide de Tempore and Requiems: section 1 IX.1); Paschal alleluia (seasonalGabc) |  |
| 391 (429) | 19 | OK | Introit Gloria Patri (none in Passiontide de Tempore and Requiems: section 1 IX.1); Paschal alleluia (seasonalGabc) |  |
| 392 |  | OK | Kyriale (autoKyriale 1960) | OCR gap. OCR gap (Roman n. 430, Kyrie) |
| 393 (431) | 19 | OK | rubrics60(); 2027 yr60 (24 feasts in violet seasons fixed 3 Dec; Pasc6s Gloria) |  |
| 394 (432) | 19 | OK | rubrics60(); 2027 yr60 (24 feasts in violet seasons fixed 3 Dec; Pasc6s Gloria) |  |
| 395 (433) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 396 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 397 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 398 (436) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 399 (437) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 400 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 401 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 402 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 403 |  | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | OCR gap. nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 404 (442) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 405 (443) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 406 (444) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 407 (445) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 408 (446) | 19 | OK | prescribed / memoriasOf 1960; 2027 yr60 number of prayers (I class 1 + privileged; II class 2; III class up to 3) | nn. 396-397, 400-403 OCR gaps (Roman 434-441); n. 402 (Flectamus) as 1939 |
| 409 |  | OK | mrank60 unica (R. 406-412: pro Papa 18 May, pro Episcopo by the diocese) | OCR gap. |
| 410 (448) | 20 | OK | mrank60 unica (R. 406-412: pro Papa 18 May, pro Episcopo by the diocese) |  |
| 411 (449) | 20 | OK | mrank60 unica (R. 406-412: pro Papa 18 May, pro Episcopo by the diocese) |  |
| 412 (450) | 20 | OK | mrank60 unica (R. 406-412: pro Papa 18 May, pro Episcopo by the diocese) |  |
| 413 (451) | 20 | N.A. |  | priest's ordination anniversary |
| 414 (452) | 20 | N.A. |  | priest's ordination anniversary |
| 415 (453) | 20 | OK | mrank60: Pro Fidei propagatione, penultimate Sunday of October |  |
| 416 |  | N.A. |  | OCR gap. (416 OCR gap; 417 is the misparsed calendar n. 47 (50): N.A.) |
| 417 (50) | 9 | N.A. |  | (416 OCR gap; 417 is the misparsed calendar n. 47 (50): N.A.) |
| 418 (456) | 20 | N.A. |  | oratio imperata of the Ordinary: not knowable |
| 419 (457) | 20 | N.A. |  | oratio imperata of the Ordinary: not knowable |
| 420 (458) | 20 | N.A. |  | oratio imperata of the Ordinary: not knowable |
| 421 (459) | 20 | N.A. |  | oratio imperata of the Ordinary: not knowable |
| 422 (460) | 20 | N.A. |  | oratio imperata of the Ordinary: not knowable |
| 423 (461) | 20 | OK | README / mrank60: one prayer ad libitum on IV-class days (R. 423), last place, max three |  |
| 424 |  | OK | README / mrank60: one prayer ad libitum on IV-class days (R. 423), last place, max three | OCR gap. |
| 425 (463) | 20 | OK | README / mrank60: one prayer ad libitum on IV-class days (R. 423), last place, max three |  |
| 426 (464) | 20 | N.A. |  | votive prayer for the dead at low IV-class Requiems |
| 427 (466) | 20 | OK |  |  |
| 428 (467) | 20 | OK | Christmas vigil and day, Ember Wednesdays, Quad4w, Holy Wednesday: one lesson (data) |  |
| 429 (468) | 20 | WRONG | probe 1960 Low 2027-05-15 Pasc6s: five prophecies (Gen 22, Deut 31, Is 4, Baruch 3) each with its prayer before the Epistle, as in 1939; yr60: or=6 | R. 428-429 give lessons before the Epistle only on the days listed, and five only "in sabbatis Quatuor Temporum"; the Vigil of Pentecost is not among them (R. 393 c: "in Missa vigiliae Pentecostes" with Gloria). Proposed: in the 1960 calendar the Vigil of Pentecost Mass without the prophecies (Q8: which form M65 prints) |
| 430 (469) | 20 | WRONG (= 363) | as n. 363: the Tract of Requiems dropped | "Post Epistolam, dicitur responsorium, Alleluia cum suis versibus, aut tractus, prout in Missali suo loco indicatur" |
| 431 (470) | 20 | OK | Sequences in their Masses; none at IV-class votives |  |
| 432 |  | OK | ordo.js gospel (OCR gap: Roman n. 471) | OCR gap. |
| 433 (472) | 20 | N.A. |  | Holy Week: the 1939 rite on the site (ruling) |
| 434 (473) | 20 | N.A. |  | sung Mass: celebrant omits what the ministers sing; incense at sung Mass; homily |
| 435 (426) | 20 | N.A. |  | sung Mass: celebrant omits what the ministers sing; incense at sung Mass; homily |
| 436 |  | N.A. |  | OCR gap. sung Mass: celebrant omits what the ministers sing; incense at sung Mass; homily |
| 437 (475) | 20 | OK | rubrics60() credo; 2027 yr60 (Sundays, I class, Apostles, II-class feasts of the Lord and Our Lady, octaves) |  |
| 438 (476) | 20 | OK | rubrics60() credo; 2027 yr60 (Sundays, I class, Apostles, II-class feasts of the Lord and Our Lady, octaves) |  |
| 439 (477) | 20 | OK | ordo.js offerDial / offertory (1960 the same Ordo); Paschal alleluia on the Offertory |  |
| 440 (478) | 21 | OK | ordo.js offerDial / offertory (1960 the same Ordo); Paschal alleluia on the Offertory |  |
| 441 (479) | 21 | OK | ordo.js offerDial / offertory (1960 the same Ordo); Paschal alleluia on the Offertory |  |
| 442 (480) | 21 | OK | ordo.js offerDial / offertory (1960 the same Ordo); Paschal alleluia on the Offertory |  |
| 443 (481) | 21 | OK | ordo.js offerDial / offertory (1960 the same Ordo); Paschal alleluia on the Offertory |  |
| 444 (482) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 445 (483) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 446 (484) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 447 (485) | 21 | WRONG | preface60(): Epi has no pref in masses.js/PREF39 and 6 Jan is outside both date ranges (md <= 105, 107-113); probe 1960 2027-01-06 Epi: "Common Preface" | "tamquam propria in Missis de festo Epiphaniae": proposed in preface60 `if (key === 'Epi') return 'Epiphania'` (or range md 106-113) |
| 448 (486) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 449 (487) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 450 (489) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 451 (490) | 21 | WRONG | preface60(): Asc (f = 39) falls between the Paschal range (-1..38) and the Ascension range (40..47); probe 1960 2027-05-06 Asc: "Common Preface" | "tamquam propria in festo Ascensionis Domini": proposed `if (key === 'Asc') return 'Ascensione'` (or range 39..47) |
| 452 (491) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 453 (492) | 21 | OK | preface60(); 2027 yr60: Nat1, S1227/S1228 Nativity (446 b), Quad Lent, Quad5 Cross, Paschal, SCJ/C44cor Sacred Heart, ChristusRex |  |
| 454 |  | OK | preface60 f 48-55 Spiritu Sancto (yr60 Pasc6s, Pent0-Pent0s) | OCR gap. OCR misparse "494 (493)" = n. 454 |
| 455 (494) | 21 | WRONG | preface60(): Trinity Sunday Pent1 is I class, so the b) branch (II-class Sundays) misses it and m.pref is empty; probe 1960 2027-05-23 Pent1: "Common Preface". b) (Advent Sundays, II-class Sundays) OK: 2027-12-05 Adv2, 06-20 Pent5 | "tamquam propria, in Missis de festo et votivis Ss.mae Trinitatis": proposed `if (key === 'Pent1' \|\| votive Trinity) return 'SS. Trinitate'` |
| 456 (495) | 21 | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 457 (496) | 21 | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 458 |  | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | OCR gap. 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 459 |  | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | OCR gap. 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 460 |  | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | OCR gap. 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 461 |  | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | OCR gap. 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 462 (498) | 21 | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 463 |  | OK | preface60: B. Maria Virgine (S0815, S0915, C79s outside Christmastide), S. Ioseph (S0319), Apostolis (S0511), Dominico (S0524, S1112), Francisco (S1004), Communis, Defunctorum | OCR gap. 459-461 (Order's Prefaces) read in the OCR as part of n. 457-458 |
| 464 (500) | 21 | OK | ordo.js canon; properCanon() |  |
| 465 (501) | 21 | OK | ordo.js canon; properCanon() |  |
| 466 (502) | 21 | OK | ordo.js commConv60 (no Confiteor; "Corpus Christi. Amen"; ruling 3 Dec) |  |
| 467 (503) | 21 | OK | ordo.js commConv60 (no Confiteor; "Corpus Christi. Amen"; ruling 3 Dec) |  |
| 468 (504) | 21 | OK | Communion alleluia in Paschaltide; Postcommunions as Collects; Humiliate (ORATIONS sp); "Ite" always (yr60 dismiss ite, req at Requiems); blessing |  |
| 469 (505) | 21 | OK | Communion alleluia in Paschaltide; Postcommunions as Collects; Humiliate (ORATIONS sp); "Ite" always (yr60 dismiss ite, req at Requiems); blessing |  |
| 470 (506) | 21 | OK | Communion alleluia in Paschaltide; Postcommunions as Collects; Humiliate (ORATIONS sp); "Ite" always (yr60 dismiss ite, req at Requiems); blessing |  |
| 471 (507) | 21 | OK | Communion alleluia in Paschaltide; Postcommunions as Collects; Humiliate (ORATIONS sp); "Ite" always (yr60 dismiss ite, req at Requiems); blessing |  |
| 472 (508) | 21 | OK | Communion alleluia in Paschaltide; Postcommunions as Collects; Humiliate (ORATIONS sp); "Ite" always (yr60 dismiss ite, req at Requiems); blessing |  |
| 473 |  | OK | ordo.js voice directions (as 1939; see section 2 for "Orate fratres aloud") | OCR gap. 473-475 OCR gaps (Roman 509-511) |
| 474 |  | OK | ordo.js voice directions (as 1939; see section 2 for "Orate fratres aloud") | OCR gap. 473-475 OCR gaps (Roman 509-511) |
| 475 |  | OK | ordo.js voice directions (as 1939; see section 2 for "Orate fratres aloud") | OCR gap. 473-475 OCR gaps (Roman 509-511) |
| 476 (512) | 22 | OK | ordo.js voice directions (as 1939; see section 2 for "Orate fratres aloud") | 473-475 OCR gaps (Roman 509-511) |
| 477 (513) | 22 | OK | app.js singLines, dismiss chant (ruling: the priest sings the Ite, M65 n. 478) |  |
| 478 (514) | 22 | OK | app.js singLines, dismiss chant (ruling: the priest sings the Ite, M65 n. 478) |  |
| 479 (515) | 22 | OK | solemnDay(): solemn tone Sundays and feasts, ferial on ferias (temporalClass 4), vigils, Ember days, IV-class votives, Requiems |  |
| 480 (516) | 22 | OK | solemnDay(): solemn tone Sundays and feasts, ferial on ferias (temporalClass 4), vigils, Ember days, IV-class votives, Requiems |  |
| 481 (525) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |
| 482 (526) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |
| 483 (527) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |
| 484 (528) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |
| 485 (529) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |
| 486 (530) | 22 | N.A. |  | altar, cloths, cross and candles, cruets |

### Summary, M65 Rubricae generales (1960)
Rows: 371 (nn. 1-125, 241-486). OK 252, WRONG 7 (6 bugs), NOT IMPL. 16, N.A. 96.
WRONG:
1. **R. 122 rose on weekdays**: Adv3 said on Advent ferias (2027-12-14, 12-16) is rose; rose only "in Officio et Missa diei dominici tantum".
2. **R. 363 / 430 Requiems lose their Tract (and the funeral its Dies irae)** when opened from the panel: massSequence() applies the IV-class votive rule (R. 353) to Requiems (rubrics60 returns votive: 4 for any Mass not of the day). Probe 2027-06-21 C114o, C114a.
3. **R. 429 Vigil of Pentecost with the five prophecies** (2027-05-15 Pasc6s), the 1939 form; 1960 has lessons before the Epistle only on the days of R. 428-429 (Q8).
4. **R. 447 Epiphany (6 Jan) Common Preface** (2027-01-06).
5. **R. 451 Ascension Day Common Preface** (2027-05-06).
6. **R. 455 a Trinity Sunday Common Preface** (2027-05-23).
NOT IMPL. (low priority): Forty Hours / Exposition votives (R. 315-322), external solemnities (R. 323-328), the votive Mass of the Pope's anniversary (R. 329), the votive Mass Pro Fidei propagatione (R. 333; the prayer is done), omission of the foot prayers after another liturgical action (R. 388).

---------------------------------------------------------------------------------------------------------------------------
## Questions for Joseph
- **Q1 (X.1, I.3).** Where the 3rd prayer is "ad libitum", the site shows "None" until one is chosen, so the page has two prayers. I.3: "tres saltem Orationes dicantur". Default to one prayer (which?), or leave the choice but mark it required?
- **Q2 (XVII vs XIII.6).** XVII: "Si de Feria agendum sit ... dicatur Missa praecedentis Dominicae, omissis Gloria in excelsis et Credo, et uno Versu post Responsorium cum Alleluia"; XIII.6: "In Feriis vero [Alleluia] totaliter omittuntur, uti etiam in Missa Dominicae, quae dicitur praedictis ferialibus diebus". The site follows XIII.6 (no Alleluia on ferias per annum). Confirm.
- **Q3 (colours).** Rose on Gaudete/Laetare in the 1939 calendar? The 1939 list has five colours only.
- **Q4 (colours).** Vigil of the Ascension: violet (Ordo 1944, 17 May; M39 p. 233) or white (De coloribus 1, "praeterquam in Missa Rogationum" excepts only the Rogation Mass)? The site keeps violet.
- **Q5 (Ritus servandus, ministri-iv-2).** The Missal: "dum cantatur Gloria in excelsis in Dominicis diebus, et in festis Duplicibus, vel Kyrie eleison, quando Gloria in excelsis a Septuagesima usque ad Pascha non dicitur". The Caeremoniale 1869 n. 1022 adds "in Dominicis Adventus". On the Sundays of Advent should the subdeacon bring the chalice during the Kyrie (Caer.) or at the entrance (the Missal's words, as the site does now)?
- **Q6 (Ritus servandus, ministri-vii-2).** Vigil of Christmas (Dec24) and other privileged vigils: the thurifer list ("in festis Simplicibus, et supra, et in Dominicis diebus ...") names no vigil. The site gives incense on Dec24 (1960 class I). Incense on the Vigil of Christmas, or not?
- **Q7 (De defectibus IX.4).** "Si plures Missas in una die celebret, ut in Nativitate Domini: in unaquaque Missa abluat digitos super aliquod vas decens, et in ultima tantum percipiat digitorum ablutionem." The Missal prints the detailed rubric only at Christmas (pp. 19-20). Should the site give the same ablution directions at the 1st and 2nd Masses of All Souls (S1102, S1102_2), when one priest says all three?
- **Q8 (M65 R. 428-429, 393 c).** Vigil of Pentecost in the 1960 calendar: M65 lists lessons before the Epistle only "in vigilia et festo Nativitatis Domini; in feriis IV Quatuor Temporum; in feria IV hebdomadae IV Quadragesimae; in feria IV Hebdomadae sanctae" and five "in sabbatis Quatuor Temporum". The site shows the 1939 Vigil with its five prophecies. Does the 1965 Missal print the Vigil Mass without the prophecies (Introit "Cum sanctificatus", as the Roman reform of 1955)? If so, from which page?

