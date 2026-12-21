# rub54: the 1954 Office against the general rubrics of the 1924 Breviary

Checked: the live version v606 in /tmp/wt-qc, 420 days built from the 1924 Breviary (b24a), 8 Hours each, 1 Nov 2026 to 31 Dec 2027.
Only 1924 sources were used as proof: the general rubrics, tables and pages of the Breviary, the Antiphonarium 1933 with its supplement, and the Ordo of 1944.
"p." is the printed page, "pdf" the scan. "Image" means I saw the page itself.

Other files here:
- `ledger.tsv`: one line for each of the 220 paragraphs of the general rubrics.
- `compline_alleluia.tsv`: every evening on which Compline's responsory needs the double Alleluia.
- `mixed.tsv`: every piece of the 1954 Office taken from a book other than the 1924 Breviary.
- `findings.log`: short working notes. The `.py` files are my own tests.

Result by paragraph: 138 followed, 38 broken on some day, 3 doubtful, 39 not applicable, 2 not visible in the pages of the Office.

# Findings

## A: someone praying would say the wrong thing

**1. Little Hours with the wrong psalms and antiphons. CONFIRMED.**
- Dates: 2027-05-24, 2027-09-25, 2027-11-11 (and 2026-11-11); Prime, Terce, Sext, None.
- Site: the Sunday psalms under the feast's antiphons.
- Should be: psalms and antiphons of the weekday.
- Proof: p. 1301 (pdf 1379) and p. 1627 (pdf 1703), images: "Ad Horas minores Psalmi cum suis Ant. de Feria currenti"; § XII.4 and 6; Ordo 1944, 24 May, 25 Sept., 11 Nov.: "Ad Horas min. Ps. et ant. fer."
- S. Martin (11 Nov) rests on the Ordo's rank, "Tot. Dupl. (commune)"; the 1924 book still has him 2nd class.

**2. Compline with the Sunday psalms (4, 90, 133) instead of the weekday's. CONFIRMED.**

| Date | Should be |
|---|---|
| 2027-04-21 (Wed) | 33 in two parts, 60 |
| 2027-07-05 (Mon) | 6, 7 in two parts |
| 2027-07-06 (Tue) | 11, 12, 15 |
| 2027-07-27 (Tue) | 11, 12, 15 |
| 2027-08-26 (Thu) | 69, 70 in two parts |

- Proof: § XII.6; p. 1407 (pdf 1483) for 6 July; Ordo 1944, 11 Aug. and 7 Nov., for octave days: "Compl. fer."
- Cause: the name tests in the Compline rule. "Joseph" also matches S. Joseph Calasanctius, and the octave days of S. Joseph and of SS. Peter and Paul are treated as the feasts.

**3. II Vespers with the psalms of the Common instead of the weekday's. CONFIRMED.**
- Dates: 2027-09-30 (S. Jerome), 2027-12-03 (S. Francis Xavier; and 2026-12-03).
- Site: psalms 109, 111, 112, 115, 125 under "Dómine quinque talénta".
- Should be: the five psalms of Thursday and of Friday, each with its own antiphon.
- Proof: § XII.4 and 6; the Proper prints no II Vespers for either (pp. 971-972, 1643-1645, machine text); Ordo 1944, 30 Sept.: "Ps. fer."

**4. II Vespers without the feast's own antiphon and psalms. CONFIRMED (images).**

| Date | Antiphon due | Psalms due | Page |
|---|---|---|---|
| 2027-11-22 | "Cantántibus órganis, Cæcília Dómino decantábat ..." | Common of a Virgin, p. 110* | p. 1804 |
| 2027-11-23 (and 2026-11-23) | "Oránte sancto Cleménte appáruit ei Agnus Dei" | Common of one Martyr, p. 51* | p. 1807 |
| 2027-12-06 | "Beátus Nicoláus adhuc puérulus multo jejúnio macerábat corpus" | Common of a Confessor, p. 85* | p. 980 |

- Site: weekday psalms and antiphons.
- Proof: the pages named ("In II Vesperis super Psalmos Ant. ..."); § XII.4; Ordo 1944, 23 Nov. and 6 Dec.

**5. I Vespers of the octave days of the Ascension and of the Sacred Heart. CONFIRMED.**
- Dates: 2027-05-12, 2027-06-10.
- Site: psalms 112, 116, 145-147 under one festal antiphon.
- Should be: the psalms and antiphons of Wednesday and of Thursday, then from the chapter of the octave day, without responsory.
- Proof: § XII.8, XXV.2, XXVI.1, XXXI.6; Ordo 1944, 24 May and 22 June: "VF. a cap. (sine R.) seq."

**6. 2027-08-16 Vespers. CONFIRMED.**
- Site: I Vespers of S. Hyacinth with a Memoria of S. Joachim.
- Should be: II Vespers of S. Joachim, whole, with a Memoria of S. Hyacinth.
- Proof: both are 2nd class; § XXVIII.1 b puts a holy day first; the list "Festa feriata", p. [35] (image), names S. Joachim and not S. Hyacinth; Table II, rule 6.
- Cause: the tie rule in js/orank.js does not know the holy days.

**7. The homily of an impeded Sunday is not read in the week (§ VII.1-4). CONFIRMED.**

