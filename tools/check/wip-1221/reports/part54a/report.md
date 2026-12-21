# 1954 Office: the rubrics on the days' own pages, Psalter to the Ascension (Breviary of 1924)

Lists 54a (209) and 54b (225). All dates from 1 Nov 2026 to 31 Dec 2027, less six past days that still carry old text (8, 10, 22, 27, 28 Nov and 16 Dec 2026): 420 days.
Only the Breviary of 1924, its general rubrics and the Ordo of 1944 were used. Verdict on every rubric: ledger.tsv.
CONFIRMED = seen on the page image and in the data. SUSPECTED = the sources disagree. The site was read as data, not in a browser.

**21 Dec 2026 to 13 Jan 2027: two errors from my lists that are not in xmas54.** No. 1 on 3 January (Lauds); no. 2 on 4, 7, 8, 9, 11 and 12 January (Pretiosa).

## A: someone praying would say the wrong thing

**1 (P9). Lauds, Canticle Benedicite: Glória Patri and Amen are printed where the book forbids them. CONFIRMED.**
- Dates: 151 Lauds, 139 of them from 21 December 2026 on; the first is 2027-01-03, then 01-17. It is right on 34 Lauds (Advent Sundays, 21 Dec to 1 Jan, 5 to 13 Jan).
- Site: "Hic non dicitur Glória Patri, neque Amen." and directly below it "Glória Patri, et Fílio, * et Spirítui Sancto. Sicut erat ... Amen."
- Should be: nothing after the last verse of the canticle; then the antiphon.
- Rubric, p. 12 (pdf 88, image; pdf 90 is the same page scanned again): "¶ Hic non dicitur Glória Patri, neque Amen."
- Cause: tools/office/b24/finish24.py, line 783, adds the rubric and leaves the Glória.
- Do not touch the canticle Dan. 3, 52-57 (nine Sundays from Septuagesima to Palm Sunday): there the Glória is right (p. 16-17, pdf 94-95).
- All dates: 2026-11: 01, 09, 11, 12, 13, 15, 18, 21, 23, 25, 30; 2026-12: 08; 2027-01: 03, 17, 18, 19, 21, 22, 23, 25; 2027-02: 02, 04, 05, 11, 13, 22, 24; 2027-03: 08, 19, 28, 29, 30, 31; 2027-04: 01, 02, 03, 04, 05, 06, 11, 14, 18, 20, 24, 25, 29, 30; 2027-05: 01, 02, 03, 05, 06, 08, 09, 10, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28, 29, 30, 31; 2027-06: 01, 02, 03, 04, 05, 06, 07, 08, 11, 13, 20, 24, 26, 27, 29, 30; 2027-07: 01, 02, 04, 09, 11, 16, 18, 22, 25, 26; 2027-08: 01, 04, 05, 06, 08, 10, 15, 16, 17, 22, 24, 28, 29, 30; 2027-09: 03, 05, 08, 12, 14, 15, 19, 21, 24, 25, 26, 29; 2027-10: 02, 03, 04, 10, 15, 17, 18, 22, 24, 28, 31; 2027-11: 01, 07, 09, 11, 12, 13, 14, 15, 18, 21, 22, 23, 25, 30; 2027-12: 06, 08, 13.

