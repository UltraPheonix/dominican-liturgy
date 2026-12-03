# massfix helper state (3 Dec 2026)
Task (main): 1 kyriale39 Gloria/weekday line; 2 rubrics60 non-Office Gloria (R. 393 b); 3 friars follow-ups (1960 Communion
M65, Low Mass last Gospel standing, Sunday-repeat feria check); 4 anticipated Sundays 1939 (Rubr. III.4, p. 47);
5 showLacking cal/prov, votive footer Missal pages, votive season by date; 6 tests (Chrome under flock /tmp/browser.lock,
test60, apply_fixes --dry, mass_sweep, year_check). No push.

## Progress
- read README, RULINGS, year2027_report, year_check/friars/blesseds states, BROWSER_LOCK.
- DONE (local, node --check OK, tested in Chrome under the lock, /tmp/mf/pw.py + /tmp/mf/c*.json):
  1. js/app.js kyriale39(): the "no Gloria on a weekday -> null (VIII)" line now only for o.kind temporal/vigil (G28 p. 136*
     VIII "Profestis diebus"; p. 130* V; p. 134* VI; M39 App. pp. 33-34). Chrome 1939: S0130b 30 Jan VI, C79s 6 Feb V,
     S1228 28 Dec I (Ite II), Quad4w/Pent7 feria still VIII.
  2. js/app.js rubrics60() else-branch: festive Mass (not temporal, not the feria, not Rogations/Ember) keeps the Gloria
     (M65 R. 393 b; 394 b). Chrome 1960 17 Feb 2026 S0217b (Memoria, R. 270 b, Septuagesima): gloria true, Kyrie VI; the
     feria 5a: no Gloria.
  3. Friars: tools/rubrics/ordo_directions.py builds new ORDO.commConv60 (M65 p. l, nn. 3-7: Ecce Agnus Dei, Domine non sum
     dignus x3, "Corpus Christi. Amen", no Confiteor/venia/prostration) -> regenerated data/ordo.js (diff = that section
     only; the generator reproduced the old file byte for byte first). js/app.js drawOrdo uses it when cal60().
     data/friars.js: F39/F40 now cal '39'; new F48 (Low Mass: friars stand for the last Gospel, before its Dominus vobiscum).
     Sunday-repeat feria: friarsProstr gives A (Pent7 8 Jul 2027, both calendars: prostration at the Collect and the Canon).
  4. js/mrank.js markAnticipated(): Sunday after the Epiphany with no Sunday in January and no place after Trinity ->
     first vacant day after the Octave (M39 p. 39 rubric before Dom. I post Oct. Epiph.; Rubr. III.4 p. 47); kept as a
     resumption day (o.resume {anticipated:true}); day() labels the Masses and pushes commems {kind:'sunday', anticipated:
     true, key}. 2026: 14 Jan Epi4; 2027: 14 Jan Epi3 (St Hilary Duplex: Sunday in choir, feast outside). lastGospelOf39 on
     S0114: Matthew 8:1-13 (2027), 8:23-27 (2026).
  5a. calBits() helper (writeHash + showLacking). 5b. source footer: "Missale O.P. (1939), pp. ..." when the note says the
     page is the Missal's (33 Masses incl. C44cor/C61ang/C63pp). 5c. state.seasonDate: a votive picked with a date keeps
     the date's season (C44cor 7 May 2027: Paschal Alleluias; 5 Mar: Tract), and d= stays in the hash.
- NEXT: check the Sunday's Collect is in the St Hilary Mass (2027), showLacking with a real prov, then test60,
  apply_fixes --dry, mass_sweep, year_check reruns, report.

## Helper 2 (took over 3 Dec ~07:35)
- Checked /tmp/mf/o3.json (07:05): St Hilary 14 Jan 2027 Low shows the anticipated Sunday's Collect (Epi3); showLacking keeps
  prov=5 in the hash. Task-1 list = DONE except the final test runs.
