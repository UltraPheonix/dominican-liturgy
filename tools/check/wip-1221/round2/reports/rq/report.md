# rq report (22 Dec 2026, on v615; worktree /tmp/wt-rq, uncommitted)

Sources seen on the image: Missale O.P. 1965 (M65; Joseph's Drive, 1965_Missale_OP.pdf, copied to the laptop, qc1221/rq, by the way tools/WORKING.md gives; the pdf pages are
given below). The Missal of 1939 (M39) from its text on file, tools/sources/m39pages and rubrics.html (no image of it here). Ordo 1944 (q.py), Ordo 2026 (tools/sources/ordo_op_2026.txt).

## JOB 1: the Mass
### 1. The 14 dates without a Mass (1960)
Cause: js/mrank60.js names the Masses EpiDom1 and PentDom1 rightly (R. 17; Ordo 2026), but data/masses.js had neither: the 1939 Missal has not these Masses (its Sundays are the
Holy Family and the Trinity), and on 2 Dec Joseph left them "not available yet" because no Dominican book has their chant (tools/handoff/RULINGS.md l. 193). His later rulings
(3 Dec 17:07: the 1960 books give the texts the 1939 Missal lacks; "texts only until a Dominican source is found", St Pius X, St Joseph the Worker) cover the case.
Done: tools/cal60/m65_masses.py (new) writes both from M65: pp. 27-28 (pdf 46-47) and 199-200 (pdf 134-135), every word read on the image and compared with the Vulgate word by word.
Text without notes, except the Offertories and the Communion that the Graduale 1950 has with the same words (6611, 5467, 6592). English: Douay; the Secret and Postcommunion of EpiDom1
from the St Dominic Missal; the other four prayers "AI translation". No Alleluia, Gloria, Credo on these ferias (rubrics printed there). 1096 days x 2 calendars: 0 without a Mass.
### 2. The points of mass/report.md
- A1 and A2 were already right in v615.
- A1 bis (found now, A): 29, 30, 31 Dec in 1960 and 30 Dec 2028 in 1939 had the whole third Mass of Christmas (Isaias 52, Hebrews 1, John 1, Sequence). M39 p. 28 "Die infra Octavam
  Nativitatis" = M65 pp. 20-21 (pdf 43), Ordo 1944 30 Dec "Missa de die infra oct. Nat. Puer natus": Titus 3, Luke 2 "Pastores loquebantur", no Sequence. Corrected.
- B1: 28 Dec 1960: violet, no Gloria, no Alleluia, as M39 (De coloribus n. 4 "extra Dominicam"; XIII.6), by Joseph's rule of 3 Dec (1960 = the calendar only); Ordo 2026 also prints violet.
- B2: the Vigil of Pentecost 1960 has the Gloria (M39 p. 241 and 242; M65 p. 185 "Dicitur Gloria in excelsis"). Corrected.
- B3: 28 April 1960, St Paul of the Cross: his proper Mass Christo confixus, M65 pp. 420-422 (pdf 257-258), new key S0428_2, with his own three prayers as M39 pp. 420-421 prints them (they were on the site).
  Still "N.": the Common offered as an alternative for Bl. Fra Angelico, 18 Feb 2028 (no Dominican book on file has prayers of his).