**2 (P5). Pretiosa, on the days when the Rule is read: "Jube domne benedícere" is missing, and mostly the blessing too. CONFIRMED.**
- Dates: 58 days, 54 from 21 December 2026 on: 2026-12: 05, 17, 18, 19; 2027-01: 04, 07, 08, 09, 11, 12, 26; 2027-02: 03, 06, 18, 20, 26, 27; 2027-03: 03, 05, 11, 13, 15, 16, 22, 23, 24; 2027-04: 07, 08, 12; 2027-06: 15, 16, 17, 19, 21, 23, 25; 2027-07: 08, 21; 2027-08: 13, 14, 26; 2027-09: 01, 07, 09, 11, 13, 22; 2027-10: 01, 12, 16, 20, 25, 27; 2027-11: 10, 27, 29; 2027-12: 17, 18.
- Site: no "Jube domne benedícere" on any of the 58. The blessing stands as text only on 2027-01-04, 01-07, 01-08, 01-09, 01-11, 01-12. On the other 52 it is only quoted inside a rubric that is shown with full rubrics, so with basic rubrics it cannot be seen.
- Should be: "Jube domne benedícere. Benedictio. Reguláribus disciplínis ínstruat nos Magíster cæléstis. ℟. Amen." before "Séquitur in Régula".
- Rubric, p. 21 (pdf 99, image): "Postea dicto Jube Domne benedícere, si de Evangelio ... ¶ Si vero de Regula seu de Constitutionibus, detur Benedictio: Reguláribus disciplínis ínstruat nos Magíster cæléstis. R. Amen."

**3 (P4). Saturday, I Vespers of Sunday: a Memoria of our Lady that the book does not have. CONFIRMED.**
- Dates: 2027-02-20, 02-27, 03-06, 03-13, 06-19, 06-26, 09-04, 09-25, 10-16, 11-27, 12-04, 12-18 (12).
- Site: "Memoria de S. Maria", antiphon "Regáli ex progénie", with versicle and prayer. Should be: nothing of it; the Memoria belongs to Sunday Lauds and II Vespers.
- Rubric, p. 398 (pdf 476, image): "¶ In omnibus Dominicis per totum annum, quando de Dominica agitur, fiat Memoria de B. Maria V. in ij Vesperis ut in Psalterio pag. 45 notatum est". The pages of the Sundays name it only at Lauds and II Vespers.
- Witness, Ordo 1944: on no Saturday. The clearest is 19 February (B. Alvarus, Semiduplex): "VF. Dom. (cum R.) seq., m. praec." and no more, while Sunday 20 February has "m. B. V."; the same on 26 February, 2 September and 16 December.

**4 (P3). Sunday, II Vespers: the Memoria of our Lady is kept beside the Memoria of a Duplex or Totum Duplex. CONFIRMED.**
- Dates: 2027-01-24 (Conversion of S. Paul), 02-14 (B. Jordan), 02-21 (Chair of S. Peter), 06-27 (S. Irenaeus), 12-05 (S. Nicholas), 12-19 (S. Dominic of Silos).
- Should be: without the Memoria of our Lady. When only a Semiduplex or less is named, it stays, and the site has that right.
- Rubric, p. 45 (pdf 123, image): "fit Memoria de beata Maria in Vesperis, exceptis Dominicis infra Octavas Solemnes et B. Mariæ V., et exceptis Dominicis, in quibus fiat Memoria Totius Duplicis vel Duplicis"; p. 398 (pdf 476, image) says the same.
- Witness, Ordo 1944: 25 June, "m. seq. et S. Joan. Bapt. ttm", though Lauds of that day has our Lady; the same on 16 and 30 January and 26 March.

**5 (P1). Preces on Ash Wednesday and on Monday, Tuesday and Wednesday of Holy Week. SUSPECTED: the book disagrees with itself. The owner must decide.** Also rub54 no. 30.
- Hours without the Preces: 2027-02-10 Lauds, Prime, Terce, Sext, None; 03-22 and 03-23 Lauds, Terce, Sext, None, Vespers; 03-24 Lauds, Prime, Terce, Sext, None (20 Hours). The choir is told to stand and bow there, not to prostrate; only None of Ash Wednesday tells it to prostrate, so that Hour contradicts itself.
- For the Preces: p. 457-458 (pdf 535-536, images) print them at Lauds and the Hours, and "¶ Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria, non omittantur Preces (sc. Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster.) ad Nonam, etiam in Sabbato et in Vigilia festi novem Lectionum"; p. 531-535 (pdf 609-613) print them in Holy Week. Ordo 1944: 23 February, 3 and 4 April "Preces et Prostr. ad omnes Horas", 5 April "usque ad Nonam incl.", with a Duplex commemorated (S. Peter Damian, S. Isidore).
- Against them: general rubric XLII.5, "omnes Preces cessant in Feriis, in quibus fieri debet Memoria Totius Duplicis communis vel Duplicis", and after a Semiduplex or less only at Prime and Compline. The site follows this to the letter.
- The brief puts the day's own page first, and the Ordo agrees with the page: so I would show the Preces.

