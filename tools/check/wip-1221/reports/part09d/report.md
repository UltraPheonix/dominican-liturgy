# part09d: particular rubrics of the Breviary of 1909, vol. 2, against the 1909 Office
Books used: Breviary of 1909 vols. 1-2 and its general rubrics; Ordo 1913 and Ordos 1884, 1890 as second witness. Nothing of 1924, 1933 or 1944.
"v1" = vol. 1, "v2" = vol. 2, page numbers are pdf pages unless "p." stands before them. "[img]" = seen on the page image, "[text]" = machine text only.
Rows: ledger.tsv (575 rubrics of the list + 32 rows for rubrics the list lacks). Scripts: this folder. Day dumps: d/.
Not repeated here: what rub09, xmas09, xmas54 and LEDGER.md already have (verdict "known").

For the feasts of 20 April to 22 May the pages of vol. 1 govern in Paschaltide (v1 1180-1234); those of vol. 2 (v2 480-567) are for years when the feast falls after Trinity.

## A. Wrong words prayed

**A1. 24 May 2027 Vespers, 25 May Lauds: two Memoriae too many.** CONFIRMED.
Site: Memoriae of S. Mary Magdalene de Pazzis and S. Urban. Should be: none. v2 254, p. 172 [img]: "Per Octavam Trinitatis omittitur Memoria de festo trium Lectionum et de festo habente solam Memoriam." Ordo 1884 (9 June) and 1890 (1 June): "nil de SS. ...".

**A2. 20 June and 17 October 2027, Matins, ninth responsory.** CONFIRMED.
Site: "Honor, virtus". Should be, on the first Sunday on which the Historia is really read: 20 June "Factum est, dum tólleret Dóminus Elíam" (v2 293-294, pp. 211-212 [img]); 17 Oct "Ornavérunt fáciem templi" (v2 370, p. 288 [img]). "In sequentibus omnibus aliis Dominicis ... postquam Historia dominicalis fuerit semel lecta, loco ix. Responsorii ..." only then Honor, virtus. Cause: hist9() in build.py takes "first" by the number of the Sunday, not by the first one read.

**A3. 6, 13, 20 November 2027, Vespers, Memoria of the Sunday (past: 7, 14, 21 Nov 2026).** CONFIRMED.
Site: Muro tuo / Qui cælórum cóntines / Sustinúimus. Should be: Qui cælórum / Sustinúimus / Aspice Dómine quia facta est. November has four Sundays; the headings are "Dominica III. vel II. Novembris", "Dominica IV. vel III.", "Dominica V. vel IV." (v2 397, 401, 405 [img]). The Ordo 1913 has just this for 8, 15, 22 November.

**A4. Octave days taken from the Common instead of the feast.** CONFIRMED.
- 1 July 2027 (S. John the Baptist): invitatory, hymn, nine antiphons, versicles, lessons vii-ix, Lauds, Hours, Benedictus are of one Martyr. "Invitatorium et Hymnus ut in Festo"; "omnia etiam ut in Festo"; "Ad Laudes et Horas. Omnia ut in Festo, pag. 541." v2 645, 647 [img].
- 3 Sept Vespers and 4 Sept (S. Augustine): hymns, Lauds, Hours. "ut in j. Vesperis Festi, pag. 728"; v2 832, 836 [img].
- 10 Oct Vespers (Memoria) and 11 Oct (S. Francis): invitatory, hymn, antiphons, responsories i-iii and vii-ix, chapters, short responsories. v2 945, 948 [img].
- 7 May (S. Catherine of Siena), pages of vol. 1: Matins invitatory "Agnum sponsum Vírginum" and hymn "Vírginis Proles"; should be "Christum Regem regum súpplices adorémus" and "Láudibus Virgo nimis efferénda". Lauds and Hours: antiphons "Hæc est Virgo sápiens"; should be "Omnipoténti Virgo Catharína" and the rest of the feast. The prayer is "in præparatione"; it is the feast's. "Invitatorium et Hymnus ut in Festo, pag. 1119" (v1 1228 [img]); "Ad Laudes, Horas et ij. Vesperas. Omnia ut in Festo, servato modo Octavæ diei Solemnis" (v1 1230 [img]).
- 27 April (S. Agnes): responsories Audívi vocem / Veni elécta / Regnum mundi of the Common; should be the feast's (Agnes devóta / Dum preces fundit / Vírginem castam, v1 1180 [img]). "Omnia ut in Festo, pag. 1092. et sequentibus, servato modo Octavæ diei Simplicis, præter hic posita" (v1 1197 [img]).
- Right: 6 July, 11 Aug, 22 Aug, 8 Nov.

