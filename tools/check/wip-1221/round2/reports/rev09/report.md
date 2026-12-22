# rev09: review of delivery 1b of the 1909 Office (11 January to 31 March 2027), 22 Dec 2026
Read: BRIEF, RULES, both RULINGS, r09a/report.md, the two tables; folder /tmp/r09a/D1bfinal against `git show HEAD` (v623) of /tmp/wt-push2.
"pdf" = page of the 1909 Breviary's pdf (vol. 1 unless said). [img] = I looked at the page image.

## 1. Calendar
Walked day by day from the Calendarium (tools/b09/calendar1909.txt), § III n. 3-5, § XXIV, § XXV; compared with chk09's own engine (cal09.tsv).
- 15 Jan B. Francis, 17 Jan Holy Name, 11 Feb Apparition, 20 Feb Espousals: APPROVED. Mutanda, v1 pdf 1560 [img] and v2 pdf 1368: "Solemnitas sanctissimi Nominis Jesu Dominica prima post Octavam Epiphaniæ deinceps in toto Ordine celebrabitur ..."
- Transfers 27 Feb S. Antony, 3 Mar B. Marcolinus, 11 Mar B. Margaret, 13 Mar S. Peter Nolasco, 15 Mar Commemoration of the Passion, 16 Mar S. Andrew Corsini: APPROVED. § XXIV n. 2 and 13; Ordo 1890 p. 17 [img]: "26. B. Bernardi Scam. ... e 9 cur. / 27. Comm. Dom. Passionis ... e fer. III. p. Dom. Sexag." (11 Feb): order of arrival, the Passion not first. Ordo 1884 p. 14 [img]: SS. Lanceæ (7 March) on 27 March before S. Frances (9 March). chk09's order (Passion first) is not needed.
- FAULT 1 (new, live too): a Memoria joined to a feast moves with the feast. See § 2.

## 2. FAULTS (what must be left out or changed), soonest first
Each was already so in the live version except where "NEW" stands.

**F1. A Memoria joined to a feast moves with the feast.** § XII n. 3 (v1 pdf 47): "Si festum aliquod habeat Memoriam Sancti annexam, illudque transferri contingat, transferatur simul et Memoria"; § XXIV n. 10 (pdf 58). The Memoriae are printed under the feasts that move: pdf 938 "In j. Vesperis et Laudibus Memoria S. Timothei E. M." (B. Marcolinus), 946 S. Polycarp (B. Margaret), 1015 S. Valentine (B. Aimo). Ordo 1913: 2 Mar. V. "et S. Polycarpi E. M.", 3 Mar. "B. Margaritae (e 26. Jan.) In L. m. fer. et Polyc."; 25-26 Feb. "B. Andreae (e 19. Jan.) In L. m. fer. et Fel."; nothing on the days themselves.
- 23 Jan Vespers, 24 Jan Lauds: take out "Memoria S. Timóthei Ep. et Mart.". Put it, unchanged, at 2 March Vespers and 3 March Lauds, last, after "Memoria Feriæ".
- 25 Jan Vespers, 26 Jan Lauds: take out "Memoria S. Polycárpi Ep. et Mart.". Put it at 10 March Vespers and 11 March Lauds, last, after "Memoria Feriæ".
- 20 Feb Vespers, 21 Feb Lauds: take out "Memoria S. Valentíni Mart."; it goes with B. Aimo (16 June: V 15 June, L 16 June), delivery 2.
- Endings that change with it: now the last, long: "Preces pópuli tui ... liberémur" (Dominicæ, 23 Jan V), the octave of S. Raymund (25 Jan V, 26 Jan L: "Per Dóminum nostrum Jesum Christum ..."), the octave day of S. Catherine de Ricci (20 Feb V: "Qui vivis et regnas cum Deo Patre ..."). 24 Jan L and 21 Feb L keep theirs (B. V. M. is last). In March "Memoria Feriæ" is no longer last: "Per Christum Dóminum nostrum." (2 March V "... semper iniquitáte custódi.", 3 March L "... facílius impetrémus.", 10 March V "... plácita postuláre.", 11 March L "... cæléstia capiámus."), and the Memoria added after it ends long. Antiphon and ℣. of the Martyr as the maker's own rule gives them for that Hour.

