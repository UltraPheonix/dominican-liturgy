# xmas54: second review of the 1954 Office, 21 Dec 2026 to 6 Jan 2027 (site v606, /tmp/wt-qc)
Read-only. Nothing changed on the site, on GitHub or in the project. Laptop: 8 pictures of Ordo 1944 pages written to
~/Desktop/overnight/qc1221/xmas54/ (o44-007, 008, 147-152.png); nothing left running.

## A
A1. CONFIRMED. 2027-01-02 Matins, hymn (B. Stephana, Virgin, not Martyr): the site gives the hymn of a Virgin MARTYR.
  Site: "Vírginis festum cánimus trophæum", then "Hæc tua Virgo dúplici beáta ... dómuit cruéntum Córpore sæclum" and "Unde nec mortem ... Sánguine fuso méruit sacráta".
  Correct (Common of a Virgin not Martyr, p. 112*, pdf 2012, image seen, "In utrisque Vesperis et ad Matutinum Hymnus"): "Vírginis festum cánimus beátæ, Accipe votum.", then at once "Hujus obténtu", then "Glória Patri"; no strophes 2 and 3.
  Cause: sancti24.py takes the hymn from the Virgin Martyr's Common, p. 99* ("Omnia fiant ut in Communi unius Virginis et Martyris, præter hic posita": the hymn IS "hic posita").
  Same on 25 hymns, 22 dates: 2026-11-16 (Matins, Vespers); 2027: 01-02 M; 04-12 V; 04-13 M; 04-26 V; 04-27 M; 05-11 V; 05-12 M; 06-08 V; 06-09 M; 07-21 M; 07-23 M; 07-29 M; 08-12 M, V; 08-18 V; 08-19 M; 09-04 M; 10-12 V; 10-13 M; 10-29 V; 10-30 M; 11-16 M, V. (Paschal dates 04-12 to 05-12: same cause, Paschal Common not looked at.) Right: 2027-01-18 Vespers and the martyrs' days.
A2. CONFIRMED. 2026-12-28 (and 2027-12-28) Matins, R. vij, verse broken.
  Site: "℣. Sub throno Dei Sancti clamant: / ℟. Víndica Dómine sánguinem Sanctórum tuórum, * Qui effúsus est. / ℟. Qui effúsus est."
  Correct (p. 293, pdf 371, image seen): "℣. Sub throno Dei Sancti clamant: Víndica Dómine sánguinem nostrum. ℟. Qui effúsus est." The English is broken in the same way.
A3. CONFIRMED. 2026-12-24 (and 2027-12-24) Matins, choir directions: the site tells the choir to prostrate on a day when the book forbids it, and contradicts itself in the next line.
  Site: "Prosternunt se super formas, detecto capite. ⟨642⟩"; "ad Glória Patri prosternunt se"; then "Non fiant Prostrationes."
  Correct: "Omnes profunde inclinant, detecto capite", "ad Glória Patri profunde inclinant" (as on the other days). Book p. 248 (pdf 326, image seen): "AD MATUTINUM. Non fiant Prostrationes."; Cæremoniale n. 1344: "Ad Matutinum nec prostrationes fiant".
  Cause: tools/office/posture.py, prostrate(): `if hour == 'Matutinum' and date[5:] == '12-24': return True`. Seen in choir only.

## B: Latin and rubrics
B1. CONFIRMED. 2026-12-27 (and 2027-12-27) Sext, short responsory: after "℣. Mémores erunt nóminis tui Dómine, Allelúia." comes at once "℣. Glória Patri"; "℟. Allelúia, allelúia." is missing and an "Allelúia" is stuck to the verse (p. 284, pdf 362, image seen; compare Terce and None). The only 2 in the year.
B2. CONFIRMED. 2027-01-05 Prime, Pretiosa: the site gives "In princípio" with "si Evangelium proprium in promptu non habuerint"; the day has its own rubric, p. 346 (pdf 424): "AD PRETIOSA Legendum est Evangelium Vigiliæ" (Matt. 2, "Defúncto Heróde", p. 345); Ordo 1944, 5 Jan.: "In Pret. Evang. propr." (The general fallback question is open in NOW § 5; this day is not covered by it. 24 Dec has its Gospel, rightly.)
B3. CONFIRMED. Martyrology (tools/office/mart25/mart1925.json; pages seen):
  - Prime 2027-01-02 (text of 3 Jan): "... Basilíi Magni orátio, in ejus die In Cilícia sanctórum Mártyrum Zósimi" : words and paragraph lost. Correct (Mart. 1925 pp. 3-4, pdf 17-18): "in ejus die festo hábita." New paragraph: "In Cilícia ...". (hábita is half struck out in the scan, but legible)
  - Prime 12-31 (2026, 2027): the ending twice: "Et álibi aliórum plurimórum ..." and "Et álibi: aliórum plurimórum ...". Once is right (the book prints the model ending there, p. 2). English twice too.
  - "IIn Béthlehem Judæ" for "In" on 2026-12-27; the same "IIn" on 2027-04-21, 10-05, 10-17, 12-27.
  - Out of my days: 2027-10-15 (text of 16 Oct): "sancti Berchárii, Abbátis et In Africa sanctórum Mártyrum ducentórum septuagínta, páriter In Africa ... coronatórum." Correct (p. 266, pdf 150): "Abbátis et Mártyris. / In Africa sanctórum Mártyrum ducentórum septuagínta, páriter coronatórum." Two entries run together (new paragraph lost) also on 2027-02-11, 05-21, 09-18.