**A5. 4 July 2027, Sunday in the octave of SS. Peter and Paul: the whole Office.** CONFIRMED.
Site: the Office of 29 June (invitatory Christum Regem regum, its nine antiphons and responsories, Lauds "Petrus et Joánnes", chapter Petrus quidem, Hours, Vespers antiphon); lessons i-iii, v, vii-ix "in præparatione". Should be: the Office printed for that Sunday, pp. 573-576, v2 655-658 (655, 657 [img]): Gaudéte et exsultáte, Common of Apostles, responsories Ecce ego mitto vos ..., Lauds Hoc est præcéptum meum, short responsories with Allelúia, lessons of the Sunday's Apostle and homily.

**A6. 21-26 April 2027, Lauds, Memoria of S. Agnes.** CONFIRMED.
Site: "Agnétem cæli suscépit cúria". Should be: "Agnes Soror nostra Deum pro nobis ínvoca: Agnes Agni Sponsa salútem nobis ímpetra, allelúia" (v1 1182 "Per Octavam S. Agnetis. Ad Memoriam in Laudibus Aña." [img]; v2 485 [img]).

**A7. 29-30 June 2027.** CONFIRMED.
- 29 June Vespers: Memoria of S. Paul superfluous (v2 637-638 [img]; Ordo 1913 "In V. m. Dom. et Bapt.").
- 30 June Lauds: Memoria of S. Peter should be "Petre amas me? ... ℣. Tu es Petrus ... Deus, qui beáto Petro"; site "Petrus Apóstolus et Paulus / Annuntiavérunt / Deus, qui hodiérnam" (v2 642 [img]-643).
- 30 June Vespers: prayer should be "Deus, qui hodiérnam diem Apostolórum"; site "Deus, qui multitúdinem Géntium". The Memoria of the octave of the Apostles is superfluous (v2 643, 644 [img]).

**A8. 11 July Lauds, Memoria of the octave of SS. John and Companions:** ℣. Mirábilis said twice; should be "Justi autem in perpétuum vivent" (v2 676 [img]). CONFIRMED.

**A9. 16 July Vespers, Memoria of the octave day of SS. John and Companions:** ℣. "Lætámini"; should be "Ora pro nobis beáte Joánnes" (v2 686 [img]). CONFIRMED.

**A10. 7, 8, 9 August Lauds, Memoria of S. Dominic:** ℣. "Justus germinábit"; should be "Justus ut palma florébit" (v2 737 [img]). CONFIRMED.

**A11. 13 August Vespers, 14 August Lauds.** Memoria of S. Laurence at Vespers: ℣. should be "Posuísti Dómine"; S. Emygdius at Lauds: "Magna est glória ejus" (v2 764 [img]). CONFIRMED.

**A12. 10 August Vespers: Memoria of S. Tiburtius missing** (Aña "Inclytus Martyr Tibúrtius", ℣. Posuísti; v2 764 [img]). CONFIRMED.

**A13. 21 August Lauds, Memoria of the Assumption:** ℣. "Elégit eam", the same as the day's; should be "Speciósa facta es" (v2 781 [img], 797 [text]). CONFIRMED.

**A14. 17-21 August Vespers, Memoria of S. Hyacinth:** site "Prædicatórum Ordinis flos"; should be "Tuum Dómine fac sentiámus auxílium" (v2 787 [img]). CONFIRMED.

**A15. 29, 30, 31 August, 1, 2 September Vespers, Memoria of S. Augustine:** site "Hódie gloriósus Pater"; should be "Lætáre mater nostra Jerúsalem" (v2 816 [img]). CONFIRMED.

