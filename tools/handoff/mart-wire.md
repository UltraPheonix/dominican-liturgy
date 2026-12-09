# Martyrology 1890 at Prime (1909 Office): state when paused (10 Dec 2026)

Paused by Joseph ("Martyrology later, finish the Offices first"). NOTHING is wired yet: build.py and the data are unchanged
on this branch; Prime still says "Finítis quæ de Martyrologio pronuntiánda sunt (in præparatione)". This file holds what was
found so the next agent does not repeat it.

## Where the book puts it (checked on the scans)
- Breviary 1909 vol 1 pdf 111 (book p. 25), printed after Lauds: "AD PRETIOSA. Finitis quæ de Martyrologio pronuntianda sunt,
  et responso Deo grátias, dicatur Pretiósa. hoc modo :". Prime itself (pdf 113-119, pp. 27-33) ends at "Benedicámus Dómino.
  ℟. Deo grátias." with no word on the Martyrology.
- Rubr. gen. § XXXVI (vol 1 pdf 69): if Matins are said in sero, "Pretiósa non est dicenda tunc immediate post illas, sed
  reservetur, ut dicatur immediate post Primam".
- Martyrology 1890 pdf 8R (Rubricæ Martyrologii): "Lectio Martyrologii recitatur quotidie in choro post Laudes, vel post Primam,
  quando Matutinæ in sero præcedenti dicuntur." The site's slot (end of Prime, before Pretiosa) is the second of these.
  QUESTION for Joseph: keep it only at Prime, or show it after Lauds (the book's normal place)?
- Opening: none ("Lector non petit benedictionem ... absolute incipit"); heading = date line + " : Luna" + age; movable feasts
  right after Kalends and Luna; closing "Et álibi : ... ℟. Deo grátias." (front.conclusio). Next day's entry: "Legitur autem
  semper præcedenti die Lectio illa, quæ memorias Sanctorum sequentis diei continet" (pdf 8R).

## Luna (verified)
- Book: tables pdf 5R-7R; GN 13 (2026) = epact xj = letter l; GN 14 (2027) = epact xxij = letter C (table 1900-2199, pdf 6R).
- Age = days since the last day whose calendar epact label equals the year's epact, + 1 (labels: 1 Jan = *, then one less a day;
  lunations alternately 30 and 29 days from 1 Jan, xxv+xxiv share 5 Feb, 5 Apr, 3 Jun, 1 Aug, 29 Sep, 27 Nov; 21 Dec = *).
  The book's exemplum (pdf 6R): epact vij -> 1 Jan Luna 8, 24 Jan Luna 1: agrees.
- Checked against the printed day tables (letter C): 1 Jan 23, 2 Jan 24, 3 Jan 25, 4 Jan 26, 19 Jan 11, 20 Jan 12, 4 Feb 27,
  5 Feb 28, 6 Feb 29, 7 Feb 1, 8 Feb 2, 9 Mar 1, 10 Mar 2, 11 Mar 3: all agree. Divinum Officium's 1954 data on the site
  (data/office/YYYY) gives the same for 1 Jan (23), 22 Feb (16), 10 Mar (2), 11 Mar (3), 12 Mar (4).
- Day tables show "25" (arabic) with xxvi in 29-day lunations (4 Feb: one F = 1, the other F = 30); untested years only.
- Special rules still to code: Golden Number 1 (one day less 1 Jan - 4 Kal. Feb, except under P; pdf 6R); leap year 24/25 Feb
  (front.bissextile_23/24).
- QUESTION: the words for the age (not printed): "Luna vicésima tértia" etc.; 18/19/30 as "décima octáva / décima nona /
  trigésima" (the book's explicatio has "trigesimam") or DO's "duodevicésima / undevicésima / tricésima"?

## Movable feasts: the headings are NOT all the reading day
- Reading day (feast = next day): Septuagesima, Ash Wednesday, Palms, Cena Domini, Ascension, Pentecost, Trinity, Corpus Christi,
  the Tuesday/Friday Passion feasts, Translatio S. Catharinæ, Sacred Heart (print "Feria quinta in Octava").
- Feast day (announce the day before): Inventio ("Dominica intra Oct. Epiphaniæ, vel ... Feria quarta": Breviary pdf 355-356
  confirms the feast is on that Sunday, or Wed 9 Jan if Epiphany is a Sunday), Patrocinium S. Joseph (Breviary table pdf 24:
  "Dominica ij. post Octavam Paschæ. Patrocinium"), Purissimi Cordis ("Dominica j. post Oct. Trinitatis").
- Easter: "Hac die" is read ON Easter before the Kalends (its text has an unread patch: in præparatione).
- Impeded feasts (e.g. 2 Feb 2027 = Tuesday after Sexagesima, Purification "semper suo die", Rubr. gen. pdf 43): where the
  announcement goes is a QUESTION.
- The site's 1909 calendar does not yet celebrate these movable feasts (26 Jan 2027 shows B. Margaret).

## Hand changes / slips (decision 3), checked on the scan
- Apply (rank, clear): 01-17 and 01-20 erased word -> "Festum Duplex"; 01-18 "tum" inserted -> "Festum totum Duplex";
  01-21 "totum" struck -> "Festum Duplex"; 01-19, 01-24, 02-09, 02-19, 02-25, 03-02, 03-10 "Semi" inserted -> "Festum Semiduplex";
  02-04 "Festum" struck -> "Duplex."; 02-06 "Festum Duplex" struck -> removed.
- Unclear (show in præparatione until Joseph decides): 02-03 ("Simplex" struck, "tu" with a caret under "Festum"),
  02-12 (insertion mark between Festum and Duplex, no word seen), 02-14 (mark over Duplex), 03-01, 03-04, 03-06 (not yet viewed).
- Not rank changes (print kept): 01-03 ticks over Octava/sancti and a stroke on the L of Lectiones; 02-08 ")" after Duplex.
- Printed slips: 02-11 (slip replaces the covered opening: slip + text from "In Africa"); 02-20 (star and "V" at the drop
  capital: slip read first?). QUESTION on 02-20 placement.
- Handwritten slip 01-14/15 (B. Francis de Capillas, with the Holy Name moved by hand to "Dominica prima post oct. Epiphaniæ"):
  not a rank change; conflicts with the 1909 Breviary (Holy Name 15 Jan): print kept, QUESTION.
- Entries with unread patches (01-19, 01-30): in præparatione. Eye-read epact labels wrong in the JSON: 01-03 (xxviii), 01-04
  (xxvii), 03-09 (xxii); the build must not use them.
- "✠ Anniversarium." (02-04) is a red rubric, not read.
