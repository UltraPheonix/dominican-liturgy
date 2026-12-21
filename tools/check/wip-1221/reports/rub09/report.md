# rub09: the 1909 Office against its general rubrics (426 days, 2026-11-01 to 2027-12-31)

Checker rub09, 21 Dec 2026. Read-only; site = /tmp/wt-qc (v606), data/office1909. Scripts are in this folder; every one was written from the
rubric text. Sources used: the 1909 Breviary (general rubrics, pages), the Completorium of 1911, the Ordos of 1913 and 1916. Nothing here rests on 1924, 1933 or 1944.
`ledger.tsv` in this folder has one line for each of the 208 numbered paragraphs of the general rubrics; it replaces a table by sections (section 7 gives the count).
"v1 pdf 379" = volume 1, pdf page 379. **[img]** = I saw the page image. **[text]** = machine text of the page, not the image.
"From today" = 21 Dec 2026 onward. Severity A/B/C and CONFIRMED/SUSPECTED as in the brief.

## 1. The next days first (21 Dec 2026 to 13 Jan 2027)

**1. 23 Dec 2026 (and 23 Dec 2027), Vespers. A, CONFIRMED.**
Site: Vespers of the feria (Ps 126-130, "Ecce dies véniunt", Cónditor alme, prayer Excita), the feast only as a Memoria. Should be: II Vespers of the feast
(2026 S. Dominic of Silos, Duplex; 2027 B. Joannes Massias on the site's own calendar), then Memoria of Advent with "O Emmánuel".
Proof: § XV, § XXV n. 2, 10. The Vigil begins at Matins; it has no I Vespers. Ordo 1913 and 1916, 23 Dec: Vespers of the feast, "In V. m. sequ. (Ana: O Emanuel)", "In V. m. Dom. per Ant. O Emmanuel".

**2. Compline, short responsory "In pace in idípsum" outside Lent. A, CONFIRMED. 128 days, 113 from today.**
Site: "In pace in idípsum * Dórmiam et requiéscam". Should be: "In manus tuas, Dómine" (with its Alleluia where item 3 or Paschaltide asks for it).
Proof: v1 pdf 379 p. 293 [img] "Capitulum Tu in nobis es. et ℟. In manus tuas. per totum annum dicantur ad Completorium, nisi aliter signetur"; In pace is printed only for
"A Sabbato post Cineres ad Sabbatum ante Dominicam in Passione", v1 pdf 238 p. 152 [img] and pdf 445; Innocents, v1 pdf 857 p. 771 [img] "℟. In manus tuas. dicatur cum duplici Allelúia";
Ordo 1916, 28 Dec: "In Compl. R. In manus... cum Alleluia".
Cause: tools/b09/build.py, Compline: `inpace = w in (0, 6)`, that is, every Saturday and Sunday, plus the propers.
Dates: 2026-11-01, 11-07..08, 11-14..15, 11-21..22, 11-28..29, 12-05..06, 12-12..13, 12-19..20, **12-24..2027-01-01**, 01-05..06, 01-09..10, 01-12, 01-16..17, 01-23..24, 01-30..31,
02-06..07, 03-13, 04-03..04, 04-10..11, 04-17..18, 04-24..25, 05-01..02, 05-05..06, 05-08..09, 05-15..23, 05-26, 06-05..06, 06-12..13, 06-19..20, 06-26..27, 07-03..04, 07-10..11, 07-17..18,
07-24..25, 07-31..08-01, 08-07..08, 08-14..15, 08-21..22, 08-28..29, 09-04..05, 09-11..12, 09-18..19, 09-25..26, 10-02..03, 10-09..10, 10-16..17, 10-23..24, 10-30..31, 11-06..07, 11-13..14,
11-20..21, 11-27..28, 12-04..05, 12-11..12, 12-18..19, 12-24..31.
And the reverse in Lent: see item 17.

**3. The double Alleluia of the short responsories is missing. A, CONFIRMED.**
Site today, 21 Dec, Terce: "In omnem terram * Exívit sonus eórum". Should be: "In omnem terram exívit sonus eórum, * Allelúia, allelúia."
Proof: § XVI n. 2 (Totum Duplex); § XX (octave days of three lessons); § XXII n. 2 (every day in solemn octaves, also on Duplex and Simplex feasts in them); v1 pdf 300 p. 214 [img] "Ab hac die usque in crastinum Octavæ Epiphaniæ exclusive,
quotidie dicuntur Responsoria Horarum cum Allelúia, excepto festo sanctorum Innocentium"; v1 pdf 343 p. 257 [img], "etiam in festis Sanctorum"; v1 pdf 856 p. 770 [img] counts Prime among these Hours; v2 pdf 1147, 258 [text]. Compline: Completorium 1911
p. 7 "addito vel omisso Allelúia, juxta Rubricas", p. 40 "R. In manus tuas. cum Allelúia. quotidie dicatur usque ad Octavam diem Epiphaniæ inclusive, etiam in Festo et in Octava Sanctorum Innocentium Martyrum".
At Terce, Sext and None the site has only a note for "full rubrics"; at Prime and Compline not even that.
Rightly without: Innocents on a weekday, Prime to None; the Advent Sunday in the octave of the Conception, 13 Dec 2026 and 12 Dec 2027 (§ XXII n. 5; Ordo 14 Dec 1913 and 10 Dec 1916 "RR. hor. sine Allel."); everything from Compline of the Saturday before Septuagesima (v1 p. 331 [img]).
- **Terce, Sext, None: 75 days (66 from today):** 2026-11-03..07, 11-11, 11-15, 12-09, 12-14, 12-21; 2027-01-11, 01-17, 01-20..23, 05-25..26, 06-07, 06-11, 06-15, 06-24, 07-01, 07-03..05, 07-14, 07-25..26, 08-07..10, 08-16..21, 08-24, 08-28..09-04, 09-15, 09-21,
  09-30, 10-05..11, 10-18, 10-21, 10-28, 10-30, 11-03..07, 11-11, 11-15, 12-06, 12-09, 12-11, 12-13..14, 12-21. (t3d.py)
- **Prime: 145 days (124 from today):** 2026-11-01, 11-03..09, 11-11, 11-15, 11-21, 11-25, 11-30, 12-08..12, 12-14..15, 12-18, 12-21, 12-25..27, 12-29..2027-01-01, 01-05..13, 01-15, 01-17, 01-20..23, 05-23..26, 06-04, 06-06..07, 06-11, 06-15, 06-24, 06-29..07-06,
  07-09, 07-14, 07-16, 07-22, 07-25..26, 08-04..11, 08-15..22, 08-24, 08-28..09-04, 09-08, 09-14..15, 09-21, 09-24, 09-29..30, 10-02..11, 10-15, 10-18, 10-21, 10-24, 10-28, 10-30, 11-01, 11-03..09, 11-11, 11-15, 11-21, 11-25, 11-30, 12-06, 12-08..11, 12-13..15,
  12-18, 12-21, 12-25..27, 12-29..31. (t3d.py)
- **Compline, both Complines: the full list by my own count (compl.py). 259 evenings have the double Alleluia, 229 of them from today** (site's present calendar; the date is that of the evening):
  2026-11-01..11, 11-14..15, 11-20..21, 11-24..25, 11-29..30, 12-07..11, 12-13..15, 12-17..18, 12-20..21, 12-24..2027-01-17, 01-19..22, 04-03..06-07, 06-10..11, 06-14..15, 06-23..24, 06-28..07-06, 07-08..09, 07-13..16, 07-21..22, 07-24..26, 08-03..11, 08-14..24,
  08-27..09-04, 09-07..08, 09-13..15, 09-20..21, 09-23..24, 09-28..10-11, 10-14..15, 10-17..18, 10-20..21, 10-23..24, 10-27..11-11, 11-14..15, 11-20..21, 11-24..25, 11-29..30, 12-05..15, 12-17..18, 12-20..21, 12-24..31.
  The site has it on only 37 of them: 2027-01-11, 04-05..09, 04-12..16, 04-19..23, 04-26..30, 05-03..04, 05-07, 05-10..14, 05-27..06-03. **Missing: 222 (192 from today).** It never has it where it should not.
  Edges: 12 Dec 2026 without (Vespers from the Chapter are of the Sunday); 23 Jan 2027 without (item 43); Easter Sunday to Friday and the Triduum have no responsory; solemn octave days keep it in the evening because II Vespers are whole (§ XXII n. 10).
  If items 8 and 10 are corrected: add 06-16, 06-17, 09-11, 09-12, 10-19, 11-13, 12-16; drop 06-14, 06-15.

**4. 30 Dec 2026 (and 30 Dec 2027), Vespers. A, CONFIRMED.** Site: after St Silvester's prayer only the Sunday's Memoria (Erant Joseph). Missing: Memoriae of the Nativity, St Stephen, St John, the Holy Innocents, in that order,
before the Sunday, which is last. Proof: v1 pdf 864-865 pp. 778-779 [img], "Ultimo fiat Memoria de Dominica"; Ordo 1913, 30 Dec: "m. Nat. Steph. Ioan. Innoc. et Dom."

**5. 7 to 13 Jan 2027, octave of the Epiphany. A, CONFIRMED.**
- Preces missing at Prime 7, 8, 9, 12, 13 Jan, and at Compline 7, 8, 12 Jan. § XXI n. 3 "Ad Primam et Completorium dicuntur Preces"; v1 pdf 347 p. 261 [img]; pdf 372 p. 286 [text] "Preces (nisi Dominica fuerit)"; Ordo 7 Jan 1913 "Constit. et Preces in Prima... per tot. oct."
- Pretiosa 7, 8, 9, 12 Jan: site reads the Gospel "In princípio"; should be the Constitutions. v1 pdf 346 p. 260 "Legendum est de Constitutionibus"; p. 26 "non vero infra Octavam Simplicem" [text].

**6. Athanasian Creed. A, CONFIRMED.** Shown on 10 Jan 2027 (Inventio, Totum Duplex on a Sunday) and 16 May 2027 (Pentecost): omit. Not shown on 4 July 2027 and 22 Aug 2027 (days within or on solemn octaves that are not Totum Duplex on a
Sunday; also 8 Nov 2026, past): say it. (22 Aug: if St Joachim is put in, item 8, then it is rightly absent.) Proof: v1 pdf 115 p. 29 [img] "in omnibus Dominicis, nisi festum Totum Duplex evenerit, dicatur Symbolum sancti Athanasii"; § XVI n. 2;
Ordo 12 Oct 1913 (Octava SS. Rosarii, Sunday) "Q."; 12 Jan and 11 May 1913 no "Q.". This settles question Q4 of the audit.

**7. Paschal Compline outside Paschaltide. A, CONFIRMED.** 11 Jan 2027: hymn "Jesu nostra redémptio" and "In manus... Allelúja, allelúja" in Paschal form; should be Te lucis with the Epiphany strophe. 26 May 2027 (after Trinity Sunday, eve of
Corpus Christi): whole Paschal Compline (antiphons "Allelúja", "Jesu nostra redémptio", "Resurréxit Dóminus"); should be Te lucis with the Corpus Christi strophe and "In manus" with double Alleluia, v2 pdf 258 [text]. Ordo 17 May 1913: common Compline from the eve of Trinity.

**7b. 29 Dec 2026 and 2027, title. B, CONFIRMED.** Site "S. Thomæ Ep. et Mart ~ Totum Duplex"; book Simplex: Calendarium [img], v1 pdf 857 p. 771; Ordo 1913 "Simplex".

## 2. The calendar of 2027

**8. Three feasts of the Calendarium are missing. A, CONFIRMED.** Calendarium v2 pdf 30, 31, 33 [img].
- St Joachim, Totum Duplex, Sunday within the octave of the Assumption: **22 Aug 2027** (site: Octava Assumptiónis). § XXIV n. 9, last sentence, treats exactly this meeting; Office at v2 pdf 787 p. 705. Not noted in TODO, NOW or the audit.
- Holy Name of Mary, Totum Duplex, Sunday within the octave of the Nativity of Our Lady: **12 Sept 2027** (site: Dominica XV).
- Patronage of Our Lady, Totum Duplex, second Sunday of November: **14 Nov 2027** (site: B. Joannes Licius) and 8 Nov 2026 (past). v2 pdf 1040; Ordo 9 Nov 1913; Joseph's ruling 13 of 12 Dec says to include it. (These two are in TODO / audit Q7.)

**9. The octave of the Annunciation is dropped after the transfer to 5 Apr 2027. A, CONFIRMED.** 6 to 11 Apr: Memoria of the octave missing daily. **12 Apr: should be Octava Annuntiationis (solemn)**; site: "Dies infra Octavam S. Vincentii" with lessons i-ii empty.
Lessons i-ii are the Homily of the impeded Sunday. § XVIII n. 3, § XXIV n. 10; Ordo 7 Apr 1913 (same transfer).

**10. Transferred feasts stand in the wrong order: 27 days of 2027 have the wrong feast. A, CONFIRMED (rule and Ordo); the table is my own computation (occ.py), so check it when the queue is rebuilt.**
Site: Totum Duplex before Duplex. Rule § XXIV n. 13: "eo ordine, quo venerunt"; precedence only among feasts of equal rite. Ordo 1913 follows the order of arrival (S. Agnes TD of 21 Jan after B. Andreas D of 19 Jan; S. Gabriel TD of 24 Mar on 19 June, after
S. Benedict on 16 June and B. Ambrose on 17 June). Also the Commemoration of the Passion is on 20 Feb, a Simplex octave day, which is not vacant for it (§ XXIV n. 16); it goes to 27 Feb.
Cause: build.py sorts the waiting list by rank first (`pending.sort(key=...RV.get(rank)`).

| day | should be | site has |
|---|---|---|
| 02-20 | Octava S. Catharinæ de Ricciis | Commem. Passionis |
| 02-27 | Commem. Passionis | B. Marcolinus |
| 03-03 | B. Marcolinus | B. Margarita Hung. |
| 03-11 | B. Margarita Hung. | S. Petrus Nolascus |
| 03-13 | S. Petrus Nolascus | S. Gregorius |
| 04-07 | S. Scholastica | S. Gabriel |
| 04-08 | B. Nicolaus Palea | B. Ambrosius |
| 04-16 | B. Alvarus | S. Scholastica |
| 04-19 | B. Aimo | B. Nic. Palea |
| 04-22 | B. Villana | B. Alvarus |
| 06-07 | S. Gregorius Magnus | S. Servatius |
| 06-15 | S. Benedictus | Transl. S. Petri Mart. |
| 06-16 | B. Ambrosius Sansedoni | B. Aimo |
| 06-17 | S. Gabriel | B. Villana |
| 06-21 | S. Franciscus de Paula | S. Benedictus |
| 06-25 | Stigmata S. Cath. Sen. | B. Ambrosius Sansedoni |
| 06-28 | S. Ambrosius | S. Fr. de Paula |
| 07-08 | S. Joannes ante Portam Lat. | Stigmata |
| 07-10 | B. Albertus Bergom. | S. Joannes a. P. L. |
| 07-17 | Conversio S. Augustini | B. Albertus |
| 09-09 | S. Joannes Nepom. | Conversio S. Aug. |
| 09-11 | B. Abellonus | S. Joannes Nepom. |
| 09-13 | S. Petrus Cælestinus | B. Abellonus |
| 10-16 | B. Columba | S. Petrus Cælest. |
| 10-20 | S. Servatius | B. Columba |
| 12-17 | Transl. S. Petri Mart. | S. Norbertus |
| 12-23 | S. Norbertus | B. Joannes Massias |
| (rest) | B. Massias and B. Licius have no free day: they go to a Simplex octave day or Simplex feast, § XXIV n. 17, as in the Ordo 1913 on 8 and 17 Oct | |

Right as they are: 03-15, 03-16, 10-25, 10-27, 11-10, 12-01, 12-09, 12-11, 12-14.
**10b.** The build starts with an empty waiting list 40 days before 1 Nov 2026, so feasts that were still waiting from the summer of 2026 are lost (§ XXIV n. 15). Could change 23 Dec 2026. B, SUSPECTED: needs the 2026 table from Lent on.

**11. 31 Oct 2027 (Sunday). A, CONFIRMED.** Site: Dominica XXII, prayer "Excita, quǽsumus Dómine, tuórum fidélium", lessons Titus / Matt 24. There are 25 Sundays after the octave of Trinity, so the 22nd is the third after the octave of the Epiphany and the last
is always "Excita": v2 pdf 440-441 pp. 358-359 [img]. Prayer (all Hours), lessons iv-ix, Benedictus and Magnificat antiphons are wrong, also in the Sunday's Memoria at Vespers of 30 Oct. (7, 14, 21 Nov are right.)

**12. 19 Oct 2027, S. Petrus de Alcantara. B, CONFIRMED.** Site Duplex; book Simplex: Calendarium [img]; v2 pdf 977 p. 895 [text].

**13. 18 Apr 2027, Patrocinium S. Joseph. A, CONFIRMED.** Site: three nocturns, 9 psalms, 9 lessons, no Alleluias. In Paschaltide: one nocturn, 3 psalms, 3 lessons, Alleluia throughout (§ II; § X n. 2).

**14. Vespers of the wrong Office. A, CONFIRMED.**
- 29 Apr 2027: site II Vespers of St Peter Martyr; should be I Vespers of St Catherine, who otherwise has no Vespers at all (30 Apr has Philip and James). § XXV n. 3, 6; Ordo 29 Apr 1913.
- 14 May 2027: site Vespers of the feria with placeholders and a Memoria of the Cross; should be II Vespers of B. Ægidius with Memoria of the octave of S. Antoninus. Ordo 9 May 1913 "V. praes."
- 30 Jan 2027 (S. Martina, Simplex, Saturday before Sexagesima): site keeps the saint to the end; from the Chapter on it is of Sexagesima with ℟. Benedícens ergo Deus Noe, Martina as Memoria. § XXV n. 15; v1 pdf 426 p. 340 [text].

## 3. Our Lady, Compline, Lent and Holy Week

**15. Compline of Our Lady is missing. A, CONFIRMED.** On her feasts Compline has the antiphon "Virgo María, non est tibi símilis", the strophes "María Mater grátiæ" and "Glória tibi Dómine", and "Corde et ánimo" (or the proper antiphon) at Nunc dimittis. Site: ordinary Compline.
Dates 2027: 02-01, 02-02 (proper antiphons, v1 pdf 962); 02-10, 02-11 (v1 pdf 984); 03-20 Compassio (v1 pdf 749); 04-04..12 Annunciation and octave (v1 pdf 1108, 1124; Ordo 30 Mar 1913); 05-24; 07-01, 07-02 (v2 pdf 648); 07-15, 07-16 (v2 pdf 1115);
**08-14..22** "per totam Octavam, etiam in festis Sanctorum", Nunc dimittis "Sub tuum præsídium" (v2 pdf 771 p. 689 [img]); 09-07, 09-08 (v2 pdf 842); 09-23, 09-24; **10-04..10** "per totam Octavam, etiam in festis Sanctorum" (v2 pdf 909 p. 827 [img]);
11-20, 11-21 (v2 pdf 1074); 12-17, 12-18 (Ecce Virgo concípiet / Ecce ancílla, v1 pdf 821). Those not marked [img]: [text]. Right on: Conception and its octave, Loreto, Puriss. Cordis, 2 and 3 Oct.

**16. The same feasts at Prime to None. A, CONFIRMED.** Last strophes "María Mater / Glória tibi... Qui natus es" and Prime's ℣. "Qui natus es de Vírgine María" (site "Qui sedes ad déxteram Patris") missing on 2027-02-02, 04-05..12, 05-24, 07-02, 07-16, 08-16..21, 09-08, 09-24, 10-04..10, 11-21;
strophes only on 02-11 and 12-18. On 12-18-2027 Prime's ℣. should be "Qui ventúrus es" (18 Dec 2026 has it). Proof: v1 pdf 968 [img], 988, 1108, 1124; v2 pdf 652, 780, 846, 1079 [text]; v2 pdf 909 [img] "dicantur ad Primam, Tertiam, Sextam, Nonam et Completorium quando fit Officium de SS. Rosario, et ad quoscumque
Hymnos ejusdem metri in festis Sanctorum"; Ordo 2 Feb, 14 Aug, 4 Oct 1913.

**17. Lent, Compline. A, CONFIRMED.**
- 20 weekdays, all with a Duplex or Totum Duplex (2027-02-15..19, 02-22..26, 03-01..05, 03-08..12): site "In manus"; should be "In pace": v1 pdf 238 p. 152 [img] "dicatur tantum in Sabbatis et Dominicis diebus, in festis Duplicibus et Totis Duplicibus ad utrumque Completorium, et infra Octavas Solemnes".
- 13 Mar: site "In pace" and "Média vita"; from this Saturday "In manus" and "O Rex glorióse" (pp. 152-153; Ordo 8 Mar 1913).
- 20 Feb: Nunc dimittis antiphon "Salva nos"; should be "Evígila super nos" (p. 152).

**18. Eves of Ascension and Pentecost, Compline. A, CONFIRMED [text].** 5 May: "Allelúja, resurréxit Dóminus"; should be "Allelúia, Ascéndens Christus" (v1 pdf 623). 15 May: same antiphon; should be "Allelúia, Spíritus Paráclitus" (v1 pdf 240 p. 154).

**19. Holy Week. A, CONFIRMED.**
- 22 and 23 Mar, Compline: Preces missing; v1 pdf 507 p. 421 [img] "Hodie et cras... dicantur Preces".
- 24 Mar, Vespers: site has the ferial Preces and the prayer "Præsta, quǽsumus... excéssibus"; book "Non dicantur Preces" and the prayer "Réspice, quǽsumus Dómine, super hanc famíliam tuam". Compline ends with Salve Regína; book "Non dicatur Salve Regína", after the blessing Fidélium, Pater, Credo. v1 pdf 512 p. 426 [img].
- 22, 23, 24 Mar, Pretiosa: Gospel; should be Constitutions (Ordo 17 Mar 1913).

**20. Alleluia after Septuagesima. A, CONFIRMED.** 2 and 11 Feb 2027, Terce, Sext, None: "* Allelúia, allelúia" stands in the responsories. v1 pdf 968 p. 882 [img] "omittatur Allelúia in sequentibus Horarum Responsoriis"; pdf 989 [text]. No other Alleluia between Septuagesima and Holy Saturday.

**21. Paschaltide: antiphons, versicles, responsories without Alleluia. A, CONFIRMED.** 2027-04-04 V, 04-05, 04-06, 04-12, 04-17 V, 04-18, 04-19 V, 04-20, 04-25 (one ℣.), 04-27, 04-28 V, 04-29, 04-30, 05-01, 05-02 V, 05-03, 05-05, 05-07 V, 05-08, 05-09 V, 05-10. § II; v1 pdf 594 p. 508 [text]. Test: t5.py.

## 4. Memoriae

**22. Missing with octaves of Ascension and Trinity and beside them. A, CONFIRMED (Ordo 30 Apr to 21 May 1913; § XXXIII).**
Octave of the Ascension: Lauds and Vespers 7-12 May. Octave of St Pius V: 7-12 May. Octave of S. Antoninus: 11-14 May. St Pius V at Vespers 5 May. Octave day of St Catherine at Vespers 6 May. B. Ægidius at Vespers 13 May.
Trinity octave: Lauds 24, 25, 26 May, Vespers 24, 25 May. Our Lady Help of Christians at Vespers 23 May. St Philip Neri at Vespers 26 May. (Sunday on 9 May: already in TODO.)

**23. Feasts of three lessons that are only commemorated: wrong evening. A, CONFIRMED.** They belong to Vespers of the eve and to Lauds (§ XIII n. 8; Ordo 14-15 June, 15 Apr, 19 Oct 1913). Site: Lauds and the evening of the day itself. So one is missing and one superfluous each time:
15/16 Apr Tiburtius; 14/15 June Vitus; 15/16 June Martialis; 19/20 June Marcus and Marcellianus; 16/17 July Alexius; 19/20 Oct Marcus; 24/25 Oct Crispinus; 9/10 Nov Quatuor Coronati (2027).

**24. St Joseph on 10-11 Feb 2027 (Desponsatio). A, CONFIRMED.** Missing at I Vespers; at Lauds after the feria and with "Euge serve bone". Should be before all others with "Exsúrgens Joseph" (Vespers, v1 pdf 984) and "Ipse Jesus erat incípiens" (Lauds, v1 pdf 988) [text]; Ordo 19-20 Feb 1913. Settles audit Q11.

**25. 1 Feb 2027, Vespers. A, CONFIRMED.** After ℟. Gaude María the Prosa "Invioláta" and Glória Patri are missing (v1 pdf 961 p. 875 [text]).

**26. 18 or 19 Jan 2027. A, CONFIRMED.** Memoria of the second Sunday after the octave of the Epiphany, which has no other place in 2027, is missing at Lauds and Vespers (v1 pdf 375-376 pp. 289-290 [text]; § XXXII n. 1; Ordo 13 Jan 1913).

**27. Said twice. A, CONFIRMED.** 21 Mar Lauds and Vespers: Memoria of Our Lady twice. 23 Mar Lauds: St Dominic twice.

**28. Order. B, CONFIRMED (§ XXXIII; Ordo 1913 "m. Cath. et fer.").** Feria put before a Simplex octave: 2026-11-30..12-02 (past), 2027-02-15..20, 05-03..05, 11-29..12-02. Tomorrow's Simplex not first: 2027-09-26 V, 10-07 V. Tomorrow's S. Birgitta after the solemn octaves: 10-08 V.

**29. § XXXII n. 6 not kept: the day's own Benedictus or Magnificat antiphon comes again in a Memoria. B, CONFIRMED.** Lauds 2027-01-27, 03-01, 04-28, 06-16, 06-28, 07-17, 07-31, 09-16, 10-22, 11-13, 12-02; Vespers 04-27, 06-16, 07-17, 09-15. (Will change with item 10.) Test: rota.py.

**30. Endings (MOD). B, CONFIRMED.** 46 middle prayers on 29 days still have the long ending "Per Dóminum nostrum..." although another prayer follows; e.g. 2027-01-17 V, 04-13 V, 08-16..21 L and V, 10-04 L and V, 10-05 L and V. Full list: `python3 fin.py`.
Also 2027-04-03 V and 05-14 V: a last or only prayer with the short ending.

**31. B/C, CONFIRMED.** St Vincent's / St Andrew's octave (Memoria only) shown at I Vespers of a Totum Duplex 2027-01-24, 12-05 (§ XIX n. 2). I Vespers of solemn octave days have a responsory that § XXI n. 4 leaves out (Ordo "sine R."): 2027-07-05, 08-21, 09-03, 11-07, 12-14.

**32. Memoriae with a placeholder for antiphon or versicle (known gap, for the list):** 2027-01-15 V, 01-26 L V, 01-28 V, 01-29 L, 02-17..19, 04-13 V, 04-15 V, 05-01 V, 05-02 V, 05-04, 05-07 V, 05-09 V, 08-03 V, 08-14 V, 10-01 V, 10-03 L V.

## 5. Matins and the rest

**33. Homily of the Sunday on octave days. A, CONFIRMED (§ XXI n. 9, § XXII n. 7-8; Ordo 7 Apr, 11 Aug, 22 Aug, 11 Oct 1913).** 27 Apr 2027 lessons i-ii (site James 3); 4 Sept 2027 III Nocturn (site Matt 5); 11 Oct 2027 III Nocturn (site Matt 11); 12 Apr (item 9). 11 Aug: lessons empty (known gap).

**34. Pretiosa. A, CONFIRMED.** 28, 29, 31 May, 1, 2, 3 June 2027: site Constitutions; should be the Gospel, "quotidie infra Octavas... Solemnissimas" (v1 pdf 112 p. 26 [text]).

**35. Te Deum / ninth responsory. B, CONFIRMED.** 30 Jan and 3 Feb 2027 (Simplex after Septuagesima): the ninth responsory is not repeated in place of the Te Deum (§ XIV n. 2). On Advent Sundays the repetition is only in a full-rubrics note.

**36. Responsories still with cues ("Ecce vox. ℟. Ubi est Abel."). B, CONFIRMED** against Joseph's ruling of 17 Dec 2026: 2027-01-24, 01-31, 02-07, 02-14, 02-21, 02-28, 03-14, 03-21..27. "Ant. Magíster dicit., pag. 15." is not written out on 14 and 21 Mar, Matins III Nocturn (text at v1 pdf 101).

**37. 19 Dec 2026 (past):** None had ferial Preces on a Saturday (§ XXXIX n. 3). No other case.

**38. C.** Easter week Vespers: "℣. Quia Dóminus regnávit a ligno" should be marked ℟. Accents missing: "benignus" 2026-12-26 V, "Benedictus qui venit" 2026-12-28 L (elsewhere "benígnus", "Benedíctus"). The Memoria of the Nativity has only the heading "Memoria" 25-31 Dec.

**39. First Nocturn: the Common is read where the book wants the Scripture of the day. A, CONFIRMED. 64 days from today (10 past).**
§ X n. 5: the three lessons of the first Nocturn are "ex sacra Scriptura, quæ vel in propriis locis reperiuntur, vel in currenti Feria"; the Common is read only when the feria has a homily (Lent, Ember days). TODO names "de Scriptura currente" as missing texts, but the page shows other lessons without any mark.
- 19 days whose own page says it: 2027-01-14 (page: 1 Cor. "Et ego fratres", site Eccli. 14; v1 pdf 899 [img]; Ordo 14 Jan 1913 "In I. Noct. Lect. de Epistol. I. B. Pauli ap. ad Cor."), 01-27 (v1 pdf 948 [img] gives the Common only "Post Cineres"), 01-29, 01-30, 02-01, 02-03, 02-06, 02-08,
  06-26 (v2 pdf 626 [img]), 07-01, 08-03, 08-20 (v2 pdf 794 [img]), 08-31, 09-04, 09-19 (Sunday), 09-22, 10-11, 10-21, 11-23.
- 45 days whose page names no lessons for the first Nocturn, so § X n. 5 decides: 2027-01-20, 05-26, 06-05, 06-08, 06-13 (Sunday: St Paul, § X n. 6), 06-19, 06-23, 07-05, 07-15, 07-19, 07-20, 07-21, 07-24, 07-29, 07-31, 08-07, 08-12, 08-13, 08-14, 08-18, 08-21, 08-26, 08-27, 09-01, 09-02, 09-07, 09-10, 09-11,
  09-25, 09-27, 10-01, 10-06, 10-08, 10-13, 10-16, 10-19, 11-04, 11-13, 11-17, 11-19, 11-20, 11-24, 11-26, 12-03, 12-04. (Pages seen: v1 pdf 919, v2 pdf 580, 806, 964.)
- Right: the feasts whose page prints "Lectiones Beátus vir. de Communi" and the like (most Blessed of the Order). Doubtful (§ X n. 6), Sundays whose page names the Common: 07-11, 08-08, 09-05, 09-26, 11-07, 11-14. Tests: noct1.py, noct1b.py.

**40. Benedicámus Dómino without its Alleluia. A, CONFIRMED.** v1 pdf 569 p. 483 [img]: in Paschaltide "cum duplici Allelúia dicatur Benedicámus in Laudibus et in Vesperis tam in Dominicis quam in festis Simplicibus et supra"; § XIV n. 3. Site has it only in the great weeks. Missing at Lauds 2027-04-04..05-05, 05-07..15 (41 days);
Vespers 04-04..05-04, 05-07..12, 05-14 (38 days); and Vespers of 23 Jan, the Saturday before Septuagesima (v1 pdf 417 p. 331 [img]; Ordo 18 Jan 1913). Test: bened.py.

**41. Hymns with words of another edition: see "Mixed sources", 1. A, CONFIRMED.**

**42. Strophes missing in hymns. A, CONFIRMED.**
- 4 Apr 2027 Matins, "Auróra lucis rútilat": the strophe "Tristes erant Apóstoli / De nece sui Dómini, / Quem pœna mortis crudéli / Servi damnárant ímpii" is missing (v1 pdf 89 p. 3 [img]).
- Octave of the Rosary: "María Mater grátiæ" (and "Glória tibi Dómine" where the hymn has no doxology of its own) missing at Matins, Lauds, Vespers of 4 Oct (v2 pdf 937, 938, 943 [text]), Lauds 5 to 9 Oct (v2 pdf 909 [img]), Vespers 9 Oct (v2 pdf 956 [img]), Matins and Lauds 10 Oct (v2 pdf 957, 961 [text]).
- The same two strophes at Lauds of 17 to 21 Aug (v2 pdf 779 [text] "in fine omnium Hymnorum ejusdem metri per totam Octavam, etiam in festis Sanctorum") and in the Annunciation octave, 8 to 12 Apr, Matins, Lauds, Vespers (v1 pdf 1123 [text]). Items 15 and 16 give the Little Hours and Compline.

**43. More at Compline. A, CONFIRMED.**
- 23 Jan 2027: "Allelúia" after Deus in adjutórium; from this Compline on "Laus tibi Dómine, Rex ætérnæ glóriæ" (v1 p. 331 [img] "Nec deinceps dicatur Allelúia").
- 14 Jan 2027 (I Compline of the Holy Name): last strophe "Præsta Pater"; should be "Glória tibi Dómine, Qui natus es" "in utroque Completorio" (v1 pdf 901 [text]).
- 15 May 2027 (vigil of Pentecost): four psalms; Ps 90 is left out, "In Vigilia, in Die et per Hebdomadam Pentecostes... tres tantum dicantur Psalmi" (Completorium 1911 p. 83 [text]).
- Weekdays of Paschaltide (28 evenings, 5 Apr to 14 May) and 11 Jan: the responsory is cut wrongly: site "In manus tuas, Dómine, * Comméndo spíritum meum. Allelúja, allelúja"; book "In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia... ℣. Redemísti me Dómine, Deus veritátis. Allelúia, allelúia" (v1 pdf 239 p. 153 [text]).

**44. Choir notes. B, CONFIRMED.** 24 Dec 2026 and 2027, Matins: "Prosternunt se super formas"; book "Non fiant prostrationes" (v1 pdf 281 [text]). 24 Mar 2027, Vespers and Compline: the same; book "nec fiant Prostrationes", "absque Prostrationibus" (v1 pdf 512 [img]).
The Litany of the Saints and Miserere after Compline on the eve of a feria have no note at all: 2027-02-09, 03-21, 03-22, 03-23, and the Psalm "Deus in adjutórium" on 05-14 (§ XXXVIII n. 1, 4; Completorium 1911 pp. 50, 80).

**45. 27 Mar 2027 (Holy Saturday), Vespers. A, CONFIRMED [text].** Said alone, the page ends with Fidélium, Pater noster and Salve Regína; book "Non subjungatur Fidélium, neque Pater noster, neque Salve Regína" (v1 pdf 565 p. 479); § XXXIX n. 5.

**The 8 "Jube domne" of qc_office.py are not errors of their own:** they are lessons i-ii marked "in præparatione" on 2026-11-28, 12-11, 12-12 and 2027-04-12. Blessings and "Tu autem" are right everywhere else (none in the Triduum or the Office of the Dead, rightly).

## 6. Mixed sources

What in the 1909 Office rests on another edition (Joseph, 21 Dec: 1909 only). None of my findings rests on 1924, 1933 or 1944. Every line of the 1909 data was looked up in the two machine readings of the 1909 volumes and in the 1924 data (mixed.py), and all 227 hymns were set beside the 1909 pages word by word (hyfull.py).

**1. Hymns taken from the library of the 1954 Office. A, CONFIRMED.** Code: tools/b09/build.py lines 214-252 (`lib`, `HYMN`, `hymn()`), 805 (Compline), 1115 on (`HYALL`). The words below are neither 1909 nor today's 1924 text, so they come from the older 1954 library (Divinum Officium spelling).

| hymn, Hour, dates | site | 1909 | page |
|---|---|---|---|
| Jam Christe sol, Lauds 2027-02-14, 21, 28 | Mentis **diéscant** ténebræ; **Dans** tempus acceptábile; pænitens, pæniténtiæ | Mentis **dehíscant** ténebræ; **Da** tempus acceptábile; pœnitens, pœniténtiæ | v1 pdf 107 [img] |
| Pange lingua (Passiontide), Matins 03-14, 03-21..24 | **Atque** ventre virgináli / **Carne amíctus** pródiit; super Crucis **trophæo**; Usqueqáque | **Ac de** ventre virgináli / **Caro factus** pródiit; super crucis **trophæum**; Usquequáque | v1 pdf 89 [img] |
| Lustris sex, Lauds 03-14, 03-21..24 | **Sputa**, clavi, láncea | **Spina**, clavi, láncea | v1 pdf 108 [img] |
| Vexílla Regis, Vespers 03-21..24 | **In hac triúmphi glória**; a line "Sequens stropha dicitur flexis genibus." | **Hoc Passiónis témpore**; "Hic genuflectitur usque ad Te summa." | v1 pdf 214 [img] |
| Ecce jam noctis, Lauds 01-24, 01-31, 02-07, 02-10, 06-20, 06-27, 09-12, 10-17, 10-31 | Ut Deus **nostri** miserátus, omnem | Ut Deus **noster** miserátus omnem | v1 pdf 107 [img] |
| Nocte surgéntes, Matins 02-10 | cujus réboat **per omnem** / Glória **mundum** | cujus réboat **in omni** / Glória **mundo** | v1 pdf 88 [img] |
| Vox clara, Lauds 2026-11-29 to 12-20 (past), 2027-11-28, 12-05, 12-12, 12-19 | Sed **nos pius** tunc prótegat; Ab **æthre**; In **sæculórum** sæcula | Sed **pius nos** tunc prótegat; ab **æthere**; In **sempitérna** sæcula | v1 pdf 107 [img], 106 [text] |
| Cónditor alme, Vespers 2026-12-23, 2027-12-23 and Saturdays of Advent | **hágie**; In **sæculórum** sæcula | **ágie**; In **sempitérna** sæcula | v1 pdf 213 [img] |
| Sermóne blando, Lauds 04-04; Tu Christe nostrum, Lauds 05-06, 05-13, 05-15 | dum pergunt **cóncite**, Predíxit; **Claráre** nube | **cóncitæ**; Prædíxit; **Clarére** nube | v1 pdf 108 [img], 627 [text] |
| Summi largítor, Matins 02-14, 21, 28 | offendísse **monstra**: | offendísse **monstrat** : | v1 pdf 88 [img] |
| Vírginis proles, virgins' feasts (Matins 13, Vespers 16) | tropæum | trophæum | v1 pdf 810 [text] |
| Jesu nostra redémptio, Compline 04-03 to 05-21 (46 evenings) | Iesu; Allelúja | Jesu; Allelúia | v1 pdf 239 [text] |

**2. The short responsory of Paschal Compline**, build.py 799-803 and `TP_LA` 1121 on: typed form, not the book's (item 43).
**3. The psalter**, tools/b09/psalter09.py lines 3-4, 66, 80, 103-104, 130: accents, and a verse where the two 1909 readings disagree, are settled by the psalter of 1924. The letters are 1909. Each verse marked "as in 1924" by that script should be looked at on the page. Not counted by me.
**4. finish09.py line 80:** the short responsory is begun again "as the book of 1924 prints it". The text is right: 1909 prints the same "In manus." (v1 p. 150; Completorium 1911 p. 8). Only the reason needs changing.
**5. fix/tempora_nat3.json (Christmas week):** accents "set beside" the 1924 Breviary; no line differs from 1909 in my test.
**6. The Circumcision's three lessons from 1924:** known.
**7. English:** taken from the 1954 Office where the Latin is the same (finish09.py 153, pasch09.py 16). Translation only.
**8. Choir notes with a number ⟨642⟩ etc.:** the Cæremoniale of 1869, not 1924. Rightly used for both.
No rule of build.py cites the 1933 Antiphonary or the Ordo of 1944. Rules drawn from no 1909 source, wrong by the 1909 books: `inpace` (item 2), `pending.sort` (item 10).

## 7. Section -> tested / how / result (one line per paragraph with dates: ledger.tsv)

| § | paragraphs | followed | broken | not applicable | other | how |
|---|---|---|---|---|---|---|
| I | 3 | 3 | 0 | 0 | 0 | see ledger |
| II | 1 | 0 | 1 | 0 | 0 | t1, t4, t5, bened |
| III | 7 | 3 | 2 | 1 | 1 | see ledger |
| IV | 1 | 1 | 0 | 0 | 0 | see ledger |
| V | 3 | 2 | 1 | 0 | 0 | see ledger |
| VI | 8 | 2 | 3 | 3 | 0 | see ledger |
| VII | 4 | 2 | 0 | 2 | 0 | see ledger |
| VIII | 1 | 1 | 0 | 0 | 0 | see ledger |
| IX | 2 | 0 | 1 | 1 | 0 | calcmp against the Calendarium image |
| X | 8 | 4 | 4 | 0 | 0 | t1, noct1 |
| XI | 3 | 1 | 0 | 2 | 0 | see ledger |
| XII | 3 | 2 | 0 | 0 | 1 | see ledger |
| XIII | 10 | 3 | 2 | 5 | 0 | see ledger |
| XIV | 6 | 2 | 2 | 2 | 0 | see ledger |
| XV | 2 | 1 | 1 | 0 | 0 | see ledger |
| XVI | 2 | 1 | 1 | 0 | 0 | t1, t3d, compl |
| XVII | 8 | 3 | 0 | 5 | 0 | see ledger |
| XVIII | 7 | 6 | 1 | 0 | 0 | see ledger |
| XIX | 2 | 1 | 1 | 0 | 0 | see ledger |
| XX | 1 | 0 | 1 | 0 | 0 | see ledger |
| XXI | 10 | 6 | 3 | 0 | 1 | t1, t2, pretiosa |
| XXII | 10 | 5 | 4 | 0 | 1 | t2, t3d |
| XXIII | 2 | 0 | 1 | 0 | 1 | see ledger |
| XXIV | 19 | 5 | 6 | 6 | 2 | own engine occ.py, Ordo 1913 |
| XXV | 15 | 10 | 5 | 0 | 0 | conc.py, all 426 evenings |
| XXVI | 1 | 0 | 0 | 1 | 0 | see ledger |
| XXVII | 6 | 0 | 0 | 6 | 0 | see ledger |
| XXVIII | 4 | 0 | 0 | 4 | 0 | see ledger |
| XXIX | 4 | 0 | 0 | 4 | 0 | see ledger |
| XXX | 6 | 0 | 0 | 6 | 0 | see ledger |
| XXXI | 5 | 1 | 0 | 4 | 0 | see ledger |
| XXXII | 11 | 1 | 7 | 1 | 2 | mem, memv, rota |
| XXXIII | 3 | 1 | 2 | 0 | 0 | ord |
| XXXIV | 1 | 1 | 0 | 0 | 0 | see ledger |
| XXXV | 2 | 1 | 0 | 1 | 0 | see ledger |
| XXXVI | 1 | 0 | 0 | 1 | 0 | see ledger |
| XXXVII | 3 | 0 | 0 | 0 | 3 | see ledger |
| XXXVIII | 7 | 0 | 3 | 1 | 3 | see ledger |
| XXXIX | 6 | 1 | 2 | 1 | 2 | t2 |
| MOD | 10 | 4 | 4 | 0 | 2 | fin |

## 8. tools/check/office_rubric_audit_1909.md: still true?

**The 3 open rules.** § XIV n. 3 and § XXI n. 5 (Paschal form): built; still wrong only on 18 Apr 2027 (item 13), and the Benedicamus (item 40). § XXXIX x6-x16 (endings): built; 46 prayers left (item 30).
Its two half-open rows: § II, X n. 2 as above; § XXXII n. 9, the Cross: right on 17 Apr and 8 May, wrong on 14 May.

**The 24 not implemented**
| rule | still true | what it costs the person praying |
|---|---|---|
| III 2 | yes | no Creed on 4 July, 22 Aug 2027 (settled by v1 p. 29; Q4) |
| III 6-7 | nearly built | 31 Oct 2027, the whole Sunday; 18-19 Jan Memoria |
| VI 1-4, VI 5-8 | yes | no free feria in 2027; homilies on octave days, below |
| VII 2-4 | yes | nothing in 2027 |
| X 5, 8 | yes | 64 days (item 39) |
| X 6 | yes | 13 June, 19 Sept (item 39); 7 Mar: St Thomas prints his own lessons (v1 pdf 1039), so Q6 is settled |
| XIII 6 | yes | 10 Nov 2026 only |
| XIII 8, 10 | half | no transfer possible in 2027; the Memoria falls on the wrong evening (item 23) |
| XIV 5-6, XXIV 3, XXIV 11-15 | yes | nothing in 2027: no free feria within fifteen days |
| XVII 4-5, 7 | yes | nothing in range |
| XXI 9, XXII 7-8 | yes | 12, 27 Apr, 11 Aug, 4 Sept, 11 Oct 2027 (item 33) |
| XXI 10, XXXII 10, XXXVII | yes | the Little Office is not on the site |
| XXII 9 | yes | nothing in 2027 |
| XXIV 17 | yes | nothing now; two feasts if items 8 and 10 are corrected |
| XXXII 6 | yes | 15 places (item 29) |
| XXXV | yes | nothing in 2027 |
| XXXVIII 1-7 | yes | choir only, five evenings (item 44) |
| XXXIX 3 | yes | 19 Dec 2026 only |

## 9. Checked and right
Ranks and dates of the Calendarium apart from items 7b, 8, 12; nocturns, psalms and lessons by rank on 425 of 426 days; Te Deum by rank; psalms of Lauds; antiphons of the Little Hours; one prayer at all Hours; psalms of both Vespers; whose Vespers it is, on all but five evenings (23 Dec twice, 30 Jan, 29 Apr, 14 May);
26 Memoriae at their Hours; Our Lady's Memoria last; the Cross except 14 May; blessings and Tu autem; Compline of the Conception octave; Christmas week, day by day against both Ordos, except the items above.

## 10. Not checked, or open
- SUSPECTED: Preces at Compline after a Simplex on Saturday (19, 26 June 2027, § XIV n. 4); Compline of 11 Dec 2027, common on the site though Vespers are whole of a Duplex in the Conception octave (§ XXII n. 5); a feast waiting since summer for 23 Dec 2026 (§ XXIV n. 15).
- The words of lessons, responsories and antiphons beyond the test in "Mixed sources"; invitatories; the particular rubrics (checked separately); Holy Week word for word; the English; the Little Office and the Office of the Dead.
- Pages marked [text] were read by machine only.