**A16. Memoria of an octave day at its I Vespers: the antiphon of the days within the octave is used instead of the one printed for the octave day.** CONFIRMED, all [img].
| Vespers of | should be | v2 |
|---|---|---|
| 8 July | Beatíssimæ ... Visitatiónem | 670 |
| 15 July | In poténtia bráchii tui | 685 |
| 28 July | Celsi mériti María | 713 |
| 16 Aug | Beátus Lauréntius dum in cratícula | 790 |
| 22 Aug | Magnus præco Hyacínthus | 800 |
| 5 Sept | Benedícta tu a Deo tuo Rosa | 839 |
| 14 Sept | Beatíssimæ ... Nativitátem | 868 |
| 5 Oct | Dum sacrum mystérium | 951 |
| 16 Oct | O novi Mundi lampas ("ut in j. Vesperis Festi") | 962 |
| 17 Nov | O Martíne, o pie; ℣. Justum dedúxit | 1070 |
| 1 Dec | Inclyta sanctæ Vírginis Catharínæ | 1109 |
Right: 26 April, 30 June, 10 August. Same in November and December 2026 (past).

**A17. Memoria of the octave day itself from the Common.** CONFIRMED.
- 6 Oct Lauds and Vespers (S. Michael!): site Common of Apostles, "Vos, qui secúti estis me" / "In regeneratióne"; should be "Factum est siléntium", ℣. Adoráte Deum / "Archángeli Michaélis", ℣. Stetit Angelus (v2 952 [img]).
- 17 Oct Lauds, Vespers (S. Louis Bertrand): the feast's antiphons (v2 962 [img]).
- 18 Nov Lauds, Vespers (S. Martin): "O quantus luctus" / "O beátum Virum" (v2 1070 [img]).
- 2 Dec Lauds, Vespers (S. Catherine V.M.): "Prudens et vígilans" / "Ave Vírginum gemma" (v2 1111 [img]).

**A18. 1 November, Vespers (2026 past, 2027).** CONFIRMED.
- A Memoria of the feast's own octave, with the same antiphon (Salvátor mundi), versicle and prayer as the Magnificat. Superfluous.
- Vespers of the Dead: three prayers; should be "cum sola Oratione Fidélium" (v2 1019-1020 [img]).

**A19. 8 October Lauds, Memoria of the Rosary:** ℣. "Elégit eam", the same as the day's; should be "Speciósa facta es et suávis" (v2 954 [img]). CONFIRMED.

**A20. Third Nocturn on 54 days of 2027: the first homily of the Common is read although the page names another.** CONFIRMED (lh.py; page images v2 610, 655, 684, 1197, 1198).
"Homilia in Evangelium Sint lumbi. de Communi unius Confessoris non Pontificis, pag. 83*." Site gives "Confíteor tibi Pater" (Matt. 11). The other homilies of the Commons are not in commonlessons1909.json. The Gospel at Pretiosa of the same days is wrong with it.
- Sint lumbi (p. 83*, v2 1197): 05-26, 06-05, 06-12, 06-13, 07-03, 07-15, 07-24, 07-28, 07-30, 08-31, 09-06, 09-20, 09-26, 10-05, 10-07, 10-12, 10-22, 10-26, 11-14, 11-24, 11-26, 12-02, 12-09, 12-23.
- Homo péregre proficíscens (p. 78*): 06-10, 06-22, 07-07, 07-13, 08-08, 09-25, 11-04, 11-15, 11-29, 12-17.
- Designávit Dóminus (p. 84*): 07-18, 07-19, 07-31, 08-09, 08-19, 10-25.
- Nolíte timére pusíllus grex (p. 84*): 08-18, 08-26, 09-10, 10-19, 11-13, 11-20.
- Descéndens Jesus de monte (p. 65*): 06-19, 09-27. Videns Jesus turbas (p. 65*): 07-11, 11-06. Atténdite a ferménto (p. 66*): 08-13, 10-09. Ecce nos relíquimus (p. 85*): 10-16, 11-03.
The rubrics "Lectiones ... de Communi" for the first Nocturn were tested in the same way and are right.