B4. CONFIRMED. 2026-12-25 Lauds: the row headed "Capitulum, Hymnus, Versus" shows in choir "Capitulum legit Hebdomadarius ...; Chorus respondet Deo grátias" though the text says "Non dicatur Capitulum, neque Hymnus neque ℣." (p. 266).
B5. SUSPECTED, a question for Joseph. 2027-01-03, Holy Name: the site has Totum Duplex II classis with the Memoria of the Octave day of St John at Lauds and of B. Zedislava at both Vespers. That is right by the 1924 book (p. 322; §§ XV.4, XXXII.2) and the Antiphonarium of 1933 (p. 357, II classis). But the Ordo of 1944 (2 Jan., page image seen) has "Tot. Dupl. 1. cl.", "De die oct. S. Steph. hoc anno nihil fit", no Memoria at I Vespers, "In Vesp. m. seq. ttm."; and: "NOTA. Conclusio Orat. SS. Nominis in Brev. debet esse: Per eumdem. (S.R.C. D. 3244)", where the site ends "Qui tecum vivit" (as printed 1924). If 1954 follows the later rank: no Memoria of St John's Octave day on 3 Jan, none of B. Zedislava at Vespers on 2 and 3 Jan (only at Lauds of 3 Jan), and the prayer ends "Per eúmdem".
B6. SUSPECTED, a question. Compline blessing "Benedíctio Dei omnipoténtis ... descéndat super vos / nos" (p. 51: "si sit alius ... super nos") is shown only in choir, on all days: a person alone sees no blessing. No ruling found.

## B: English that says something else than the Latin
E1. Matins blessings on feasts of Our Lady (22 Dec; 22 days, 86 blessings in the year): "Alma Virgo vírginum intercédat pro nobis" = "May the Eternal Father bless us with an eternal blessing"; "Nos cum Prole pia benedícat Virgo María" = "May the grace of the Holy Spirit enlighten ..."; "Jesus Maríæ Fílius sit nobis clemens" = "May Christ to all His people give ..."; "Stella María maris succúrrat" = "May the Spirit's fire Divine ...". The ordinary blessings were put beside the Marian ones.
E2. Blessing of lesson v, "Ad gáudia Paradísi perdúcat nos misericórdia Christi" = "May the Son, the Sole-begotten, mercifully bless and keep us": 290 days (every nine-lesson day).
E3. 22 Dec, Patronage: antiphons in the English of the Nativity of Our Lady: "This day was born the glorious Virgin Mary" (Lauds, Prime, Vespers; 31 rows a year), "This day is the Birthday of the holy Virgin Mary" (Lauds, Terce; 24), "keep solemnly the Birthday of Mary ... her Birth, a step toward" (Benedictus; 7). Latin: "Solémnitas gloriósæ Vírginis", "Solémnitas est hódie", "Solemnitátem hodiérnam".
E4. "℣. Speciósa facta es et suávis" = "℣. O holy Mother of God." (22 Dec Matins and Sext; 19 a year). Right at None: "Thou art become beautiful and sweet".
E5. 2027-01-06 Matins lesson v: the second half is another passage of St Leo ("Thus were these glad tidings ... Then was the Saviour borne into Egypt ... banished falsehood"); "Agnoscámus ergo, dilectíssimi, in Magis adoratóribus Christi ... inítia celebrémus" is not translated.
E6. 2027-01-06 Matins R. viij (also 01-09, 01-13): "℣. Stella, quam víderant Magi ... supra ubi erat Puer" = "℣. and when they had opened their treasures ..." (repeats the response).
E7. 2027-01-01 Matins lesson vi: two sentences more than the Latin; lesson viij: also holds the first sentence of lesson ix.
E8. Latin left standing: "Stéphanus autem full of grace and power" (26 Dec, Matins R. j, R. ij, chapter at Lauds, Terce, Vespers; 10 rows with 2027).
E9. "Eternal praise and glory be ..." leaves out "Qui natus es de Vírgine" in the last strophe (25, 27, 29 Dec and others, 36 hymns).
E10. "O Mary, how holy and how spotless": the repeated part is wrong (25 Dec Matins R. vj, 1 Jan R. v): response shown = "How holy and how spotless ... too dull to praise", for "Quia quem cæli cápere non póterant".
E11. 21 Dec Matins R. vij garbled: "These are they By the light of * whose teaching the Church is glorified" (9 days); R. j verse goes on beyond the Latin ("and you shall stand before governors and kings ...", 8 days).
E12. "through Christ our Lord. Through Christ our Lord." at the end of Prime (423 rows, 417 days); "through the same. Through the same our Lord ..." (184 rows, 61 days, e.g. 25 Dec).
E13. After Glória Patri the response differs from the one given above: 23 Dec R. iij "Proceed prosperously.", 29 Dec R. ix, 31 Dec R. vj, 1 Jan R. iij, 2 Jan R. iij "Whose I am not worthy.", 6 Jan R. ix.
E14. Hymns with two translations mixed in one strophe: 2 Jan Matins "blessed with a twofold Who, in her body vanquishing" and "our Purge our offences" (34 rows); 28 Dec Matins and Vespers "Man's tongue never can tell ..." (22); 25 Dec Matins st. 6; 26 Dec Vespers; 30 Dec, 1 and 5 Jan "Soon rises, in that modest shrine"; 31 Dec Iste Conféssor.
E15. 23 Dec Matins ant. "Be not thou afraid the things which made him rich, or his glory shall not descend" (39 Wednesdays). 26 Dec Matins R. iij "looking steadfastly at the assembly" beside the corrected "in cælum".