- Plan: rubric_audit.md WRONG items (memoriasOf Low, III.4 Adv IV/Pasc5, St Thomas Wed votive, Calasanctius, rose, S0727,
  s'aecula, XII.3), then St Pius X 1939 (k_build.py), C44cor T.P. Alleluia, then test60 / apply_fixes --dry / mass_sweep.
- 3 Dec ~08:30 DONE (node --check OK; NOT yet browser-tested):
  * mrank.js: resumed/anticipated Sunday commem {kind sunday, privateOnly} (III.4; Ordo 1944 24 Jan); Advent IV under
    Dec24 -> Adv4 "Outside choir" + privateOnly memoria (pp. 16-17); markResumptions o.extraChorum (Pasc5 impeded, Sunday
    with no vacant day) -> Sunday Mass outside choir (III.4); Duplex+ impeded feast before the major feria (VIII.1; Ordo
    1944 20 Mar, 16 May); noPrivate on feria/vigil Mass under I/II cl. (IV.2) and Litaniis (IV.4); S0307 Wednesday votive
    {weeklyVotive, votivePA} (V.1, p. 39*); others weeklyVotive.
  * app.js: privMass()/rogMem(); memoriasOf keeps privateOnly at Low (1939), feria/vigil/Sunday Mass at Low gets the
    Office memoria (IV.2-3); Rogation feria commem -> m:Litaniis (+m:AscVig); lastGospelOf39 anticipated only when said;
    chip opens S0307 votive form; rubricsOf weekly VPA Gloria outside Sept.; CREDO_FEAST S\. Joseph\b; rose 1939 ->
    violet "(or rose, Ordo 1944)"; gabcText <sp>'ae</sp> -> ǽ etc.; Requiem panels link new C114t.
  * data via tools/audit/fixes/MF.json (applied): S0727 red; new Mass C114t (3rd/7th/30th day, p. 116*, read on scan).
- Coordinator added (08:30) rubric_audit section 2: 7 bugs (ordo.js collect/offerDial adv, Orate fratres voce mediocri,
  end.adv[9] !req + pageerror on C114a 2027-06-16, foot.adv Passiontide, holds() chky Sundays, dayRank().thur 1939,
  ministri-xix-3). TODO after.
- 3 Dec ~09:15: Chrome-tested (under the lock; /tmp/mf/t1-t3.json -> r1-r3.json): Low/conv prayers 28 Jul, 22 Feb, 3 Jan,
  19 Mar, 3-4 May, 14 Jan 2027, 24 Dec 2028 all as the Ordo 1944 patterns; S0727 red; Calasanctius no Credo; Adv3 1939
  "Violet (or rose, Ordo 1944)", 1960 rose; s'aecula fixed; C114t opens; section-2 directions (right side, Orate voce
  mediocri, Requiem end, Passiontide entrance, chky, thur on Ember/Advent ferias, one prayer) as expected; 0 page errors.
  Section 2 done: tools/rubrics/ordo_directions.py (regenerated data/ordo.js), app.js holds() (chky dr.sun, onepr, nogp),
  dayRank thur 1939 (timeFeast), fullIntroit Quad5f keeps GP. C114a pageerror NOT reproduced (no errors on direct load
  or panel click).
  Also: weekly votives dropped when the Anniversary is the one conventual Mass (V.1); votivePA Mass prayers by votive rite.
- Coordinator added (09:10) section 4 (1960): R.122 rose Sunday only; massSequence votive-4 !isRequiem; R.428-429 Pent
  Vigil prophecies (check M65); preface60 Epiphany/Ascension f=39/Trinity; then section 3 Christmas I-II ablution (last).
- 3 Dec ~10:10 DONE (node --check OK), to be Chrome-tested:
  * 1960: rose Sunday only (R. 122); massSequence votive-4 not for Requiems (R. 363/430); preface60 Epi md 106, Asc f 39,
    Pent1/C39trin Trinity (R. 447, 451, 455 a); Vigil of Pentecost short form (M65 pp. 185-186 read on the scan, pdf
    125-126: Introit Cum sanctificatus, no prophecies) in 1960 always and in 1939 at Low (M39 p. 160 "In Missis privatis
    hujus Vigiliae, omissis Prophetiis"; Ordo 1944 27 May): app.js pentVigilShort() (Introit = C76s's 5545, Epistle,
    Alleluia, last Tract).
  * St Pius X 1939: tools/m39/k_build.py ADD row 0903 "S. Pii X Papæ et Conf.", Totum Duplex II classis, S0903 (M33
    supplement pdf 575-576 read); k_build now also reproduces 0113 null (FIX); rebuilt data/kalendar39.js: diff = 0903 only.
  * C44cor Introit T. P. Alleluia: G28 "Modi Communes cantandi Alleluia, Tempore Paschali, post Officium Missae" (djvu 10
    left), mode III, read note by note = G50's formula (GregoBase 5822/5925/7034/5033); appended in gabc/op-g28-c44cor-in.gabc
    (gregorio OK); English "(P.T. Alleluia, alleluia.)" in tools/g28/wire_masses.py (rerun); note via MF.json.
  * MF.json: C114t moved last in the votive list (chained entry) so C2/C3 index adds stay valid; apply_fixes --dry 0 conflicts.
- 3 Dec ~10:35: Chrome r4 OK (Pius X 1939 S0903 TD II cl., Kyrie I, no Credo; C44cor T.P. Alleluia in Paschaltide only;
  Pasc6s 1939 Low short / conv prophecies; 1960 prefaces Epi/Asc/Trinity; Adv3 weekday 1960 violet; C114o 1960 Tract+Dies
  irae). Fixed: votive form not treated as its feast's I class (c1) -> St Thomas votive gets the season's prayer.
  Section 3 IX.4: Christmas ablutions (ordo_directions.py xmas12/xmas3, holds()). All Souls left (audit Q7).
  apply_fixes --dry conflicts (9 at ~10:15) were C2.json/C3.json "add" entries at sections[4].items[15..23], shifted by my
  C114t insertion; fixed by a chained MF.json entry moving C114t to the end: 0 conflicts.