**A21. 26 May 2027 Matins (S. Philip Neri), first Nocturn.** CONFIRMED. (Sharper than rub09 item 39.)
Site: three lessons of the Common. Should be: two lessons of the Feria (Acts) and as third the first of the Common. v2 255, p. 173 [img]: "Si in hac Feria secunda et sequentibus aliis duabus contigerit fieri Officium de aliquo Sancto non habente Lectiones proprias aut de Communi in primo Nocturno, legantur duæ Lectiones de Feria; et tertia erit prima ex illis quæ habentur in Communi Sanctorum pro primo Nocturno de Scriptura."

**A22. 26 April 2027 Matins (Translation of SS. Dominic and Gregory), versicle.** CONFIRMED.
Site: "Amávit eum Dóminus". Should be: "Lætámini in Dómino, et exsultáte justi, allelúia" (v1 1194 [img]; Ordo 1913 "V. e I. Noct. plur. Mart.").

**A23. 8 May 2027 Matins (Apparition of S. Michael), psalms, antiphons, versicle.** CONFIRMED.
Site: Common of Apostles in Paschaltide, "Tristítia vestra", Psalms 74, 96, 98, ℣. Nimis honoráti sunt. Should be: Psalms 5, 8, 10 with "Stetit Angelus", "Ascéndit fumus", "Míchael Archángele", ℣. Stetit Angelus (v1 1231, p. 1145 [img]; 1232 [text]). The responsories follow Joseph's ruling of 18 December (the book has In conspéctu géntium etc., v1 1232-1233).

**A24. Several Memoriae of the same kind: the fixed order of the Commons is not kept.** CONFIRMED. (rub09 item 29 has some of these for the antiphon only.)
Site repeats the day's own versicle, and for a Saint of the same kind also the antiphon: e.g. 16 June Lauds "Euge serve bone", ℣. Justus germinábit, twice; 17 July, 31 July, 22 Oct the same; 30 July Vespers "Conféssor Dómini", ℣. Amávit, twice.
v2 1189-1190 [img]: "Si contingat fieri plures Memorias de aliis Confessoribus in Laudibus, Pro j. Memoria dicatur Aña Beátus ille servus ...; Pro ij. Fidélis servus ...; Pro iij. Serve bone. Versiculi autem hoc ordine dicantur: I. Justus ut palma. II. Justum dedúxit. III. Amávit eum."
v2 1192 [img]: II Vespers "Conféssor Dómini / Iste Sanctus / Ecce vere Israelíta", ℣℣. Amávit / Justum dedúxit / Justus ut palma. Virgins: v2 1201 [img] "Accínxit / Hæc est Virgo sápiens, et una / Média nocte". One Martyr, several Martyrs: v2 1153-1182 [text].
For an octave: v2 1056 [img] "℣. de Communi unius Confessoris, secundum ordinem Memoriarum".
Places still to come: Lauds 43 (Confessors 34, Virgins 4, several Martyrs 3, one Martyr 2), Vespers 22 (16, 4, 0, 2). List: dupv.json.

**A25. The Breviary's own list of misprints is not applied.** CONFIRMED (v2 1367 [img]; the same list v1 1559). Corrections of the printed book itself, so no conjecture:
| Day, Hour | site | book corrects to | page |
|---|---|---|---|
| **25 Dec 2026** and 2027 Matins, hymn Christe Redémptor | Ex Patri Patris Unice | Ex Patre | v1 p. 201 |
| 3 Mar 2027 Matins, lesson | Pius Séptimus Póntifem Máximus | Póntifex | v1 p. 861 |
| 8 July 2027 Matins, lesson | extólli videdátur | videbátur | v1 p. 1047 |
| 23 May 2027 None | Verbo Dómini cæli firmát sunt | firmáti sunt | v2 p. 170 |
| 27 May to 3 June 2027 Prime | Jesu Christi Fili Dei vivi | Jesu Christe | v2 p. 185 |
| 24 May 2027 Vespers, hymn | Vírginis castæ pueríque puri | Vírgines castæ | v2 p. 486 |
| 16 July 2027 Matins, resp. vj | génuit Judæa María | Maríam | v2 p. 603 |
Also there: S. Venantius (18 May) is Simplex, not Duplex (v2 p. 476); no effect in 2027. The rubric v1 p. 295 loses "et nisi in Officio Defunctorum": see B1.