**F2. 24 Jan Lauds: take out "Memoria de Octava S. Vincéntii Mart."** The maker took it out of Vespers only. § XIX n. 2 (octave of sola Memoria gives way) with § III n. 1 ("Dominica festis Duplicibus æquipolleat"); Ordo 1913, Sunday 26 Jan: "In L. m. Raym. et B. V. M." So 24 Jan Lauds has: Octave of S. Raymund, B. V. M., and no more.

**F3. Psalm 94, the Invitatory.** Pages: p. 331 (pdf 417) [img], 371 (pdf 457) [img], 402 (pdf 488) [img]; the cause is build.py ll. 642-643 (the first verse of the Sundays per annum, where the Invitatory itself is "Veníte exsultémus").
- 24, 31 Jan, 7 Feb. Old first verse: "Præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei." New: "Veníte, exsultémus Dómino: jubilémus Deo salutári nostro." (page: "VENITE exsultémus Dómino : jubilémus Deo salutári nostro. Dicto salutári nostro, resumitur Invitatorium").
- 14, 21, 28 Feb, 14, 21, 23 March: old the same; 22 March old: "Jubilémus Deo salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei." New on all seven: "Veníte, exsultémus Dómino, jubilémus Deo salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei."
- 21 Feb, second verse, old: "Quóniam Deus magnus Dóminus, et Rex magnus super omnes deos: quóniam non repéllet ..." New: "Quóniam non repéllet Dóminus plebem suam: ..." (page: "Quo dicto sequitur : ℣. Quóniam non repéllet Dóminus plebem suam").
- 14 March, fourth verse, old: "Hódie, si vocem ejus audiéritis, nolíte obduráre corda vestra, sicut in exacerbatióne ..." New: "Sicut in exacerbatióne secúndum diem tentatiónis in desérto: ..." (page: "Quo dicto sequitur : ℣. Sicut in exacerbatióne").
- The English beside each to match (first verse: "Come let us praise the Lord with joy: let us joyfully sing to God our saviour." with or without "Let us come before his presence ..."). 24 March is right.

**F4. 14 March Vespers: "Memoria Dominicæ" before "Memoria diei Octavæ S. Thomæ".** § XXII n. 5: on that Sunday the octave day is "tamquam Octava Simplex"; Ordo 1913, 9 March "m. praec. et Thom."; Ordo 1884, 30 March [img] "V. a cap. m. Dom. et Ann." The endings change places: "Quæsumus omnípotens Deus ... custodiátur in mente. Per Christum Dóminum nostrum."; "Deus, qui Ecclésiam tuam ... complére. Per Dóminum nostrum Jesum Christum ..." (long).

**F5. NEW. 15 Jan Prime, the Gospel at the Pretiosa: Latin in the English column.** Old: "In illo témpore: Dixit Jesus discípulis suis: Amen, amen dico vobis, nisi granum fruménti ... miserére nostri." New (its own English, Matins lesson vij of the day): "At that time: Jesus said to his disciples: Amen, amen I say to you, unless the grain of wheat falling into the ground die, itself remaineth alone. But thou, O Lord, have mercy upon us."

**F6. NEW. Strophes run together** (the blank line between them lost, Latin and English): Ecce jam noctis, str. 1-2, Lauds 24, 31 Jan, 7, 10 Feb; Summi largítor, all five, Matins 14, 21, 28 Feb; Jam Christe sol, all five, Lauds 21, 28 Feb; Christe qui lux, str. 1-2, Compline 19, 20, 26, 27 Feb. Words right; put the blank lines back.

**F7. 28, 29, 30 March Vespers, after ℟. Christus resúrgens:** old "℣. Quia Dóminus regnávit a ligno, allelúia." New "℟. Quia ..." (p. 485, pdf 571 [img]). The English likewise.

**F8. Headings:** "Memoria Officium S. Thomæ Aquinátis (in Feriis quartis)" (3, 10 Feb L, 23 March V, 24 March L; NEW) -> "Memoria de S. Thoma Aquináte"; English "Commemoration of Saint Thomas Aquinas". "Memoria Officium B. Maríæ Vírginis in Sabbato" (30 Jan L) -> "Memoria de B. Maria Virgine".