**6. 2027-01-20, the 2nd Sunday after the octave of the Epiphany is lost.** Also rub54 no. 7. CONFIRMED.
- Its prayer "Omnípotens sempitérne Deus, infirmitátem nostram", homily and antiphons appear on no day of 2027. Three Sundays are free in the autumn (31 Oct, 7 and 14 Nov) and the site fills them rightly with the 3rd, 4th and 5th; the 2nd has no place.
- Rubric, p. 384 (pdf 462, image): "tunc aliqua die hebdomadæ ante Septuagesimam, quæ ... vacat, dicantur Oratio, Homilia et Antiphonæ ad Benedictus et Magnificat Dominicæ, quæ resumi non potest, vel saltem fiat Memoria ejusdem Dominicæ, de qua lecta est Homilia".

### Seen on the way, outside my lists (sanctoral)

**7 (P14). 2027-02-01, I Vespers of the Purification: the Prosa "Invioláta" is missing. CONFIRMED.**
- Site: R. Gaude María, verse, Glória Patri, then at once the hymn Ave maris stella. The Prosa stands on no day of the 420.
- Rubric, p. 1064 (pdf 1140, image): "Omissa resumptione, statim dicatur ab utroque choro alternatim Prosa sequens: Invioláta, intácta et casta es María ... O benígna, quæ sola invioláta permansísti."

**8 (P15). Vespers, the responsory has no verse, no Glória Patri and no repetition. CONFIRMED.** A script over all responsories of Matins and Vespers finds only these three.
- 2027-02-03, "Vitam Catharínæ": add "℣. Curávit ægrótos, vitam mórtuis restítuit, et id genus multa fecit. Quæ vivens. Glória. Quæ vivens." (p. 1193-1194, pdf 1271, image; pdf 1272, machine text). The site has it right on 2027-04-29 and at Matins of 02-04.
- 2027-06-23, "Inter natos mulíerum": add "℣. Fuit homo missus a Deo, cui nomen erat Joánnes. Qui viam. Glória. Qui viam." (p. 1348, pdf 1424, image).
- 2027-08-16, "Invénit Hyacínthus": add "℣. Gestans in mánibus státuam Vírginis, undas sub pédibus firmávit flúminis. Et ipse. Glória. Et ipse." (p. 1520, pdf 1596, image). If rub54 no. 6 is accepted, these Vespers become those of S. Joachim.

## B: wrong but minor

**9 (P7). Compline in Passiontide: R. "In manus tuas" is not said again at the end. CONFIRMED.**
- Dates: 2027-03-13, 14, 15, 20, 21, 22, 23, 24. The site stops at "Comméndo spíritum meum."
- Rubric, p. 53 (pdf 131, image): "Et omisso Glória Patri., reincipitur R. In manus. (In Festis tamen Sanctorum dicitur R. In manus cum Glória Patri)". The feasts (03-16 to 03-19) are right.

**10 (P13). 2027-03-13, Vespers: R. "Multiplicáti sunt" is not repeated. CONFIRMED.**
- Rubric, p. 510 (pdf 588, image): "Non dicatur Glória Patri, sed repetatur R. Multiplicáti sunt, usque ad V. Nequándo, exclusive." The site stops after "Exsúrge Dómine". Vespers of 03-20 is right.