## C
- Last strophe of Epiphany broken in the wrong place: "Qui apparuísti hódie, Cum / Patre et Sancto Spíritu" (65 hymns, 5 to 13 Jan); "Mutávit unda oríginem.." with two stops (11 hymns, 6 to 13 Jan).
- 27 Dec Terce chapter "obviávit illi": the book does print it there (p. 283, image), but "obviábit" at Lauds (and Ecclus. 15, 2): misprint kept without a note. Same page: "ín nómine Dómini", as printed.
- "conféssi sunt : ómnia", "obséquia !", "tenére :" stray spaces; "Psalm 118, xj" in English beside "viii" (186 rows).
- Outside: 2027-02-01 Vespers, "Gaude María Virgo" stops at Glória Patri without the last ℟.

## Right (each Hour of the 17 days read)
Which Office and where Vespers belongs: 21 II Vesp. of St Thomas + Patronage + O Oriens; 22 II Vesp. of the Patronage + B. Margaret + O Rex géntium; 23 II Vesp. of B. Margaret + O Emmánuel; 24 I Vesp. of Christmas alone; 25 + St Stephen; 26 + St John, Nativity; 27 + Innocents, Nativity; 28 + St Thomas, Nativity; 29 II Vesp. of St Thomas + Nativity, Stephen, John, Innocents; 30 the Sunday (p. 296) + Silvester, Nativity, Stephen, John, Innocents; 31 I Vesp. of the Circumcision alone; 1 Jan + B. Stephana (p. 322); 2 I Vesp. of the Holy Name + B. Zedislava; 3 II Vesp. + B. Zedislava; 4 Octave of the Innocents + Our Lady; 5 I Vesp. of the Epiphany; 6 alone.
Psalms and their order, antiphons, chapters, short responsories (Alleluia), hymns and last strophes, versicles, Gospel antiphons, prayers and endings; Matins (invitatory or none, versicles, blessings, lessons, responsories, Te Deum: none on 24 and 28 Dec); Preces (23 Dec, 2 and 4 Jan; none on 21, 22, 24, 5 Jan); Prime's versicle, Martyrology of the next day and moon 13 to 29; Pretiosa except B2; Compline; Eve Martyrology; Genealogy, Mass and Lauds of Christmas; Gospel of St Luke on 6 Jan.
Latin compared by machine with the 1924 text in five-word groups; the doubtful words looked at on the page (01-03 "putas", 22 Dec "instítui", 23 Dec "cœpto", "suscépit") are right. Ordo of 1944 read for all 17 dates (no entry for 22 Dec by the tool: read on the scan): agrees, save B5; its Q.T. and Sunday entries do not apply in 2026.

## Not checked
The page in a browser; chant and tones; the 1962 or 1909 Offices; psalm verses letter by letter; the Martyrology's Latin against the page image except where cited; middle parts of the English lessons (length compared by machine, beginnings and ends read); the Paschal Common for A1; most accents on the image (compared with the machine text only).