| Date | Homily due, with its responsories | Site |
|---|---|---|
| 2027-01-20 | 2nd Sunday after the Epiphany octave | Common |
| 2027-07-28 | 8th after the Trinity octave | Common |
| 2027-08-18 | 11th | Common |
| 2027-08-26 | 12th | Scripture, Ecclus. 3 |
| 2027-10-07 | 18th | Common |
| 2027-10-12 | 19th | Scripture, Maccabees |
| 2027-11-03 (or 11-04) | 4th after the Epiphany octave, resumed | Common |

- On 2027-01-20 a Memoria of the Sunday is also due at Lauds and Vespers (§ XXXII.3; p. 384-385), because this Sunday cannot be resumed in November.
- Follows from it: the Pretiosa Gospel of those days is the Sunday's, and R. ix of 2027-10-17 and 2027-11-07 becomes "Honor, virtus" (SUSPECTED; Ordo 1944, 3 and 8 Oct.).
- Proof: Ordo 1944, 30 Oct.: "Hom. Dom. praec. cum RR. III Noct. ... In Pret. Ev. Dom."; the same on 2 May, 3 July, 15 July, 9 Aug., 25 Oct., 14 Nov.
- It works on 2027-04-26. Only paschal24.py does it.

**8. 2027-09-18 (Ember Saturday, B. John Massias), Matins. CONFIRMED.**
- Site: the Ember Gospel and homily stand as lessons i-iii, the Common homily as vii-ix.
- Should be: lessons i-iii "Beatus vir" with the responsories of the Common; the Ember homily with the weekday's responsories as vii-ix.
- Proof: § VIII.1, § XII.5; Ordo 1944, 23 Sept.: "Lect. I Noct. Beatus vir de Comm. ... Hom. fer. cum RR. Sabb."

**9. 2027-06-13, responsory ix. CONFIRMED.**
- Site: "Honor, virtus, et potéstas".
- Should be: "Factum est, dum tólleret Dóminus Elíam per túrbinem in cælum".
- Proof: p. 882 (pdf 960): "Honor, virtus" is said only "postquam Historia dominicalis fuerit semel lecta", and the Sunday before was in an octave; § IX.2; Ordo 1944, 25 June, the same case: "(R. IX Factum est.)".