## B. Wrong but smaller

**B1. 2 November (2026 past, 2027), Matins, second and third Nocturn:** "Pater noster" and "Et ne nos indúcas" are not there; at the first Nocturn they stand only inside a rubric. The Office of the Dead prints them after each of the three versicles (v2 1294, 1297, 1300 [img]), and the list of misprints strikes the words that excepted this Office (v1 p. 295). CONFIRMED.

**B2. 28 November: B. Zedislava (Duplex) is in no day and not in the calendar.** v2 1100, p. 1018 [img]; v2 1368 [img] "Die vigesima octava Novembris legendum erit Officium de B. Zedislava O. P. quod in priore parte Breviarii, pag. 1210. positum est" (v1 1296 [text]). Joseph has ruled that she be added; still open. 28 Nov 2027 is the first Sunday of Advent. CONFIRMED.

**B3. 12 September 2027 Lauds:** "Sub tuum præsídium" beside the octave of Our Lady's Nativity (v2 295). Goes away when the Holy Name of Mary is put in (rub09 item 8). CONFIRMED.

**B4. 12 and 18 November Vespers:** versicle after the hymn "in præparatione". CONFIRMED.

**B5. Past: 7 Nov 2026 Vespers, 8 Nov 2026:** Memoria of the last Sunday after Pentecost although 2026 had 24 Sundays; should be the fourth after the Epiphany, "Dómine, nonne bonum semen", "Famíliam tuam" (rule: v2 440 [img], "Cum fuerint plures viginti duabus, tunc post vigesimam primam Dominicam resumantur quæ eo anno superfuerunt post Octavam Epiphaniæ"). Same cause as rub09 item 11. CONFIRMED.

## C. Letters
- 3-8 July 2027 Vespers, "Sancta María, vírginum píssima": piíssima (v2 653 [img]). CONFIRMED.
- 7 Nov 2027 Lauds "Dómimine, nonne bonum semen": Dómine.

## Q. Question for Joseph
**Q1. "Mutanda et addenda" of the 1909 Breviary (v2 1368 [img], also v1 1560).** The book itself says: the Holy Name on the first Sunday after the octave of Epiphany (2027: 17 January); 15 January B. Francis de Capillas with Memoria of S. Maurus; 11 February the Apparition of Our Lady; the Espousals to 20 February. The site has the Holy Name on 15 January (Joseph's ruling of 12 December, which rests on the body of the Breviary) and the Espousals on 11 February. The Ordo 1913 follows the list: "15. B. Francisci de Cap.", "11. Apparitio B. V. M. Im.", "20. DESPONSATIO B. V. M. ... In Brev. 11. h. m." It also answers the open point in NOW.md on the slip at 20 February. (part09c has the same.)

## Mixed books
None found among these rubrics: no text of the 1924 Breviary met on the days read.

## Checked and right
Corpus Christi and its octave (invitatory, hymns, one antiphon a day, versicles with allelúia, Memoria of the Trinity on 28 and 29 May only, no Saints); Trinity Sunday; the free Sundays 20, 27 June, 17, 31 October apart from A2; the antiphons and prayers of all Saturdays and Sundays June to November apart from A3 and rub09 item 11; five antiphons at Lauds, 1-2-3-5 at the Hours; Glória Patri at Lauds on every day; the octave Memoriae on ordinary days except those named; All Souls apart from B1; Transfiguration; the feasts of Our Lady and the two feasts of S. Stephen and S. John the Baptist in August as in the Commons.

## Not checked
Rubrics word for word the same as in vol. 1 (Psalter, Commons, Office of the Dead, order of the Hours: 302). The English side, the chant and the choir notes were not read. Lessons were checked for which lesson is read, not word for word.
