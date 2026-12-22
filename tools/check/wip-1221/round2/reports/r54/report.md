# r54: corrections of the 1954 Office, second round (worktree /tmp/wt-r54, now on origin/main = v622, 196d15ea)
Each line: finding -> § and page (pdf) -> file and function -> dates. "image" = I saw the page itself on 22 Dec 2026.
Work files: /tmp/r54 (diff tool dl.py, viewer v.py, line cropper wcrop.py, montage mon.py); on the laptop ~/Desktop/overnight/qc1221/r54 (par.py builds the year in 4 minutes, fin.py checks and finishes).

## Method
- The unchanged builder rebuilds v615 letter for letter in Latin, except 26 days: 24 whose rule (rub54 no. 18, eve of an impeded feast) was already in the code but not in the data, 2027-08-26
  (hymn "Iste Conféssor" of a day that is not the day of death, rule of v600) and 2027-01-23 (Benedicámus with double Allelúia: settled below, no. 23).

## Corrections (all year unless dates are named)
1. rub54 17, 18, 19 (Memoriæ of one Common) -> § XXXII.7 (p. [42], pdf 62); lists pp. 42*, 50*, 53*, 59*, 68*, 70*, 76*, 84*, 87*, 100*, 109*, 111* (images); Ordo 1944, 14 Jan., 6 and 20 Oct.
   -> b24/sancti24.py assign_mems, settle_mems, PLURES, plures. The lead's ruling of 17 Dec is withdrawn.
2. part54a A3 (Our Lady at Saturday Vespers) -> p. 398 (pdf 476, image) "in ij Vesperis"; Ordo 1944 -> js/orank.js day().
3. part54a A4 (Our Lady beside a Duplex at II Vespers) -> p. 398, p. 45 (images) -> js/orank.js day().
4. Mutanda et corrigenda (pdf 2129, image, read whole):
   - § XXVI.4, § XXXII.9 and the Psalter's rubrics: Our Lady and the Cross on Sundays within a solemn octave: HELD for D2/D3 (see below).
   - § XXXIX.1: Athanasian Creed: HELD (see below).
   - pp. 9*, 74*, 96*, title of the Homily -> b24/assemble24.py mutanda().
   - p. 50* "Nos solve": was right. Calendar 24 July (S. Christina at Lauds only): was right. § XXXIII.1, titles of Lauds, title p. 193: no place on the site changes.
5. rub54 21 (last responsory begun twice; third responsory of ferias and of the I Nocturn) -> pp. 213, 399, 435 (pdf 291, 477, 513, images) -> b24/finish24.py one_reprise.
6. rub54 24 ("T P. Allelúia" after Sub tuum) -> p. 20 (pdf 98, image) -> b24/sancti24.py bvm_sun.
7. rub54 7 / part54a A6, 2027-01-20 (with it the pass pretiosa54.py itself gives the Gospel of that Homily at Prime: p. 395; Martyrologium 1925, p. 342) -> p. 384 (pdf 462, image), pp. 407-409 (pdf 485-487), § VII.2-4, XXXII.3 -> js/orank.js lostEpi; b24/sancti24.py lost_sunday_mem, dom_homily, feast_office.
8. part54a A7 / part54c A13, 2027-02-01 Vespers, Prosa Invioláta -> p. 1064 (pdf 1140, image) -> b24/sancti24.py prosa_inviolata, slips24.py; English (AI) in en24.json, batch r54.
9. part54a A8, 2027-02-03 (also 06-23, 08-16): verse of the Vespers responsory -> pp. 1193-1194, 1348 (images) -> b24/sancti24.py resp_whole.
10. rub54 13 / part54c A17, 2027-02-12 Hours -> p. 1099 (pdf 1175, image), p. 68* -> b24/sancti24.py hours_common, big_office.
11. rub54 14 / part54c A16, 2027-07-06 Hours -> p. 1407 (pdf 1483, image), p. 38* (image) -> hours_common, octave_office.
12. part54a B13, Pretiosa of the Anniversaries -> p. 22 (pdf 100, image), p. 146* (pdf 2044) -> b24/sancti24.py anniversary; 2027-02-04, 07-12, 09-06 (5 Sept. is a Sunday), 11-10.
13. part54a C17, Lenten Vespers "ante prandium" -> p. 459 (pdf 537, image) -> b24/finish24.py lent_vespers; 10 Feb. - 27 Mar. but Sundays (with Full rubrics).
14. lat54: every word seen on its page line -> b24/fix/reading.json (words, split), MISPRINTS (lumen vitæ, p. 50*).
15. rub54 6 (16 Aug.) -> § XXVIII.1 b and "Festa feriata" (p. [35]) -> js/orank.js feriata.
16. rub54 10, 29 Nov. -> § XXXVII.1 -> js/orank.js. 17. rub54 11 -> § XXIX.9, Notanda 7 -> js/orank.js.

### Second part (22 Dec, 03:10-04:20), with the gate check /tmp/qc/out/gate54/report.md
17a. rub54 2, Compline psalms of the feria -> § XII.6 (p. [23]), p. 1407 (pdf 1483) -> js/orank.js complinePsalms -> 21 Apr., 5, 6, 27 July, 26 Aug.
18. gate54 (1), S. Pius X, 3 Sept.: lost his lesson, the opening of his hymn and his Gospel when 2 Sept. was built before him -> b24/sancti24.py build_day, auto_ok (a feast set up from its label always goes
    through auto_day); built after 2 Sept. and alone: the same file. English of the lesson: AI (en24.json, batch r54); Gospel of the Pretiosa: the live form of pretiosa54.py is kept (merge54.py, HELD).
19. gate54 (2), 26 Aug. Vespers -> p. 75* (pdf 1975, image) -> the rule was in the builder, the day had not been rebuilt.
20. gate54 (3) / rub54 23, title of the Gospel at Matins -> pdf 574, 576, 1585, 308 (images) -> 4 March (the page prints "santi": MISPRINTS, assemble24.py; sancti24.lessons), 6 March (with "Cap. 8"; season24.feria_lessons),
    14 Aug. (tempora24.vigil), 12 Dec. (adventus24.sunday). (rub54 on 1 March "Cap. 1": still to do, D2.)