**11 (P6). Matins, 2027-03-14 and 03-21: the Invitatory stands once at the end instead of twice. CONFIRMED.**
- Rubric, p. 511 and 524 (pdf 589 and 602, images): "prætermisso Glória Patri, bis ex integro repetatur Invitatorium". The ferias (03-15, 16, 22, 23, 24) are right.

**12 (P10). Compline, 2027-03-28 to 04-02: "Dóminus vobíscum ... Benedicámus Dómino. Deo grátias." stands twice. CONFIRMED.**
- The book has it once, then the blessing (p. 598-599, pdf 676-677, images). The data has two rows "Conclusio", with the rubric "Data Benedictione" between them.

**13 (P11). Pretiosa on the Anniversaries of the dead: nothing is said. CONFIRMED.**
- Dates: 2027-02-04, 07-12, 09-05, 11-10 (calendar and Ordo 1944).
- Rubric, p. 22 (pdf 100, image): "¶ Si recitatum fuerit Anniversarium, dicto Ps. De profúndis, V. A porta inferi, Dominus vobiscum, Oremus, ut supra, sequitur Oratio: Deus indulgentiárum Dómine ... Requiéscant in pace. R. Amen." The like rubric for the obit of a Master General (p. 21, pdf 99) appears nowhere either; the dates of the obits are not in the Breviary.

**14 (P12). Rogation days, 2027-05-03, 04, 05: no word of the Litany. CONFIRMED.** Also rub54 no. 16.
- Rubric, p. 651 (pdf 729, image): "¶ Triduo sequenti qui non intersunt Choro, privatim dicant Litanias cum Ps. VV. et Orationibus pag. 169*, quæ anticipari nequeunt de sero."

**15 (S1). 2027-06-07, Compline in the octave of the Sacred Heart. SUSPECTED.**
- Site: Psalms 6, 7, 7 of Monday, though Vespers before it is wholly of the octave. Expected: 4, 90, 133.
- Rubric, p. 50 (pdf 128, image): the Sunday psalms "dicuntur ... per Octavas privilegiatas; si præcedentes I Vesperæ de eis integræ vel saltem a Capitulo sint recitatæ, ac II Vesperæ de ipsis integræ fuerint persolutæ". The Ordo of 1944 counts the octave as privileged; its "Compl. fer." of 19 and 21 June follows Vespers "a cap. seq.", which is another case. The site calls the octave "solemnis".

Rubrics of my lists that are broken by errors already in rub54/report.md: no. 1 (Hours), 2 (Compline), 21 (ninth and third responsory), 22 (R. In próximo est), 23 (title of the Gospel), 26 (Gospel at Pretiosa), 27 (long ending). See the ledger.

## C: cosmetic or doubtful

**16 (P2). 2027-04-03 Vespers and 04-04 Lauds: the Memoria of the Cross stands beside that of S. Isidore, a Duplex. SUSPECTED.** P. 622 (pdf 700, image): "et nisi in Dominica facta fuerit Memoria Totius Duplicis, Duplicis vel diei Octavæ solemnis". But general rubric XXXII.10 makes this exception only for the "Dominicis post Octavam Paschæ" and so supports the site.

**17 (C1). 2027-02-11 to 03-27, weekdays.** P. 459 (pdf 537, image): "Hac die et deinceps usque ad Sabbatum sanctum inclusive dicantur Vesperæ ante prandium, exceptis Dominicis diebus." The site does not show it. The text of the Office is not touched. CONFIRMED.

## Mixed books

None found on the rubrics of my two lists.

## Not checked

- The page in a browser, the English, the chant, and the texts letter by letter.
- The psalms of I and II Vespers of the greater feasts: samples only (rub54 no. 3 to 5 has the errors).
- The six past days with old text.
- The rubrics of the sanctoral, except where I met them (no. 7 and 8).
- "ok" with "viewer" in the ledger means: read once on the days named, not tested by a script.