**10. Memoria of the weekday in Advent. CONFIRMED.**
- 2027-12-22 Lauds. Site: "Consúrge, consúrge" (Tuesday's). Should be "Ponent Dómino glóriam, et laudem ejus in ínsulis nuntiábunt: quia ecce véniet, et non tardábit" (p. 247, image). It is right on 2026-12-23.
- 2027-12-15 Lauds. Site prayer: "Aurem tuam". Should be "Festína, quæsumus Dómine, ne tardáveris" (pp. 234-235, image; § VI.3; Ordo 1944, 20 Dec.).
- 2027-11-29 Lauds. Site: after the Office of the weekday, a "Memoria de Adventu" with the same antiphon, versicle and prayer ("Angelus Dómini nuntiávit", "Excita"). It should be left out: § XXXVII.1, "totum Officium fit de Feria"; Ordo 1944, 29 Nov.

**11. Memoria of the octave day of the Assumption beside the Immaculate Heart. CONFIRMED by the rubric.**
- Dates: 2027-08-21 Vespers, 2027-08-22 Lauds and Vespers.
- It should be left out: § XXIX.9 and Notanda 7, two Offices of the same Person: "omittitur, nisi agatur de mysteriis Domini diversis, Memoria alterius".
- Like case: Ordo 1944, 15 Sept., has no Memoria of the octave of our Lady's Nativity.
- The feast itself is later than 1944, so no printed example of this day was available.

**12. 2027-09-15, the Seven Sorrows. CONFIRMED (images, pdf 1675 and 1686).**
- Prime, versicle of the responsory. Site: "Qui natus es de Vírgine María". Should be "Qui passus es coram Vírgine María".
- Last two strophes at Prime, Terce, Sext, None, and at Compline of 14 and 15 Sept. Site: "María, mater grátiæ" and "Glória tibi Dómine". Should be "Pii Maríæ sérvuli ..." and "Sit summa Christo glória, Amára cujus pássio Ætérna nobis gáudia, Matrísque det Compássio".
- Proof: p. 1610 "In fine Hymnorum duæ ultimæ Strophæ ut in Laudibus"; p. 1599 "Ad utrumque Completorium".

**13. 2027-02-12, the Seven Founders, Terce, Sext, None. CONFIRMED (image).**
- Site: chapters, responsories and versicles of a Confessor ("Diléctus Deo", "Amávit eum Dóminus" ...).
- Should be: those of several Martyrs, p. 68* ("Sancti per fidem", "Lætámini in Dómino" ...).
- Proof: p. 1099 (pdf 1175): "Ad Tertiam, Sextam et Nonam Capitula, RR. et VV. de Communi Plurimorum Martyrum pag. 68*".

**14. 2027-07-06, octave day of SS. Peter and Paul, Terce, Sext, None. CONFIRMED (image).**
- Site: the feast's chapters ("Petrus quidem servabátur", "Angelus Dómini ástitit", "Nunc scio vere").
- Should be: the chapters of the Common of Apostles, p. 38* (Terce "Jam non estis hóspites", as at Lauds).
- Proof: p. 1407 (pdf 1483): "Capitula, RR. et VV. de Comm. Apostolorum p. 38*". The responsories and versicles are right.

**15. Compline, R. "In manus tuas" without the double Alleluia. CONFIRMED.**
- 160 evenings; 129 from 21 Dec 2026 on. Both Complines of a feast are counted. The full list with the reason for each is in `compline_alleluia.tsv`:
  - 2026: 11-01..11-06, 11-08..11-15, 11-17..11-18, 11-20, 11-24..11-25, 11-29..11-30, 12-02..12-03, 12-07..12-11, 12-14..12-15, 12-20..12-22
  - 2027: 01-18..01-19, 01-21..01-22, 05-22..06-11, 06-23..06-24, 06-28..07-02, 07-05..07-06, 07-08..07-09, 07-15..07-16, 07-21..07-22, 07-24..07-26, 08-03..08-06, 08-09..08-11, 08-14..08-24, 08-27..08-30, 09-02..09-03, 09-07..09-08, 09-13..09-15, 09-20..09-21, 09-23..09-24, 09-28..09-29, 10-01..10-10, 10-17..10-18, 10-21..10-22, 10-27..10-28, 10-30..11-05, 11-08..11-15, 11-17..11-18, 11-24..11-25, 11-29..11-30, 12-02..12-03, 12-07..12-10, 12-13..12-15, 12-20..12-22
- Not counted: 24 Dec - 13 Jan and Paschaltide (the site already has it), and Septuagesima to Easter from the evening of 23 Jan 2027.
- Without Alleluia although within an octave: Compline after Vespers of a Sunday, e.g. 2026-12-12, 2027-07-03, 08-07, 08-08, 11-06, 11-07, 12-11, 12-12 (Ordo 1944: "sine Allel.").
- Three to confirm: 2027-05-25 (octave of the Trinity), 2027-05-30 and 2027-06-06 (Sundays kept in the form of the feast).
- Two of the 160 (2026-11-08, 11-10) are not yet built from the 1924 book.
- Proof: § XIX.2, XX.1, XXIV.1, XXVI.2; p. 38*; Ordo 1944, 1 and 2 Nov.: "R. In manus, cum Allel. per tot. oct."

**16. No Litany of the Saints. CONFIRMED.**
- Dates: 2027-04-25, 05-03, 05-04, 05-05. Neither the Litany nor a rubric about it is on the page.
- Proof: § XXXIX.2, "dicantur etiam extra Chorum"; text at pp. 169*-172* (image of p. 169*); Ordo 1944, 25 Apr.: "Litaniae SS. obligant etiam extra Chorum".

**17. Memoria of a Confessor in the Office of a Confessor: the same antiphon and versicle twice. CONFIRMED (images, pp. 84*, 87*).**

| Date, Hour | Memoria | Site | Should be |
|---|---|---|---|
| 2027-01-27, 03-01, 07-31, 09-03, 10-07 Lauds (and 2026-11-14) | S. Julian, S. Albinus, S. Germanus, B. Guala, S. Mark, S. Britius | "Euge serve bone", V. "Justus germinábit" | "Beátus ille servus", V. "Justus ut palma" |
| 2027-09-03 Vespers | B. Guala | "Similábo eum" | "Conféssor Dómini Guala" |
| 2027-10-06 Vespers | B. Matthew | "Similábo eum" | "Conféssor Dómini Matthæe" |
| 2027-10-06 Vespers | S. Mark, Pope | "Dómine quinque talénta" | "Iste Sanctus digne" |
| 2027-07-30 Vespers | B. Mannes | "Conféssor Dómini Mannes" | "Similábo eum" |

- Proof: § XXXII.7; Ordo 1944, 6 Oct., the same case: "S. Marci P. C. (ant. Iste sanctus.)".
- The code follows a ruling of the lead of 17 Dec 2026 ("the Office of the day does not count"). It is not Joseph's, and it contradicts § XXXII.7 ("et Officium illius diei ex Communi desumatur") and the Commons ("de aliis Confessoribus"). It should be reopened.

**18. Memoria on the eve of a feast that is itself impeded: the antiphon of II Vespers instead of I Vespers. CONFIRMED.**
- One Confessor: 2027-02-03, 02-06, 02-13, 05-29, 06-04, 09-25, 11-13. Site "Similábo eum"; should be "Conféssor Dómini N."
- One Virgin: 2027-02-09, 03-22, 05-27, 06-19 (and 2026-12-12). Site "Accínxit"; should be "Ista est Virgo sápiens".
- A holy woman: 2027-01-02, 02-27, 08-07. Site "Accínxit"; should be "Veni elécta mea".
- One Martyr: 2027-11-06. Site "Iste est qui pro lege"; should be "Hic est vere Martyr".
- Several Martyrs: 2027-05-28, 05-31, 06-01 (B. Sadoc), 06-02 (B. Peter Sanz), 07-10 (B. Ignatius), 09-18. Site "Abstérget Deus"; should be "Gaudent in cælis". On 06-01, 06-02 and 07-10 the site says "Abstérget" twice in one Hour.
- Proof: § XXXII.7; pp. 42*, 59*, 75*, 100*, 120*; Ordo 1944, 20 Oct., eve of S. Ursula impeded: "(ant. Gaudent., V. Laetamini.)".

**19. Several Memoriae of Confessors when the Office is not of a Confessor. SUSPECTED (same ruling).**
- 2027-01-14 Vespers. Site: Hilary "Conféssor Dómini", Maurus "Dómine quinque talénta", Paul "Ecce vere Israëlíta". The Ordo of 1944 (14 Jan., the same three) gives S. Paul "Iste sanctus". That fits Hilary "Similábo", Maurus "Conféssor Dómini", Paul "Iste Sanctus" with V. "Justum dedúxit".
- The same question: 2027-01-16, 02-07, 02-14, 02-28, 03-20, 03-21, 06-05, 06-12, 06-13, 07-17, 07-18.

**20. 2027-10-31 Vespers. CONFIRMED (machine text of p. 1731).**
- Site: "Memoria de Octava Omnium Sanctorum" with "Salvátor mundi", the antiphon of II Vespers.
- Should be: Memoria of the feast that begins, with the antiphon of its I Vespers, "Beáti estis Sancti Dei omnes" (pdf 1807).

## B: wrong but minor

**21. Repeating the ninth or third responsory. CONFIRMED (pp. 213, 215, 399, 435, images).**
- The book's cue at the end ("R. Ubi est Abel.") is itself the repetition that stands for the Te Deum. The site repeats the whole responsory a second time: 2027-01-24, 02-14, 02-17, 02-21, 02-28, 03-06, 03-07, 03-10, 11-28, 12-05 (and 2026-11-29, 12-06). SUSPECTED for 2027-03-14 and 03-21.
- Third responsory repeated although "nec ultimum R. resumitur": ferias 2027-02-20, 02-27, 03-03, 03-13; first Nocturn of feasts 2027-01-27, 01-30, 12-01, 12-04, 12-11 (and 2026-12-02).
- 2026-12-20: the repetition is missing.

**22. 2027-03-17 and 03-20, R. ix "In próximo est". CONFIRMED (p. 513, image).** Site: no Glória Patri, the whole responsory again. Should be: with Glória Patri, then only the second part.

**23. Gospel title missing before the homily. CONFIRMED.** 2027-03-04 (Luke), 03-06 (John, Cap. 8, also missing), 08-14 (Luke, Cap. 11), 12-12 (John; and 2026-12-13). On 2027-03-01 lesson vii has "Cap. 1"; the page prints Cap. 4 (p. 492). Images for March, machine text for the other two.

**24. "T P. Allelúia." shown at the end of "Sub tuum præsídium" outside Paschaltide. CONFIRMED.** Lauds, Memoria of our Lady: 2027-01-24, 06-20, 06-27, 09-05, 09-26, 10-17, 11-14, 11-28, 12-05, 12-19 (and 2026-11-29). On 24 January the word Alleluia is even forbidden.

**25. 24 December, Matins (2026 and 2027). CONFIRMED (p. 248, image).** Site: "Prosternunt se super formas" and "ad Glória Patri prosternunt se", followed by the book's own "Non fiant Prostrationes". The added rubrics should be those of a day without prostrations. Cause: tools/office/posture.py line 47. **This is due in three days.**

**26. Pretiosa Gospel. CONFIRMED (p. 395, machine text).** 2027-04-26: site "Confíteor tibi Pater"; should be "Vado ad eum qui misit me". 2027-05-04: site "Ibat Jesus ... Naim"; should be "Quis vestrum habébit amícum". Rule: when the homily is of another Gospel than the feast's, "in Pretiosa legatur illud Evangelium quod lectum est in Matutinis"; Ordo 1944, 2 May: "In Pret. Ev. Dom."

## C: cosmetic

**27. CONFIRMED.**
- 2027-03-28, 29, 30 Vespers: "Quia Dóminus regnávit a ligno" has the sign ℣; it is the ℟ (p. 598, image).
- 2027-03-25 and 03-27 Prime: "Benedictio. Benedictio Divínum auxílium"; the word stands twice.
- 2027-08-18 and 08-22 Lauds: "Veneránda nobis" has the long ending though it is a middle prayer (Modus terminandi). The book prints it in full only for Lauds of the feast.

## Doubtful: for Joseph or a further source

**28. 2027-01-23 Vespers: "Benedicámus Dómino, allelúia, allelúia" on the eve of Septuagesima. SUSPECTED, B.** The site has it plain. P. 431 (pdf 509) and the Ordo of 1944 (5 Feb.) order the double Alleluia, but both for Vespers of the Sunday; in 2027 Vespers are of S. Raymund with a Memoria of the Sunday.

**29. 2027-06-08 Vespers. SUSPECTED, A.** The site has Tuesday's psalms (122-126). That follows § XXXI.8. The Ordo of 1944 (19 and 21 June, a Semiduplex after a day in the octave) says "Ps. et ant. de SS. Corde": 109, 110, 115, 127, 147 under "Unus mílitum".

**30. Preces on privileged ferias when a Duplex is commemorated. SUSPECTED, A.** 2027-02-10 (Ash Wednesday), 03-22, 03-23, 03-24. The site leaves them out, wholly or except at Prime and Compline, as § XLII.5 says. But p. 457 prints them in Lauds of Ash Wednesday (image), and the Ordo of 1944 orders "Preces et Prostr. ad omnes Horas" on 23 Feb. and 4 Apr. although S. Peter Damian and S. Isidore, both Duplex, were commemorated.

**31. 2027-06-03 Compline.** The site gives Compline of the Sacred Heart ("Hauriétis in gáudio", supplement of 1948). The Ordo of 1944 (15 June) gives Compline of the Corpus Christi octave. The later book may have changed it.

# Mixed sources

Pieces of the 1954 Office that rest on another book. Each one is marked in the day files; the full list by date and Hour, 1110 rows, is `mixed.tsv`.

| What | Source | Dates | Place in the code |
|---|---|---|---|
| Paschal Commons, 1924 pp. 126*-127* missing from the scan | Breviary of 1909 | 41 days, 2027-04-01 to 05-22 | paschal24.py 177-189, 725; tools/b09/fix/commune1909_eyepass.json |
| Hours of Pentecost, p. 689 under a pasted leaf | 1909, p. 569 | 2027-05-16 to 05-22 | pent24.py 6, 116; stream24.py 113-118 |
| Our Lady's Saturday, pp. 132*-133* missing; her Memoria "Ave stella" | 1909, p. 154* | 20 days (the six Saturdays of our Lady and Memoriae at Lauds) | sancti24.py 1824-1826, 4989-5025. The Ordo of 1944 confirms "Ave stella., V. Elegit., Or. Concede." |
| Memoria of the Compassion, pp. 936-937 missing | 1909, p. 673 | 2027-03-19 | sancti24.py 1778-1786 |
| BB. Diana and companions, pp. 1328-1329 missing | 1909 | 2027-06-09 | sancti24.py 4018 |
| Pages 868-869 missing | 1909 | 2027-11-07, 11-10 (one prayer also on 01-19) | tempora24.py 342-349, fix/t1909.json |
| Immaculate Heart in June | supplement of 1909 | 2027-06-05, Memoria on 06-04 | sancti24.py |
| Star in some invitatories | place taken from 1909 | wherever 1924 has none | finish24.py 493 |
| 22 misprints and 109 full stops | corrected by comparison with 1909 | see the list | assemble24.py 50-94, slips24.py 218 |
| Feasts added after 1924 | Breviary of 1962 | 27 days | sancti24.py 1710-1717, 2279, 2314, 3642-3816, 4258, 4577-4594; fix/t1962.json |

- Joseph's rulings of 16-17 December allow the 1909 text where a 1924 page is missing, and 1962 for later feasts. If "never mix in 1909" is meant to end that, these are the places.
- A text search found no rule in tools/office/b24 or js/orank.js that rests on the general rubrics of 1909, the Completorium of 1911 or the Ordos of 1913 and 1916.
- The choir rubrics with numbers in ⟨ ⟩ come from the Cæremoniale and are written by one program for both Offices (tools/office/posture.py). Finding 25 comes from there.
- My own work: for finding 28 I had first used the Ordo of 1913 (18 Jan.), which orders the double Alleluia also at Vespers of a feast. I withdrew that proof, and the finding is therefore only SUSPECTED. No other finding rests on 1909, 1911, 1913 or 1916.

# The 44 places where the count of Memoriae differs from the Ordo of 1944

The checker compares a day with the same date of 1944. 43 times the site is right: the count of the Ordo's words was wrong, or 1944 had another weekday or a Polish feast. Once (no. 29) the site has a Memoria too many.

| # | Date | Hour | Site | Ordo 1944 (count of the checker) | §§ | Verdict |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27 | Lauds | 1: de Nativitate Domini | "— m. Nat. Communic. Nativ. et Nativ." (2) | XXVII; XXXIII.1, 2nd | site right: miscount: one ("m. Nat."), the rest is the Mass |
| 2 | 2026-12-29 | Lauds | 4: de Nativitate Domini; de S. Stephano; de S. Joanne; de SS. Innocentibus | "— m. Nativ., S." (1) | XXII.5; XXIV.1; XXXIII.1 | site right: miscount: the Ordo names four (Nativity, S. Stephen, S. John, Innocents) |
| 3 | 2027-01-04 | Vespers | 1: de B. Maria Virgine | "VF. (de die oct.), m. B. V. — Compl. de Nat. (Ps. Dom.); Preces." (0) | XXXII.9 | site right: miscount: "m. B. V." is one |
| 4 | 2027-01-08 | Lauds | 1: de B. Maria Virgine | "— m. B. V. Missa u t feria 6. Radix. de oct. (Ps. Dom.) cum conci, hymn. propr." (2) | XXXII.9 | site right: miscount: one |
| 5 | 2027-01-09 | Lauds | 1: de B. Maria Virgine | "— m. B. V. Missa u t feria 6. Radix. de oct. (Ps. Dom.) cum conci, hymn. propr." (2) | XXXII.9 | site right: miscount: one |
| 6 | 2027-01-11 | Vespers | 1: de B. Maria Virgine | "Vesp. de oct., m. B. V." (0) | XXXII.9 | site right: miscount: one |
| 7 | 2027-01-18 | Vespers | 2: Cathedræ S. Petri qua Romæ primum sedit; B. Andreæ a Piscaria Confessoris | "Vesp. m. seq." (1) | XXXII.2a, c | site right: S. Margaret (19 Jan.) is 2nd class now; in the Ordo of 1944 not yet: the Cathedra as preceding and B. Andrew impeded |
| 8 | 2027-01-22 | Vespers | 1: S. Vincentii Martyris | "Vesp. seq. (Ps. Laudate), m. praec. et Dom. — Compl. Dom." (2) | XXXII.2a; XXXII.3 | site right: 1944 was a Saturday, 2027 is a Friday: no Sunday |
| 9 | 2027-02-27 | Vespers | 2: B. Villanæ de Bottis Matronæ; de S. Maria | "VF. Dom. (cum R.) seq., m. S. Gregorii Magni P.C. et E.D. (Dupl. imped.) — In Compl. R. In Pace.; ad Nunc dimi" (1) | XXXII.8, 9; XXXIII.1 | site right: in 1944 an impeded Duplex (S. Gregory) shut out our Lady; in 2027 only a Semiduplex, so our Lady is added |
| 10 | 2027-03-01 | Vespers | 2: B. Christophori a Mediolano Confessoris; Feriæ | "VF. a cap. seq., m. praec., fer. et S. He lenae Vid. P.P.—In Compl. R. In manus. et Preces." (3) | XXXII.4, 5; XXXIII.1 | site right: S. Helena is a Polish feast |
| 11 | 2027-03-17 | Lauds | 1: Feriæ | "— m. fer. l-a Missa conv. in Choro de feria eum 2-a et 3-a Or. Dom. I. Quadrag." (2) | XXXII.4 | site right: miscount: "m. fer." is one, the rest is the Mass |
| 12 | 2027-03-18 | Lauds | 1: Feriæ | "— m. fer. l-a Missa conv. in Choro de feria cum 2-a et 3-a Orat. Dom. I. Quadrag." (2) | XXXII.4 | site right: the same |
| 13 | 2027-03-28 | Vespers | 2: de Cruce; de S. Maria | "Vesp. (tres tantum Psalmi usque ad Sabb. exclus), m. Cruc. et B. M. V. — Compl. Dom. Processio SS. Nominis. (I" (1) | XXXII.9, 10 | site right: miscount: "Cruc. et B. M. V." are two |
| 14 | 2027-04-03 | Vespers | 2: S. Isidori Episcopi, Confessoris et Ecclesiæ Doctoris; de Cruce | "Vesp. seq. (Ps. de Sabb. sub unica ant. Allel. (ter); reliq. ut in Brev.). — In Compl, (Ps. Dom.) ant. Allel." (0) | XXXII.10; XXIX.7 | site right: the Ordo refers to the Breviary; the Cross every day from here, S. Isidore impeded by the Sunday in 2027 |
| 15 | 2027-04-24 | Vespers | 2: SS. Coronæ spineæ Domini; Dominicæ | "Vesp. seq. (Ps. Laudate.), m. praec. — Compl. Dom." (1) | XXXII.2a, 3 | site right: 2027 is a Saturday: the Sunday impeded by S. Mark is added |
| 16 | 2027-04-29 | Vespers | 1: S. Petri Martyris | "Vesp. seq. (Ps. Laudate), m. praec. et Dom. —r Compl. Dom." (2) | XXXII.1a | site right: 1944 was a Saturday (with the Sunday), 2027 a Thursday |
| 17 | 2027-05-27 | Vespers | 1: B. Mariæ Bartholomææ Virginis | "Vesp. m. BB. Dianae et Sod. VV. O.N. (Semid. imped.) — Compl. ut heri. A R C H ID . V A R S A V . et D IOEC. L" (2) | XXVII; XXXII.1c | site right: miscount: one Memoria, "BB. Dianae et Sod."; in 2027 another feast stands on the next day |
| 18 | 2027-06-28 | Lauds | 1: S. Joannis | "— m. S. Joan. Bapt. 1-a Missa conv. in'Choro de V igilia (sine Gloria) cum 2-э Or. A cunct" (2) | XXV.4 | site right: miscount: "m. S. Joan. Bapt." is one |
| 19 | 2027-07-01 | Vespers | 1: Visitationis B. Mariæ V. | "Vesp. m. seq. et Dom. ttm. — Compl. Dom.   BO HO RO D CZANY. — Vesp. seq. iPs. Laudate.), m. praec. et Dom. tt" (2) | XXXII.1c; XXXII.3 | site right: 1944 was a Saturday |
| 20 | 2027-07-19 | Vespers | 2: S. Vincentii a Paulo Confessoris; S. Margaritæ Virginis et Martyris | "VF. a cap. seq., m. praec., S. Hieronymi Aemil. C. (Dupl. imped.) et S. Margari tae V. M." (3) | XXXII.5 | site right: a Polish feast on 20 July impeded S. Jerome in 1944; he has his own Office in 2027 |
| 21 | 2027-07-20 | Lauds | 1: S. Margaritæ Virginis et Martyris | "— m. S. Hieronymi et S. Margaritae." (2) | XIV.1; XXXII.5 | site right: the same |
| 22 | 2027-07-20 | Vespers | 0: none | "VF. (de festo), m. S. Hieronymi." (1) | XV.3 | site right: the same |
| 23 | 2027-07-27 | Lauds | 0: none | "— m. SS. Nazarii et *" (1) | XIV.1 | site right: the words belong to 28 July; SS. Nazarius and comp. are there on the site too |
| 24 | 2027-07-31 | Lauds | 1: S. Germani Episcopi et Confessoris | "— m. S. Germani. ...et Pius Undecimus, sacrorum Antistitum votis obsecundans, omnium Exerc" (3) | XIV.1 | site right: miscount: one, then a note on a lesson |
| 25 | 2027-08-17 | Lauds | 1: de die Octava S. Laurentii | "(nothing)" (0) | XXIII.2; XXXII.2b | site right: S. Hyacinth is 1st class with octave in Poland; as 2nd class he admits the octave day of S. Lawrence |
| 26 | 2027-08-18 | Vespers | 2: B. Aimonis Taparelli Confessoris; de Octava Assumptionis B. Mariæ V. | "Vesp. et Laud. propr. In Laud.: O beate Hyacinthe preces nostras suscipe; tuis adiuti suffragiis caeli Jruam u" (0) | XXXI.7; XXXII.5 | site right: Polish octave of S. Hyacinth |
| 27 | 2027-08-19 | Lauds | 1: de Octava Assumptionis B. Mariæ V. | "—m. Assumpt. * et S. Hyac." (2) | XXVI.3; XXXII.5 | site right: Polish octave of S. Hyacinth |
| 28 | 2027-08-21 | Lauds | 1: de Octava Assumptionis B. Mariæ V. | "—m. Assumpt. (V. Spe ciosa.) et S. Hyac. M. V. 96 A U G U ST U S ut in I-is Vesp.; Orat," (3) | XXVI.3 | site right: Polish octave of S. Hyacinth; words of the evening counted too |
| 29 | 2027-08-21 | Vespers | 3: S. Joannæ Franciscæ Fremiot de Chantal Viduæ; Dominicæ; diei Octavæ Assumptionis B. Mariæ V. | "VF. a cap. (sine R.) seq., (ant. ad Magn. ut in I-is Vesp.; Orat, ut in Laud.), m. praec. et S. Hyac. — Compl." (2) | XXIX.9; Notanda 7 | **one Memoria too many**: the difference comes from S. Hyacinth's Polish octave and the new feast of 22 Aug.; but of the three on the site the octave day of the Assumption does not belong: it is of the same Person as the feast (finding 11) |
| 30 | 2027-08-23 | Lauds | 0: none | "— m. S. * Hyac." (1) | XXXII.5 | site right: Polish octave |
| 31 | 2027-08-23 | Vespers | 0: none | "Vesp. seq. (Ps. Laudate.) m. diei oct. S. Hyac. ttm. — Compl. Dom." (1) | XXXII.2a | site right: Polish octave |
| 32 | 2027-08-24 | Lauds | 0: none | "—m. diei oct. S. Hyac." (1) | XXXII.2b | site right: Polish octave |
| 33 | 2027-08-24 | Vespers | 1: S. Ludovici Galliæ Regis Confessoris | "Vesp. m. seq. et diei oct. S. Hyac. — Compl. Dom." (2) | XXXII.2c | site right: Polish octave |
| 34 | 2027-08-30 | Lauds | 1: SS. Felicis et Adaucti Martyrum | "—m. SS. Feli cis et Adaucti Mm. (I P O ) eant, om itt. m. SS. Felicis et Adaucti." (4) | XIV.1 | site right: miscount: one, SS. Felix and Adauctus |
| 35 | 2027-08-31 | Vespers | 0: none | "VF. a cap. seq., m. praec. et S. Aegidii Abb. SEPTEMBER" (2) | XV.3; Notanda 12 | site right: B. Bronislava (Polish, 1 Sept.) put S. Giles into a Memoria; in 2027 he has his own Office, and after a Duplex a three-lesson feast has none at I Vespers |
| 36 | 2027-09-01 | Lauds | 0: none | "— m. S. Aegidii. H o d ie p e r m itt. u n ic a M is s a v o tiv a S S . C o r d is J e s" (1) | XV.1 | site right: the same |
| 37 | 2027-09-01 | Vespers | 0: none | "VF. (de festo), m. seq." (1) | XV.1 | site right: the same: the feast of three lessons ends at None |
| 38 | 2027-09-27 | Vespers | 1: SS. Cosmæ et Damiani Martyrum | "VF. a cap. seq., m. praec. — In Compl. Preces. A R C H ID . C RAC. — Vesp. seq. (Ps. Laudate.), • nulla mem. —" (0) | XXXI.7 | site right: miscount: "m. praec." is one |
| 39 | 2027-11-03 | Vespers | 3: B. Simonis Ballacchii Confessoris; de Octava Omnium Sanctorum; SS. Vitalis et Agricolæ Martyrum | "VF. a cap. seq., m. praec., oct. et SS. Vitalis et Agricolae Mm." (4) | XXXII.5; XXXIII.1 | site right: miscount, as 2026 |
| 40 | 2027-11-04 | Lauds | 2: de Octava Omnium Sanctorum; SS. Vitalis et Agricolæ Martyrum | "— m. oct. et SS. Vitalis et Agricolae. lae Mm. de Porres C.O.N. (Dupl. imped.) et oct. (si" (4) | XXVI.3; XIV.1 | site right: miscount, as 2026 |
| 41 | 2027-12-27 | Lauds | 1: de Nativitate Domini | "— m. Nat. Communic. Nativ. et Nativ." (2) | XXVII; XXXIII.1 | site right: miscount, as 2026 |
| 42 | 2027-12-29 | Lauds | 4: de Nativitate Domini; de S. Stephano; de S. Joanne; de SS. Innocentibus | "— m. Nativ., S." (1) | XXII.5; XXIV.1; XXXIII.1 | site right: miscount, as 2026 |
| 43 | 2026-11-03 | Vespers | 3: B. Simonis Ballacchii Confessoris; de Octava Omnium Sanctorum; SS. Vitalis et Agricolæ Martyrum | "VF. a cap. seq., m. praec., oct. et SS. Vitalis et Agricolae Mm." (4) | XXXII.1c, 2c, 5; XXXIII.1 | site right: miscount: the Ordo lists three |
| 44 | 2026-11-04 | Lauds | 2: de Octava Omnium Sanctorum; SS. Vitalis et Agricolæ Martyrum | "— m. oct. et SS. Vitalis et Agricolae. lae Mm. de Porres C.O.N. (Dupl. imped.) et oct. (si" (4) | XXVI.3; XIV.1 | site right: miscount: the Ordo lists two; the rest is the evening |

# Section by section: tested, how, result

"Dates" are given in the findings. The single paragraphs are in `ledger.tsv`.

| Section | Tested | How | Result |
|---|---|---|---|
| I-III Office of the season, Sundays, ferias, vigils, Paschaltide | yes | own calendar model; lessons, psalms, Alleluia on 420 days | right |
| IV-V Sundays, first Sunday of the month | yes | first lesson and responsory of every Sunday | right, except the homilies of finding 7 |
| VI Sunday prayer | yes | prayer of every Hour | findings 7 and 10 |
| VII homily of the impeded Sunday | yes | homily of every day | finding 7 |
| VIII homily of the feria | yes | all Lent, Ember, Rogation days | finding 8 |
| IX-X responsories in the week, Advent | yes | responsories by weekday | finding 9 |
| XI feasts on their day | yes | calendar model | right |
| XII psalms and form of the Office | yes | psalms, antiphons, versicles of all Hours | findings 1-5, 8, 13, 14 |
| XIII-XX the ranks | yes | Nocturns, Te Deum, responsory at Vespers, Preces, Benedicamus, transfers | right, except findings 15 and 21 |
| XXI our Lady's Saturday | yes | days and form | right |
| XXII-XXVII octaves | yes | days, form, Preces, Te Deum, Memoriae | findings 5, 11, 15 |
| XXVIII which feast is nobler | yes | calendar and Vespers model | finding 6 |
| XXIX-XXX occurrence and transfers | yes | calendar model for 2027 | right, except finding 11 |
| XXXI concurrence at Vespers | yes | model for 398 evenings | findings 6, 11; doubtful 29, 31 |
| XXXII-XXXIII Memoriae, their order | yes | which, order, parts: 936 Memoriae | findings 7, 10, 11, 17-20, 24 |
| XXXIV Dedication | yes | 22-29 Oct 2027 | right |
| XXXV Patrons, local feasts | no | the site has no local calendar | not applicable |
| XXXVI prayers of vigils and feasts | yes | I Vespers against Lauds | right |
| XXXVII vigils | yes | all vigils of 2027 | finding 10 (29 Nov) |
| XXXVIII time of Matins | no | not visible in the pages | - |
| XXXIX Athanasian Creed, Litany | yes | 20 Sundays; whole text of the days | Creed right; finding 16 |
| XL Little Office | no | nothing prescribed | - |
| XLI prostrations | yes | every day and Hour | finding 25 |
| XLII Preces | yes | every day and Hour | right by the letter; doubtful 30. No. 8 (Matins said apart from Lauds) is given on no day |
| XLIII Office of the Dead | yes | 2 Nov 2026 and 2027 | right; the four Anniversaries (4 Feb, 12 July, 5 Sept, 10 Nov) are not mentioned on the site |
| Table I | yes | with XXIX | right |
| Table II | yes | with XXXI | finding 6 |
| Notanda 1-12 | yes | with XXIX-XXXII | finding 11 |
| Modus terminandi | yes | 421 prayers | right, except the small point in 27 |

Also tested:
- Blessings before the lessons and "Tu autem" or "Hæc dicit Dóminus": right.
- Versicle before Lauds by season and feast: right.
- Benedicamus Domino in Paschaltide: right.
- Hymns and chapters by season: right.
- Last strophes: right except finding 12.
- Compline by season (Nunc dimittis antiphon, responsory, hymn): right except findings 2 and 15.

# What was counted

- 420 days, 3,360 Hours.
- Memoriae: 403 Lauds and 398 Vespers against my own model; 936 Memoriae for antiphon, versicle and prayer.
- 421 different prayers; 395 found in the book's machine text with the same ending, the other 26 not found there because of reading errors.
- 220 paragraphs of the general rubrics.
- 44 disputed Memoriae.

# What was not checked

- The words of the texts against the pages (other checkers do this). I compared structure, first words and choices.
- The particular rubrics printed on the day's pages, except where they came up here. Findings 12, 13 and 14 were found that way, so more of this kind are likely.
- The days not built from the 1924 book: 2026-11-08, 11-10, 11-22, 11-27, 11-28, 12-16. Vespers next to them could not be modelled, nor 31 Dec 2027.
- The English.
- Whether the Pretiosa Gospel is the day's: on 283 days the site shows "In princípio" (known question). The Ordo of 1944 always names the Gospel of the day.
- The antiphons of the Sacred Heart's octave: the site has the Office of the supplement of 1948, the Ordo of 1944 still the older one.
- Pages seen only in machine text: findings 3, 7 (some homilies), 9, 18, 20, 23 (two of the dates), 26.