Small, may wait: 5 March Matins ℟. iij, cues "Pacificans." twice not written out (p. 640-641, pdf 726-727); English of single halves that say too much: 14 March Matins ℟. ix ("Save me from the lion's mouth! that I may declare ..." beside "Ut enárrem nomen tuum frátribus meis"), 14 March Sext ("O Lord. And my lowness ..."), 9 March Sext ("With thy * comeliness And ..."); accents: "sæclí", "quí transíbit" (5 March Lauds), "Intercessio nos" (14, 15 Jan), "inenarrabilibus" (15 Jan), "Imitatores", "Verumtamen" (20 Jan), "paradisi" (27 Jan) and about a dozen like them; 26 March, De Vestitu, full stop wanting after "Fratres nostri".
Whole site, not this delivery: the Invitatory is never printed once before the first verse, though every page sets it there and has the first verse followed by it.

## 3. Findings of the maker's tables: verdicts
| finding | page | verdict |
|---|---|---|
| Moves of the Mutanda (15, 17 Jan, 11, 20 Feb) | v1 pdf 1560, 1563, 1564, 1297-1306 [img of 1560, 1563, 1564]; v2 pdf 1368 | approved |
| Transfers 27 Feb to 16 March, order | § XXIV n. 2, 13; Ordo 1890 p. 17, 1884 p. 14 [img] | approved; their Memoriae: F1 |
| Homilies named on the feast's page, titles of lessons, Pretiosa Gospels, Scripture of the day | pdf 899-1064, p. 300 (pdf 386) | approved, all days compared with the page's own line; F5 |
| Our Lady's Compline and strophes; Purification, Espousals, Apparition | pdf 962, 984, 1298, 1306, 1307 | approved |
| Sunday II after the octave, 19 Jan L V | p. 290 (pdf 376) [img] | approved |
| Memoriae: order, choice, octaves, endings | § XIX, XXXII, XXXIII; Ordos | approved except F1, F2, F4 |
| Proper hymns, chapters, versicles; placeholders filled | pdf 901-1064 | approved (every new Latin line found again in the text of the 1909 book; the differences are faults of the machine text) |
| Ninth responsory, cues, double endings | pdf 50, 421, 491 | approved |
| Allelúia laid aside on 23 Jan; "Laus tibi" | p. 331 (pdf 417) [img] | approved |
| Words of the hymns | p. 2-3, 21, 22, 128, 152 (pdf 88, 89, 107, 108, 214, 238) | words approved; F6 |
| Compline of Lent and Passiontide (In pace, Média vita; In manus, O Rex glorióse from 13 March) | p. 152-153, 401-402 (pdf 238-239, 487, 488) | approved |
| Short ℟℟. of Passiontide, "Non repetatur" | pdf 126, 422 | approved; no Glória Patri on 14, 21-24 March, kept on the feasts between (§ XV n. 1 "etiamsi veniat post Dominicam in Passione") |
| Invitatory of Passiontide twice at the end, Palm Sunday cut | p. 402 [img], 412-413 | approved; the psalm itself: F3 |
| Wednesday's votive Office of S. Thomas | § XVII n. 4-7, § XXXII n. 7; pdf 440, 509, 511; Ordo 1913, 5 Feb., 18-19 March "Leop. S. Thom." | approved: Memoria 3, 10 Feb L, 23 March V, 24 March L; no Wednesday free for the Office, no other Memoria due; heading F8 |
| Five Wounds, II Vespers: Pange lingua, ℣. Vidébunt | p. 648 (pdf 734) [img] | approved |
| Precious Blood | p. 648-659 (pdf 734, 735, 745) [img] | approved |
| Commemoration of the Passion | p. 592-606 (pdf 678-692) | approved (Compline and little Hours with "Sit laus Patri ac Paráclito") |
| Compassion: Compline, two strophes, II Vespers Mentes juvet, Psalm 30 | p. 662-676 (pdf 748, 749, 759 [img], 750, 762) | approved |
| S. Joseph II Vespers; S. Thomas II Vespers and octave | pdf 1044-1064 | approved; F4 |
| Holy Week Monday to Wednesday: Preces, Constitutions, blessings by the weekday, Memoria once; Wednesday "Réspice ... Qui tecum vivit", "Non fiat aliqua Memoria", Compline without Salve | p. 417-426 (pdf 503-512) [img of 510, 512] | approved |
| Triduum: no Amen after Réspice, Pater noster, Kyrie and verses, Pretiosa, Holy Saturday Vespers and Compline | p. 426-479 (pdf 512-565) [img of 528, 565] | approved |
| Easter week | p. 480-495 (pdf 566-581) [img of 569, 571] | approved; F7 |
| Litany after Compline 9 Feb, 21-23 March; seven Psalms 10 Feb | p. 156, 355, 418, 421, 423; Ordo 1913, 4 Feb. | approved |
| Movable feasts in the Martyrology, B. Isnard's slip | Martyrologium 1890, pp. xj-xij | days right (the eve of each); wording NOT checked, the pages are not in our copy |
| 305 word pairs of r09b | review.md | the words found again in the 1909 text; not all on the image again |
| English | | the beginning of every changed line read against its Latin: right except F5 and the small ones above |