- B4: Sunday II after Pentecost 1960 and its ferias: "Dominica II post Pentecosten", green, no Sequence (M65 p. 203, pdf 136). 1939 unchanged (M39 p. 262 prints the Sequence).
- B5: both right: 1939, Rubr. 1924 XXIX.4 (first day free of Totum Duplex I-II cl.: 5 April is St Vincent, so 6 April, as the 1954 Office); 1960, M65 R. 89 a (Monday after Low Sunday).
### 3. Found while checking against the Ordo 2026 (365 days, colour, Gloria, Alleluia, Preface) and the Missals, corrected
- 1960, 7-12 Jan before the Sunday: Alleluia, Sequence and proper Communicantes taken out (M65 p. 25, pdf 45). 1939, within the octave of the Epiphany: the Sequence taken out (M39 p. 36 "excepta Sequentia").
- 1960, 2-5 Jan: no Alleluia, and the prayers of those ferias (M65 p. 21-22, pdf 43-44: Deus qui salutis, Muneribus nostris, Haec nos).
- 1960, ferias after the Ascension: one Alleluia verse, no proper Communicantes (M65 p. 184, pdf 127); 13 Jan 1960 no proper Communicantes (M65 p. 28-29). The procession of Ascension Day no longer offered on the days after it.
- Both calendars: ferias after a resumed Sunday after the Epiphany (Epi3r-Epi6r): the Alleluia taken out (M39 XIII.6, XVII).
- 1939, 30 Dec (the Sunday's Office transferred): its Alleluia restored (it has Te Deum and Gloria; XIII.6 speaks of ferias).
- 1960, 24 April (Crown of Thorns): Preface of the Holy Cross (M65 R. 449 a; p. 419, pdf 256).
- gabc/4933.gabc (Offertory of the Sunday after Christmas): "firavit" -> "firmávit" (M39 p. 27; M65 p. 20), notes unchanged. orations.js S1228 "hodierna" -> "hodiérna" (M65 p. 362, pdf 227).
- St Pius X and the source line: "Missale O.P. (1960)" -> "(1965)", the date of the book.
### For Joseph
- EpiDom1/PentDom1 now show the Missal's text without notes. On 2 Dec 2026 he left them "not available yet" for want of a Dominican chant; his rule of 3 Dec (1960 books for what the 1939 Missal lacks,
  texts only, as for St Pius X) was followed. If he wants the old state, take the two keys out of data/masses.js.
- 28 April 1960: M65's own Mass (Christo confixus) is given; the Ordos 2025-2027 cite the Common Iustus ut palma (M39 p. 22*) with his prayers. The Missal was followed, as for St Pius X.
- 1960, Preface of Corpus Christi (site: Nativity, as M39) and of the Transfiguration (site: Trinity, as M39): M65 (pp. 202, 498-499) prints none and the Ordo 2026 gives the Common Preface. Left as it is.
- 28 Dec 1960: M65 p. 362 prints the Alleluia, and the Ordo 2026 has "Gloria"; the site follows his ruling (1939 rules: none). 
- 18 Feb 2028, optional Mass of Bl. Fra Angelico from the Common: the prayer still has "N.", as the Missal prints a Common.
### Not done / seen, not changed
- 1960: the commemoration on 28 April is headed "B. Ludovici" (the 1939 title); in 1960 he is "S. Ludovici".
- M39 was checked on its machine text on file (m39pages), not on an image: there is no copy of the book here or on the laptop.
- Four booklets were opened after the change (priest, readings, choir on 29 Dec; people on 4 Jan), not every date.
### Also corrected
- js/mrank60.js: Memoriae the Ordo marks "in SFAS" (United States) are no longer listed for the whole Order (21 days in 2026-2028).
- data/search.js: the three new Masses added to the search.
- A3: not a fault. The priest's booklet of Holy Thursday 2027 is ready after 175 s when run alone (483 pages).
### Checks
- Engine sweep, 1,096 days x 2 calendars, old against new: only the days named above change; 0 days without a Mass, 0 errors (/tmp/qc/out/rq/t/diff.py).
- The 70 corrected days from today to 2028, all five forms: 350 pages, 0 errors, 0 empty chants (rf0-4.json).
- tools/check/mass_sweep.py: 224 cases, 0 flagged. tools/cal60/test60.js: same result as v615. ask_test 80/80.
- Files: js/app.js, js/mrank60.js, data/{masses,orations,readings33,kalendar60,search}.js, data/r33/{adv,pent,s04,s09}.js, gabc/4933.gabc, tools/cal60/{m65_masses.py (new),kal60.json,keys60.py}.