21. gate54 (4), 29 June R. vj, "— Glória. — Quia cecidérunt caténæ." supplied with a note -> pdf 1443 and 1539 (images) -> sancti24.gloria_sup.
22. gate54 (5), 25 May Compline -> § XXVI n. 2 (pdf 50, image) -> tools/office/allel24.py OPEN emptied.
23. gate54 (7) / rub54 28, 23 Jan. Vespers, SETTLED -> § XXXI n. 3 (pdf 59, image): the major Sunday has whole Vespers against any feast "quod non sit Totum Duplex I aut II classis"; S. Raymund is of the II class, so the
    I Vespers of Septuagesima, whose close p. 431 (pdf 509, image) prints, are not said: plain "Benedicámus Dómino", as live. Ordo 1944, 5 Feb., has the double Allelúia where the Vespers are of the Sunday. The ruling of 18 Dec.
    in rulings24.json is replaced; sancti24.finish.
24. gate54 (8), the English -> new tool b24/merge54.py: LIVE NEW OUT. A row whose Latin is unchanged is kept as live, byte for byte; in a changed row each unchanged Latin line keeps the live English. assemble24.english() was already in fixed order
    (own former file, en24, orig/ sorted); what varied was the order of the slips in a citation (Te Deum): sorted now.
25. gate54 (a) 2, the figure 11 read as Roman II ("Homil. II", "cap. II", English "Homily 2"), and 1 read as I, in the sources of the Homilies -> 27 places seen on the images -> finish24.figures. Not at Prime (the Pretiosa is another helper's).
26. A line the reader had dropped, found by a new comparison of every Latin line with the second machine reading of its pages (/tmp/r54/skip.py): 25 Apr., Lectio j, "et quartum ánimal símile áquilæ volánti. Et" (pdf 1319, image)
    -> fix/reading.json. No other dropped line of three words or more was found in the 380 days.
27. 20 Jan., Lectio ix "criminabántur" (pdf 487, image; the reader: "criminbántur") -> fix/reading.json. 25 Sept. "innúmera totíus" (pdf 1703) -> fix/reading.json.
28. 16 Aug. Vespers, Memoria of S. Hyacinth: versicle "Ora pro nobis beáte Hyacínthe", not the verse of the responsory (pdf 1596) -> sancti24.auto_mem_own.

### Third part (22 Dec, 04:20 and 07:45-), on the base v619
29. Posture report, for the builders, 2: Terce "Quia peccávi tibi Sana." -> p. 77 (pdf 155, image: "R. Sana ánimam meam, * Quia peccávi tibi Sana. V. Ego dixi: Dómine miserére mei. Quia. Glória. Sana."): the last word is the cue of the
    beginning, not part of the answer -> b24/fix/reading.json (split) -> 26 Jan., 16, 17, 21, 23 June, 8 July, 14, 26 Aug., 7, 13 Sept., 12, 20 Oct., 10 Nov.
30. Posture report 15: Preces of Terce, Sext, None: the cue "Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. Et ne nos." (pp. 77-84, pdf 155-162) is written out as Lauds print it (p. 71, pdf 149) -> b24/finish24.py
    -> the ferias with Preces (72 Hours, 29 days).
31. Headings of 12 Memoriae that stood in Latin in the English column (S. Hyacinth, the octaves of the Trinity, of Corpus Christi, of S. John, etc.): English filed in en24.json (batch r54, AI); finish24.py; merge54.py
    -> 27 Apr., 24, 25, 28, 30 May, 4, 25, 26, 28, 30 June, 27 July, 16 Aug., 2, 3 Sept., 9, 10 Oct. (Latin unchanged).
Posture report 3 = no. 9 above; 16 = no. 20; 4, 5, 6, 10 fall in March, April and November (D2/D3).

### Found while checking, not built (no doubt about the text; they touch every day or belong to another)
- The titles "Canticum Zachariæ. Luc. I" and "Canticum B. Mariæ V. Lucæ I" (every Lauds and Vespers) print the figure 1, not a Roman I (pdf 150, 122, images). The English already says "Luke 1". One more case of no. 25; for D2, because it changes all 380 days.
- 24 Dec. Prime, Pretiosa: "Secúndum Matthæum. Cap. I" (figure 1 as above): of the Pretiosa helper.
- Citation notes with a page number not read, "pp. 1088-None (pdf 1164-1165)" (45 notes, live too): assemble24's page numbers; D2.

## Delivery 1: files and checks (22 Dec)
- Final day files: /tmp/wt-r54/data/office (200 days differ from origin/main v622, 196d15ea), the same 200 files in /tmp/qc/out/r54/D1/data/office; dates in D1/dates.txt; every place in d1_table.tsv (424 lines); tools and js: D1/tools_js.patch and D1/merge54.py.
- Made with: dry days -> finish24.py -> after.sh 1954 (posture.py, pretiosa54.py, martyr54.py of v622) -> en_in.py -> merge54.py against the day files of v622 -> after.sh and en_in.py again; a further run changes nothing.
- Line diff against origin/main (v619, and again v622): 507 places on 193 days in the Latin (424 lines of the table), each one of the numbers above; 26 headings in the English; no other English under an unchanged Latin line; no new line without English (239 -> 238 places).
- check54.py (unchanged) on all 380 built days: no error but EN-LATIN (69, false alarms: "Canticum B. Mariæ V. Lucæ I" and the like, put right by finish24.py) and PAGE-CITE on 24 Dec. 2026 and 2027 Compline (Antiphonarium p. 98, refuted by gate54).
  Warnings: NOCT-GLORIA 7 (the finished text has the Glória; 2 Nov. has none), DOUBLED-WORD 2 ("Heu heu heu", as printed), PSALM-LABEL 73, PRETIOSA-GOSPEL 235 (the Pretiosa helper's).
- orank_rules54.js (unchanged): total failures 0.
- qc_office.py 1954 against origin/main: new are only 4 x "a psalm without its antiphon" and 4 x "without Glória Patri": Psalm 129 at the Pretiosa of the four Anniversaries, which the book orders "cum versu Réquiem ætérnam" (p. 21, pdf 99, image).
- Two builds of all 380 days (384 files with the evening pieces): the second with builders, dates, glob and listdir in shuffled order and other hash seeds: byte for byte the same. The first is the year built on the Mac with 18 days rebuilt here after the last
  changes of the code. After the second build only en24.json, finish24.py and merge54.py changed (English headings); four days built again with them give the same final files. The Mac did not answer today; its own second build (outH) could not be read.
- office_page.py, 1954, all 200 changed days, 8 Hours, two widths (3200 pages): 0 problems. That was with the Martyrology and Pretiosa of v619-v620; on the final data (v622) again the 37 days of 14 Jan.-28 Feb., 16 Aug., 3 Sept., 24 Dec. 2027: 0 problems.
- Seen again beside the page today: 20 Jan. Lectiones viij, ix (pdf 486-487), Prosa (pdf 1140), lists of the Memoriae (pdf 1976, 1984, 1987, 2000), Vespers responsory of 3 Feb. (pdf 1272), rubric of p. 459 (pdf 537), Psalm 129 (pdf 99). The other places were seen when they were built
  (each number above names its page). NOT seen one by one: the 72 Preces and the 40 rubrics "ante prandium", which are one text each.

## Held for D2/D3, ready
- /tmp/qc/out/r54/orank_mutanda_D2.patch: the Mutanda (pdf 2129) in the engine: the Memoriae of the Cross and of Our Lady on Sundays within a solemn octave (17 Apr. Vespers, 18 Apr., 4 July Lauds, 7 Nov. Lauds) and the Athanasian Creed (4 July, 7 Nov.).
  With it orank_rules54.js gives 3 failures, because the checker quotes the text before its correction: rule CROSS (§ XXXII.10) must except only the privileged octaves and those of Our Lady; rule ATHAN (§ XXXIX.1) must read "et in fine diei Octavæ
  Solemnis" (only the octave DAY, order 2, not a day within: order 9). Not mine to change.
- Built and tested in a copy (/tmp/r54/W0): rub54 1, 5, 22; part54a B9, B10, B11; part54c A12.

## Doubtful, left as they are
- rub54 21 for 14 and 21 March: p. 515 has the whole responsory once in place of the Glória Patri, and p. 435 has it again in place of the Te Deum; the site says both.
- rubricae_generales_1924.md and the Library page still print the rubrics without the Mutanda (not my files).
- questions.json was not rewritten (it still holds the old question of 23 Jan.).

- Not yet built, for D2: Joseph's answer on the octave day of the Ascension, 13 May (RULINGS.md l. 154: Sunday Homily as Lectiones j-ij, Pretiosa John 15): the day still reads the Acts.

## For Joseph
- Preces on Ash Wednesday and Monday to Wednesday of Holy Week when a Duplex is commemorated. The ending of the Holy Name collect.

## Delivery 2, under way (22 Dec, 10:00-): what is built, in the order of the work
32. rub54 1, 5, 22; part54a B9-B12, B14; part54c A10, A12, B2 (from the copy W0): Little Hours of the feria 24 May, 25 Sept., 11 Nov.; Vespers of 12 May, 10 June; R. ix of 17, 20 March; Compline and Invitatory of Passiontide; Easter-week Compline; Litany of the Saints; first Lauds antiphon at II Vespers 8 March, 13 Nov. (pages in the comments of the code).
33. rub54 3, 4; part54c A3, A5, A6: II Vespers -> § XII.4, 6; pp. 1804, 1807, 980 (pdf 1880, 1883, 1054, images) -> sancti24.py vesp_of -> 30 Sept., 22, 23 Nov., 3, 6 Dec.
34. part54c A15: Memoria with the feast's own Magnificat antiphon -> § XXXII.7; pp. 975, 995 (pdf 1049, 1069, images) -> sancti24.auto_mem -> 5, 12 Dec.
35. part54c A14: I Vespers of S. James -> p. 1448 (pdf 1524, image) -> sancti24.big_fp -> 24 July.
36. part54c A2: Homily of S. Cecilia -> p. 1803 (pdf 1879) -> sancti24.homily_ref -> 22 Nov.
37. rub54 7: the Homily of an impeded Sunday on a day of its week, with the RR. of the III Nocturn, R. ix the Historia's own -> § VII.1-4; Ordo 1944, 9 Aug., 30 Oct., 14 Nov. -> tempora24.displaced_homily, js/orank.js resumed -> 28 July, 18, 26 Aug., 7, 12 Oct., 3 Nov.
    (js/mrank.js, NOT_VACANT, has 3 Nov. by a slip of the reading: B. Simon's Homily is the Common's, p. 1752, pdf 1828, image; the Mass engine therefore still puts the Sunday Mass "in choir" on 4 Nov.: take 1103 out of that list; not my file.)
38. rub54 7 (end), 9; part54c A11: R. ix -> p. 749 (pdf 829), p. 836 (pdf 916), p. 858 (pdf 938), images: "Hoc R. ix. ... semel lecto, loco illius in sequentibus Dominicis dicatur" -> tempora24.historia_read -> 13 June "Factum est"; 17 Oct., 7 Nov. "Honor, virtus".
39. rub54 8; part54c A18: Ember Saturday 18 Sept. -> § VIII.1, XII.5; Ordo 1944, 23 Sept. -> sancti24.feast_office.
40. part54c A4, A7, A8, A9 and two not found before (S. Lucy, 13 Dec.; S. Albert, 15 Nov.): I Nocturn -> p. 961 (pdf 1035), § XII.5, pp. 1356, 1805, 1788, 995 (images) -> sancti24.n1_scripture -> 9, 26 June, 15, 23 Nov., 3, 13 Dec. (9 June judged on p. 961: "Omnia de Communi" does not take the Scripture away in the feasts of three lessons either.)
41. rub54 20: 31 Oct. Vespers, Memoria of All Saints that begins -> p. 1731 (pdf 1807, image) -> sancti24.oct_mem.
42. rub54 10: 15 Dec. Lauds "Festína" -> pp. 234-235 (pdf 312-313, image), § VI n. 3; 22 Dec. Lauds "Ponent Dómino" -> p. 247 (pdf 325, image) -> adventus24.mem_feria, advent24.py.
43. part54c: Our Lady of Sorrows -> pp. 1599, 1609, 1610 (pdf 1675, 1685, 1686, images) -> sancti24.dolores -> 14, 15 Sept. (Compline; hymns of the Little Hours with "Pii Maríæ sérvuli / Sit summa Christo"; Prime V. "Qui passus es coram Vírgine María").
44. rub54 23: 1 March lesson vij "Cap. 4" -> p. 492 (pdf 570, image) -> season24.lent_week. Found with it: 6 Aug. lesson vij, the initial read twice ("I. In illo témpore") -> p. 1488 (pdf 1564, image) -> sancti24.page.
45. rub54 27c, part54c C1: 18 Aug. Lauds, Veneránda nobis as a middle Memoria with the short ending -> p. 1517 (pdf 1593, image) -> finish24.
(17 Sept., lesson vij: the page itself prints "Cap. 15", pdf 1690, image; the passage is Matth. 16. Left as printed.)
46. part54c B1: 24 June Lauds, the canticle begins "Quia visitávit, et fecit redemptiónem plebis suæ" -> p. 1354 (pdf 1430, image) -> psalter24.quia_visitavit (new part 66.a1cc8e6d40 in data/office/psalter/66.json), sancti24.finish.
47. part54c B4: 7, 9 Aug. Lauds, Memoria of the octave of S. Dominic, V. "Justus ut palma" -> p. 1477 (pdf 1553, image) -> sancti24.oct_mem.
48. part54c B5: 23 May II Vespers, Memoria of the Translation of S. Dominic without Alleluia -> p. 1304 (pdf 1382, image) -> sancti24.auto_mem_own.
49. part54c B6: 25, 26 Apr. Vespers, V. "Oráte pro nobis beáti Domínice et Gregóri" -> p. 1243 (pdf 1321, image); both Vespers by the Antiphonarium 1933 p. 777 (pdf 784, image) -> paschal24.mem_feast.
50. part54c C2: 14 Sept. Vespers, the book's misprint "in et triumphávit" -> Antiphonarium 1933 pp. 933-934 (image) "in te" -> sancti24.finish.
51. rev54 1, 6: Iste Conféssor on a day not the natalis -> p. 75* (pdf 1975); Martyrology 1925 pp. 204, 310 (pdf 119, 172, images); Brev. 1924 p. 1286 (pdf 1364, image: B. Albert "Nonis Maii") -> natalis24.json, sancti24.natalis_day -> 16 Aug., 2-3 Dec., 11 May. Settled as natalis: 26, 28 Apr., 14 May, 30 Sept., 11, 15 Nov., 6, 31 Dec.
52. rev54 5: Te Deum "Et laudámus nomen tuum" -> pdf 86 (image) -> fix/reading.json -> every Te Deum.
53. posture, For the builders 4: Lauds of 25, 26 March, "Deinde duo Fratres ... Dómine miserére. ... Christus Dóminus" after the third Christe eléison (lost as a repeated rubric) -> pp. 552, 574 (pdf 630, 652, images); Cærem. n. 1432 -> finish24.
54. posture 5: 2 Nov. Matins, R. ix Líbera me, after V. j and V. iij "Quando cæli, usque ad Dum véneris, exclusive" -> pdf 1824, 2058 (images) -> finish24.
55. posture 6: 28 Nov. Matins, R. j Aspíciens begun again after the Glória Patri -> p. 210 (pdf 288, image: "Finita resumptione post Glória Patri, R. Aspíciens reincipiatur usque ad V. j Quique terrígenæ exclusive") -> finish24.
56. posture 10: Martyrology, the Annunciation (1954: kept Tuesday 6 April 2027) announced on 5 April, not 4 April -> Cæremoniale n. 1633, p. 481 (image) -> martyr54.py.
57. The canticle titles "Luc. 1", "Lucæ 1" (figure 1, not Roman I) -> pp. 72, 44 (pdf 150, 122, images) -> finish24.figures -> Lauds and Vespers of every day.
58. Citations "pp. 1088-None" (45 notes): the second page number from the running heads on both sides -> sancti24.page_between.
59. rev54 4: 10 Feb. (Ash Wednesday) Vespers: the Memoria of the Feria before S. Scholastica -> § XXXIII n. 2, p. [43] (pdf 63, image): "in Vesperis semper fit prima Memoria de Officio concomitanti, cujusvis ritus et dignitatis"; the Office of the day was the Feria -> js/orank.js. No other day of 2026-2027 changes.
60. rub54 29: 8 June Vespers, the psalms and antiphon of the Sacred Heart to the Chapter -> § XII n. 3 (p. [22]); Ordo 1944, 19 and 21 June: "Vesp. (Ps. et ant. de SS. Corde) a cap. seq." -> sancti24.vesp_of.
61. gate54 / coordinator: the Office of the Dead on the four Anniversaries (4 Feb., 12 July, 6 Sept., 10 Nov.) as a section of its own, h['Defunctorum'] -> pp. 146*-164* (pdf 2044-2062, every page read on its image) -> souls24.anniversary_office; finish24. Three prayers (p. 150*: "In omni Anniversario" Deus indulgentiárum, Deus véniæ, Fidélium); R. ix with three verses (p. 160*); no rite named on the page ("ritu Duplici" only for All Souls, p. 1744; Cærem. n. 1998: "ut in Festo Simplici").
62. Reading errors in the newly appearing texts, each seen on its page: "ádditum est" (pdf 980), "Et réliqua" (493), "Aspícite" (955), "Oránte sancto Cleménte" (1883), "decem míllium" (992), "cogitatiónes" (2057), "succúrre" (2054), "consórtium" (2048) -> fix/reading.json, slips24.py. All new Latin was also compared by program with the second reading of its page (newtext.py).
63. 18 Aug.: the Pretiosa's Gospel follows the Homily (Luke 17, the ten lepers): the Breviary begins "Cum iret Jesus" (p. 898, pdf 978), the Martyrology "Dum iret Jesus" (p. 356): the words that mark it shortened -> mart25/evangelia1925.json tr11.
64. Gate note on Compline (156 days): the Antiphonary of 1933, p. 89 (pdf 93), was cited in the form of a page of the Breviary -> allel24.py; the like p. 98 (24 Dec.) -> proper24.py. The page number itself was right (image).

# DELIVERY 2, PART 1: 1 March to 31 May 2027 (handed back first; folder /tmp/qc/out/r54/D2p1, table d2_table.tsv)
Base: main f4e70f98 (v624). The days before 1 March carry only the two words of the whole year (52, 57), the citation of the Compline note (64) and, on 10 February, the order of the Memoriae (59).

## The Preces when a Duplex is commemorated: the texts, nothing built (rev54 no. 4; the coordinator decides, or Joseph)
Against the Preces:
- § XLII n. 5, p. [48] (pdf 68, image): "Item omnes Preces cessant in Feriis, in quibus fieri debet Memoria Totius Duplicis communis vel Duplicis. Quando vero facta fuerit Memoria Festi Semiduplicis, Simplicis vel trium Lectionum, dicuntur Preces ad Primam et Completorium tantum."
- § XLI n. 1 (same pages): the Prostrations also "Intermittuntur ... quando in Officio facta fuerit Memoria Festi trium Lectionum et supra".
For the Preces, the particular places:
- Ash Wednesday, Lauds, p. 457 (pdf 535, image): "Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. secreto. Et ne nos ..." is printed in the day itself; p. 458 (pdf 536, image): Prime "Capitulum Pacem, Preces et Oratio Dómine Deus omnípotens", Terce, Sext, None "Kyrie eléison, et reliqua ut in Laudibus"; then "¶ Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria, non omittantur Preces (sc. Kyrie eléison ...) ad Nonam, etiam in Sabbato et in Vigilia festi novem Lectionum."
- Ordo 1944, 23 Feb. (Ash Wednesday, S. Peter Damian, Duplex, commemorated): "(Preces et Prostr. ad omnes Horas)"; 3 and 4 Apr. (Monday and Tuesday of Holy Week; S. Isidore, Duplex, impeded, commemorated on 4 Apr.): "(Preces et Prostr. ad omnes Horas)"; 5 Apr. (Wednesday): "(Preces et Prostr. usque ad Nonam incl.)".
In 2027 four days are concerned; the site follows § XLII n. 5 as before: 10 February (Memoria of S. Scholastica) and 24 March (S. Gabriel) have no Preces at any Hour; 22 March (B. Isnard) and 23 March (B. Sibyllina) have them at Prime and Compline only. By the particular places they would stand at every Hour on 10 Feb., 22 and 23 March, and to None inclusive on 24 March.

## Left as they are, for this part
- The Mutanda for the Memoria of the Cross and of Our Lady and for the Athanasian Creed (pdf 2129): built, switched off: js/orank.js, `MUTANDA_ON = false`. Switched on it changes 17 Apr. (Vespers), 18 Apr., 4 July, 7 Nov. The checker's rules must first read: CROSS (§ XXXII.10): except only the privileged octaves and those of Our Lady; ATHAN (§ XXXIX.1): "et in fine diei Octavæ Solemnis", i.e. only the octave DAY (order 2), not a day within (order 9).
- part54a C16, the Memoria of the Cross on 3-4 Apr.: not settled by the book.
- Joseph's answer of 13 May (RULINGS.md l. 154) is about the 1909 Office; in 1954 the Sunday after the Ascension stands on 9 May.

## Gate of part 1
- Built twice as a whole year: once in order, once with builders, dates and hash seeds shuffled: 383 of 384 files the same; one note of 13 Sept. depended on the order (tempora24.py now loads proper24 itself). The 92 days of March to May built a third time here with the last state of the tools: byte for byte the same.
- check54.py on the 380 built days: EN-LATIN only (69, false: the words are the same in both languages). PAGE-CITE is gone (the Compline note, allel24.py). orank_rules54.js: total failures 0 (Mutanda switch off).
- Finishing passes run once more on the result: nothing changes. Finished with the last tools again: the same files.
- Line diff of every day against main f4e70f98: every changed line is in d2_table.tsv, no line without its finding; English and citations compared too (three lines of the table).
- qc_office.py 1954: new only Psalm 69 of the Litany "without its antiphon" (4 days; the book has none, pdf 2070). It showed one fault of ours, now corrected: on 28-30 March the English of "℟. Quia Dóminus regnávit" still had ℣. (merge54.py, function signs).
- office_page.py, 8 Hours, two widths: 0 problems on all days with a correction of their own from 10 Feb. to 24 May, and on nine days that have only the words (42 dates in all).
- Not done: the other 163 days, which carry only "laudámus", "Luc. 1" and the citation, were not opened one by one in the browser.
- The laptop left the bridge at about 11:27: two further builds of the whole year (outM, outN, for part 2) had just been started there with go.sh; they end by themselves after some minutes, but I could not look at them again. Nothing in part 1 rests on them.
- State of the work: /tmp/wt-r54, local commit 37d53826 (never pushed) = tools of both parts, data of part 1. For part 2 the year is built and finished (/tmp/r54/MF8), still to do: the build with the last tools for June to December, the section of the Dead without the choir notes (strip_def.py), qc_office, table, browser.
- js/orank.js against main, every day 17 Dec. 2026 to 31 Dec. 2027: different only on 10 Feb. (order of the Memoriae), 12 May, 2 and 10 June (Vespers from the Chapter), 3 and 4 Nov. (the Homily of the impeded Sunday). It goes with part 1; for 10 June and 3 Nov. the engine is then ahead of the day files until part 2.

## After the review (rev54b), corrected in the tools and in D2p1, 22 Dec. 2026, each seen on its page image
66. rev54b 1: "vegetávit ejus" without a stop -> p. 75* (pdf 1975), both forms of the hymn -> paschal24.C9.hy -> 11 May; the same stop stood also on 26, 28 April, 14 May (Matins), 27 April, 14 May (Vespers), taken from the 1909 Paschal Common: tools/b09/fix/commune1909_eyepass.json and communes1909.json still have it (1909 Office, not mine).
67. rev54b 2: the Litany, 25 April, 3-5 May: its rubric always shows; the Litany, psalm, versicles and prayers carry the flag a (alone), so that in choir only the rubric stands; "etiam si hoc Festum transferatur in aliam diem" added, Latin and English -> p. 1242 (pdf 1320): "Litaniæ in Choro dicendæ sunt ante Missam conventualem" -> finish24.litany_alone, sancti24.litany. Psalm 69 is written out there, since a reference cannot carry a flag. Seen in the browser in the four states (choir or alone, basic or full).
68. rev54b 3: "pro tuo cœtu páuperum" -> p. 1305 (pdf 1383); p. 1475 (pdf 1551) itself prints "cœtum" -> sancti24.finish -> 24 May, 25 Sept. (part 2).
69. rev54b 4, 5: one Allelúia -> p. 1260 (pdf 1338) "Vita fuit, allelúia, Psalmus", p. 671 (pdf 749) "pérmanet, allelúia: V." -> paschal24.alst (al1, al_ant, al_R) -> 3 May Lauds and Prime; 13 May R. ij.
70. rev54b 6: "Deinde, absque Dóminus vobíscum, et absque Orémus, dicatur" after Psalm 50 -> pp. 553, 574, 576, 589, 590 (pdf 631, 652, 654, 667, 668) -> season24.walk -> 25 March Lauds; 26 March Lauds to Compline; 27 March Lauds to None: 13 places. On 26 March at Vespers the book prints it in one paragraph with the rubric before; it is divided there.
71. rev54b 7: "Non subjungatur Fidélium ..." a rubric -> p. 591 (pdf 669) -> season24.RUBRX -> 27 March Vespers.
R. ix on 14 and 21 March, what the page has: p. 515 (pdf 593) "... — Ut enárrem. R. In próximo est." and p. 527 (pdf 605) "— Sed tu. R. Circumdedérunt me viri mendáces.": the responsory begun again ONCE, in the same form as R. iij and vj of these Sundays (pp. 525, 526, pdf 603, 604), that is, in place of the Glória Patri (p. 510, pdf 588). On the Sundays of Lent before them the page has both, "— Glória. — Erue me. R. Orávit Jacob." (p. 479, pdf 557; the same p. 491, pdf 569): there the last R. is what replaces the Te Deum. The second repetition on 14 and 21 March (in all three times) is not printed in its place; it rests on p. 435 (pdf 513): "Non dicatur Te Deum, usque ad Pascha ...: sed ix. Responsorium repetatur usque ad V. exclusive." So the page leaves it open whether one repetition serves for both. Left as it is; for the coordinator or Joseph.
Checks: check54 on the 15 rebuilt days: only EN-LATIN; line diff against the first D2p1: these lines and no others; 14 day files changed: 2027-03-25, 03-26, 03-27, 04-25, 04-26, 04-27, 04-28, 05-03, 05-04, 05-05, 05-11, 05-13, 05-14, 05-24. tools_js.patch of D2p1 renewed; js/orank.js in it is unchanged (the Preces of no. 65 come with part 2). office_page.py on the 14 days, 8 Hours, two widths: 0 problems.

# DELIVERY 2, PART 2: 1 June to 31 December 2027, the four Anniversaries, the Preces of the major ferias (folder /tmp/qc/out/r54/D2p2, table d2p2_table.tsv)
Base of the diff: main f4e70f98 with part 1 laid over it (D2p1 as handed back).
65. rev54 4, decided by the coordinator, 22 Dec. 2026: the Preces on Ash Wednesday and Monday to Wednesday of Holy Week also when a Duplex (or another feast) is commemorated -> p. 457 (pdf 535), p. 458 (pdf 536): "Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria, non omittantur Preces ... ad Nonam", p. 536 (pdf 614), Vespers of the Wednesday: "Non dicantur Preces." (all three images seen); Ordo 1944, 23 Feb., 3, 4, 5 Apr. -> js/orank.js preces(); assemble24.Day.preces_major (writes the reason into questions.json), season24.py, sancti24.py (Ash Wednesday: "Kyrie eléison, et reliqua ut in Laudibus", p. 458, written out as at Lauds) -> 10 Feb.: Lauds, Prime, Terce, Sext, None (Vespers and Compline are of the Apparition, 11 Feb., so none there: "cum de Feria agitur", § XLII n. 1); 22, 23 March: every Hour; 24 March: Lauds to None. The prostrations follow of themselves (posture.py: an Hour with the Kyrie is prostrate; Matins and Prime as Lauds; none at Vespers and Compline of the Wednesday, Cærem. nn. 1424-1425).
   The rule in the engine holds for every year; other days it changes: 14 Feb. and 27 March 2024, 14, 16 Apr. 2025, 1 Apr. 2026, and so on; on the Wednesday without any Memoria (16 Apr. 2025, 12 Apr. 2028) Vespers and Compline now have none (before, wrongly, they had).
72. Mutanda et corrigenda, pdf 2129 (image; read by the lead too, 22 Dec. 2026): "In Rubricis de Memoria B. Mariæ V. et S. Crucis, Dominicis diebus ad utrasque Vesperas et Laudes facienda, deleas verba: exceptis Dominicis infra Octavas Solemnes"; "§ XXXII - n. 9 ... deleas verba Solemnis et"; "§ XXXIX - n. 1, linea 2, legatur: et in Dominicis post Octavas Epiphaniæ et Trinitatis; et in fine diei Octavæ Solemnis pro Octavæ Solemnis" -> js/orank.js, MUTANDA_ON = true -> 17 April Vespers (the Cross), 18 April Lauds and Vespers (the Cross, Our Lady), 4 July and 7 Nov. Lauds (Our Lady) and Prime (the Athanasian Creed, pp. 28-30). At the Vespers of Saturday 17 April no Memoria of Our Lady: Ordo 1944 has none on the Saturdays (19, 26 Feb., 2 Sept., 16 Dec.). On 4 July and 7 Nov. none at Vespers, because of S. Antony Zaccaria and the octave day of All Saints (p. 398, pdf 476). orank_rules54.js as corrected by the lead: total failures 0.
73. en_fix.json taken from main (1fb549fc) for the finishing passes.
65 (added). More of the book for the Preces: Monday of Holy Week, whose order serves to None of the Wednesday (p. 532), prints "Kyrie eléison ... Pater noster ... Sed líbera" at Lauds, orders at Prime "Deinde dicantur Preces et Oratio Dómine Deus omnípotens" and at Terce, Sext, None "Antiphonæ, Capitula, R. R., V. V. et Preces quæ Feria II in Psalterio" (p. 531, pdf 609, image): so the page itself has them in the days of Holy Week.
74. Found while reading these days: the rubric of the Preces at Vespers was cut in two, its second half after the Preces: "... in Feriis secundis, tertiis, quartis, | quintis et sextis de Feria agitur Officium ..." -> p. 90 (pdf 168, image: foot of one column, head of the other) -> finish24 -> 26 Feb., 15, 22, 23 March, 15, 16 June, 13 Aug., Vespers.
75. "Orémus" twice before the prayer -> pp. 534, 536 (pdf 612, 614): "Orémus     Oratio" is one heading -> sancti24.oratio_add -> 23 March Vespers, 24 March Lauds, Terce, Sext, None.

## Part 2, first portion: June to August 2027, with 10, 26 February, 15, 22-24 March, 17, 18 April (folder /tmp/qc/out/r54/D2p2a, table d2p2_table.tsv; base: main d8be0e71, v629)
100 day files. 12 July is without the section of the Dead: the four Anniversaries come with the second portion, since the page (js/office.js) and posture.py must know the section first.
Gate:
- Built twice: the year in order (Mac, build K; the days changed since built again here), and here with builders, dates, glob, listdir and hash seeds shuffled (BN): the same, byte for byte, but for English lines filed between the two builds; finished from either, the same files.
- check54.py on every built day: EN-LATIN only. orank_rules54.js (the lead's): total failures 0. A second run of the finishing passes changes nothing.
- Line diff against main: every changed line is in the table with its finding. No new line without English.
- qc_office.py 1954: the same counts as main.
- office_page.py, 8 Hours, two widths, 0 problems: 10, 26 Feb.; 15, 22, 23, 24 March; 17, 18 April; 2, 8, 9, 10, 13, 15, 16, 24, 26 June; 4, 12, 15, 24, 28 July; 6, 7, 9, 13, 15, 16, 18, 26 August.
- NOT opened in the browser: every other day of June, July and August (70 days). They carry only "laudámus", "Luc. 1" and the corrected citations.
- 1 and 2 January 2027 (Matins, "The latchet of whose shoe I am not worthy to loose") change by the new en_fix.json of main when after.sh runs: not in this delivery.

## Part 2, second portion: September to December 2027 and the four Anniversaries (folder /tmp/qc/out/r54/D2p2b; the table of both portions: d2p2_table.tsv; same tools as the first portion)
124 day files: 1 Sept. to 31 Dec. 2027, and 4 Feb. and 12 July with the Office of the Dead (h['Defunctorum'], also on 6 Sept. and 10 Nov.).
Gate: as for the first portion (one build in order, one shuffled, the same; check54 only EN-LATIN; orank_rules54 0 failures; line diff: every change in the table; a second finishing run changes nothing but the section of the Dead, see below).
- 3 Dec., S. Francis Xavier (rev54 no. 6): "Iste Conféssor Dómini sacrátus / Sóbrius, castus fuit et quiétus" at Matins and at the Vespers of 2 and 3 Dec.: done (no. 51), because the Martyrology says of him "qui prídie hujus diéi quiévit in pace".
- qc_office.py 1954, new against main, all from one of two causes. The section of the Dead, which the checker does not know: psalms without Glória Patri, Psalm 145 and 129 without antiphon, rubrics always shown, "ut supra" in a rubric, the three prayers with one ending. And lessons that now stand on two days running and had no English before: "English in preparation" 6 lines more (Habacuc 1 on 23 Nov., Isaiah 6 on 3 Dec., Isaiah 33 on 13 Dec.).
What the coordinator must add before the section shows:
- js/office.js: HOURS (l. 9) has the eight Hours; the section needs ['Defunctorum', 'Officium Defunctorum', 'Office of the Dead'], offered only when day.h.Defunctorum exists (the row of Hours l. 1009, the title l. 956, the next Hour l. 981, the step l. 1056, the address l. 1081). Tried in a copy with that line added: all four days, two widths, 292 verses, nothing blank, no page error, no English missing.
- posture.py puts its general choir notes into the section (e.g. n. 661, one friar for the responsory, against n. 1978 for the Anniversaries). In the delivered files they are taken out (/tmp/r54/strip_def.py); every later run of after.sh puts them back until posture.py passes over the key 'Defunctorum'.
- qc_office.py: pass over the same key.
- js/mrank.js NOT_VACANT has 3 Nov. (1103) by a slip; see no. 37.
Not built, left: the six past days of 2026 that still show the older text (8, 10, 22, 27, 28 Nov., 16 Dec.).
office_page.py, 8 Hours, two widths, 0 problems: 4 Feb.; 6, 14, 15, 18, 25, 30 Sept.; 7, 12, 17, 31 Oct.; 2, 3, 7, 10, 11, 13, 15, 22, 23, 28 Nov.; 2, 3, 5, 6, 8, 12, 13, 15, 22, 24 Dec. (31 days, all with a correction of their own among them).
NOT opened in the browser: the other days of September to December. They carry only "laudámus", "Luc. 1", "Lucæ 1" and corrected citations.

## After Joseph's word of 22 Dec. ("Do not leave anything out at all") and the review of D2p2b
76. rev54b, D2p2b A 1-3 and C, all on the page images: "Peccávi" (p. 153*, pdf 2051), "cujúsvis" (p. 159*, pdf 2057) -> fix/reading.json -> the four Anniversaries; 3 Dec. lesson iij ends "Convertímini ad me, et salvi erítis. R. Deo grátias." without "Tu autem" (p. 218, pdf 296, which alone has this accent) -> sancti24.lesson_text; 6 Aug. "Assúmpsit" (misprint of p. 1490, pdf 1566; right on p. 1478, pdf 1554) -> sancti24.finish.
77. rev54b, B: "Iste Conféssor", p. 75* (pdf 1975): "et non sit natalis ipsius". Settled by the Saint's own lesson in the Breviary where the Martyrology of 1925 names him without "natális". 18 Sept. (B. John Massias, died 16 Sept.), 5 Nov. (B. Martin de Porres, died 3 Nov.). By the same measure I went through every Confessor of the year whose lessons name a day: also 25 Feb. (B. Constantius, 24 Feb.), 6 March (B. Jordan of Pisa, 19 Aug.), 3 July (S. Leo II, buried 28 June), 13 July (B. James of Voragine, 15 July), 24 July (B. Augustine of Biella, 22 July), 28 July (B. Antony ab Ecclesia, day of his translation). Left: 26 May, S. Philip Neri (died after midnight), 12 June (the Martyrology says "natális"), 1 Dec. (the same). Lessons that give the date in other words than Kalends, Nones and Ides were not searched. -> natalis24.json -> also the Vespers of 5 March, 23 July, 17 Sept.
78. The Office of the Dead, whole now: "Iste ℣. dicatur in fine singulorum Psalmorum et Canticorum ..." (p. 147*), "Immediate sequitur" (pp. 148*, 163*), "Orationes vero hoc ordine dicantur" with every prayer of pp. 149*-151* in the order of the page (for a Bishop or Priest, a man, a woman, the Anniversary, "Si simul eveniant Obitus et Anniversarium", the dead Brethren, our parents), "Orationes dicantur ut in Vesperis" (p. 164*), the titles as printed ("Canticum Ezechiæ Regis / Isaiæ 38"). What belongs to another occasion than the Anniversary shows with the Full rubrics only -> souls24.py.
79. Rubrics of the page that were left out on days changed in this delivery: 10 Feb. Lauds, None, Vespers (pp. 457-459); 22 March Compline (p. 532); 24 March Vespers "Non dicantur Preces.", "Non fiat aliqua Memoria." (p. 536); 25 April, the Litany (p. 1242, all three rubrics); 2 May Vespers "Triduo sequenti ...", "Feriæ Rogationum ..." (p. 651); 3-5 May: the altered "Hoc triduo ..." is gone, the book's own rubric of p. 169* stands in its place and always shows. (check54 says PRECES-NONA on 10 Feb.: false, it takes the words "non omittantur Preces" of the rubric for an omission.)
80. English that left out something or was weaker than the Latin: tools/office/b24/en54_lines.json, applied by merge54.py by the exact Latin line: 13 lines (the Office of the Dead and 2 Nov.; 27, 28 Feb., 27 April, 16 Nov.) and six places in long lines (14 Feb. None "Vade Satana"; 27 April, 2 May, 13 Dec. "lupanar"; 29 Aug. "indignatio tua"; 22 Oct. "excommunicari").
Still open, found in this search:
- Rubrics that stand on no day: rubrics_not_given.tsv, about 410 with "¶" and some 430 shorter directions (machine text). They tell which text to take; the site shows the text taken.
- Martyrology, 3 July: a typed slip (S. Irenæus) is pasted over the first entry in our copy, p. 161 (pdf 97, image); the index names S. Leo II on that day. The site has neither his entry nor a word that it is missing. The Martyrology of 1890 has him on 28 June ("Romæ: sancti Leónis Papæ Secúndi"), not on 3 July. For the lead or Joseph.
- The ranks of the feasts in the Martyrology ("Festum ... classis") are blotted out in our copy and left out on the site.
- English of published translations, freer than the Latin: 31 Dec. Vespers, collect "carnali commercio"; 20 Jan., S. Jerome's homily.

## Part 2, second portion, handed over again (22 Dec., evening), on main 788e8e0a (v633)
Folders: D2p2b (124 day files: 1 Sept.-31 Dec. 2027, and 4 Feb., 12 July with the Office of the Dead) and D2p2c (38 day files before September: nos. 77, 79, 80). One tools_js.patch for both, against 788e8e0a; tables d2p2b_table.tsv, d2p2c_table.tsv; all portions together: d2p2_table.tsv. The lead's changes in en24.json and natalis24.json are kept, mine laid over them by key.
Gate: the 34 days whose build changed were built twice, once shuffled: the same. check54: EN-LATIN, and PRECES-NONA on 10 Feb., false (see 79). orank_rules54: 0. A second finishing run changes nothing but the section of the Dead (posture.py). Line diff against main: every change in the tables. qc_office: new only in the section of the Dead (see above) and 7 more places of lessons without English (23 Nov., 3, 13 Dec.: the same lessons lack it on days of 2026 already).
Browser, 8 Hours, two widths: 10, 25 Feb.; 5, 6, 22, 24 March; 25 April; 2, 3 May; 3, 13, 23, 24, 28 July; 6, 17, 18 Sept.; 2, 5 Nov.; 3 Dec. again after these changes; the other days with corrections of their own were opened with the first hand-over. The section of the Dead in a copy with the line in js/office.js, basic and full rubrics: 292 verses, nothing blank, no error.
NOT opened: the days of September to December that carry only "laudámus", "Luc. 1" and citations, and the days of D2p2c that changed in one English line only.
The deaths of the Masters of the Order at the Pretiosa: NOT built. It is not small: the list of the Breviary (pp. 217*-220*, pdf 2115-2118, 67 days; the Martyrology 1925, pp. 397-406) has to be read on the image, with English; the announcement belongs to the day before ("illo die mensis, qui pronuntiatus est in Martyrologio", Martyrology p. 397, image), the same for the four Anniversaries; then "De profúndis" with its own prayers after "Fidélium ánimæ" (p. 398). It needs a pass of its own beside pretiosa54.py.