## 4. Books not mixed
Read the changes of build.py, finish09.py, fill09.py, fills09.py, en09.py, r2_rules.json, tempora_hymni.json: nothing taken from 1924, 1933 or 1962. Hymns still come out of the 1954 library but are set to the words of the 1909 pages (HYWORDS9, right against the images). 1 January keeps its marked lessons from the 1924 Breviary (ruling). Remark: "Low Sunday, no Memoria de Cruce" rests on the Cæremoniale 1869 and the Ordos (delivery 2, not reviewed).

## 5. Ten days read, every Hour
11, 14, 19, 24 Jan, 2, 10 Feb, 7, 13, 19, 25 March (and 15, 17 Jan, 12, 14, 15, 20-24, 26-31 March): nothing said twice, missing, out of order or cut off except F1-F7. The Commemoration of the Passion stands nearly without English, as live.

## 6. The maker's doubtful points
1. 14 March Vespers: the Sunday first (F4).
2. 20 March Vespers: keep the octave of S. Joseph, after the Sunday. § XXII n. 5: "ad Matutinum Dominicæ Palmarum omnino cesset"; p. 978 (pdf 1064) [img] "in Laudibus ac Vesperis Dominicæ et subsequentium Feriarum omittatur": that evening's Vespers are of the Compassion.
3. B. Isnard's rank: cannot be settled here (slip not in our copy). Leave.
4. Salve Regína and Pie Pater after the Hours in Paschaltide: by the rubric Allelúia belongs there: § II (pdf 43): "in fine Invitatorii, et omnium Antiphonarum, Versiculorum, et Responsoriorum, additur Allelúia"; p. 508 (pdf 594) "In omni Officio usque ad festum Trinitatis exclusive"; excepted only the Little Office and the Office of the Dead. P. 147 (pdf 233) prints the text for the year without the "T. P." that p. 151 has. Live too, from 28 March on; not a reason to hold this delivery; do it with delivery 2 for all of Paschaltide.
5. Constitutions: no rubric fixes the portions ("Ceteris vero diebus legendum est de Constitutionibus", p. 300, pdf 386); a portion read twice on 12 April is no fault.
6. S. Gregory and S. Romuald: see § 1. With this push alone 2027 loses both (live 13 and 16 March; new days 7 June and 7 April come with delivery 2). No feast is shown twice. Harmless if delivery 2 is live before 13 March; if it is not, say so on the page.
7. English of the Commemoration of the Passion: as live. 8. About 30 rubric notes of 25-27 March in Latin in the English column: as live.

## 7. Checks run
qc_office.py 1909 on a copy (/tmp/wt-rev09, v623): 6 kinds of fault (live 9), none new; English missing 2505 (2574), in præparatione 123 (148). Every row of the 80 files resolves against the live common.json. HEAD has since gone to f4e70f98: nothing of data/office1909 or tools/b09 changed there.

## 8. Not checked
- The wording of the movable-feast announcements and B. Isnard's slip; the Martyrology entries as such.
- The pages in a browser; chant ties; the choir directions from the Cæremoniale.
- Not every finding on the image: where the machine text of the page and the site agree word for word I looked at the image once per finding, not per day. S. Raymund's and S. Catherine de Ricci's hymns, the Commemoration of the Passion and the Shroud: by the text of the page only.
- The AI English beyond the beginning of each line; days outside 11 January to 31 March; the build itself (not run).

approved except: F1 to F8 above (days, lines, old and new words as given there); and the push should be followed by delivery 2 before 13 March.
