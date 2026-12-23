# r09a: the RULES of the 1909 Office, second delivery (worktree /tmp/wt-r09a, base v615)
Books: Breviary 1909 (v1, v2; "pdf" = page of the pdf; every page marked [img] was looked at as an image on 22 Dec 2026), its errata and "Mutanda et addenda", Completorium 1911, Ordos 1884, 1890, 1913, 1916. Nothing of 1924.
Files: `tools/b09/build.py`, `finish09.py`, `calendar1909.txt`, `en09.py` (one line: it also reads the English of r2_rules.json); new `tools/b09/fix/r2_rules.json` (texts and tables the rules need, each with its page), `tools/b09/fills09.py`
and `fix/fills_r2.json` (the hand fills by FEAST and piece instead of by date, so that they follow a feast that moves), and the days in `data/office1909`.

## Delivery 1: 11 January, 14 January to 28 February 2027
| finding | rule and page | where in the code | days |
|---|---|---|---|
| 11 Jan B. Gundisalvus (part09a A1, B2) | v1 pdf 892, 897, 898 | nothing to do: right since v608 (hymns, chapters, "Léctio sancti Evangélii secúndum Matthæum") | 11 Jan |
| Joseph, 21 Dec: the moves of "Mutanda et addenda" | v1 pdf 1560 [img], 1563-1564 [img], 1297-1306 [img] | calendar1909.txt; mov9 (Holy Name = first Sunday after the octave of the Epiphany); r2_rules.json (B. Francis de Capillas, Apparition: whole Offices) | 15 Jan B. Francis (Memoria S. Maurus), 17 Jan Holy Name, 11 Feb Apparition, 20 Feb Espousals; 28 Nov B. Zedislava (delivery 3) |
| rub09 10, transfers | § XXIV n. 13 [img pdf 58-59], n. 2 [img pdf 56]; Ordos 1884, 1890, 1913 | next_transfer9, free_lent9 | S. Antony 17 Jan -> 27 Feb; (then 3 Mar B. Marcolinus ...: delivery 2) |
| rub09 13, 33 / part09c: Homilies of the Common named on the feast's page | each page's own line [img, all of these days] | feast9, table _hom | 19, 20, 30 Jan, 1, 8, 9, 12, 15, 25, 27 Feb |
| rub09 39: first Nocturn from the Scripture of the day | § X n. 5; the pages 899, 948, 955, 957, 960, 969, 977, 979 [img] ("Post Cineres, Lectiones ... de Communi") | feast9, fmat9, fer_les9, table _noct1 | 14, 20, 27, 29, 30 Jan, 1, 3, 6, 8 Feb |
| rub09 15, 16, part09a A2(a): Our Lady's Compline, strophes, Prime's ℣., blessings | v1 pdf 86, 962 [img], 968 [img], 984 [img], 1307, 1316 | bvmdef9, octeve9, table _bvm | 1, 2, 10, 11, 19, 20 Feb |
| rub09 20: no Allelúia in ℟℟. Horarum after Septuagesima | v1 pdf 968 [img], 989 [img]; the plain form with its star pdf 1108-1109 [img] | flittle9, PLAINR9 | 2, 20 Feb |
| rub09 25: Prosa Invioláta | v1 pdf 961 | r2_rules (v1.prosa) | 1 Feb V |
| rub09 26: Sunday that has no other place | v1 pdf 375-376, § XXXII n. 1; Ordo 13 Jan 1913 | omitsun9, supsun9 | 19 Jan L V |
| rub09 24, 28, 31; part09c B1: order and choice of the Memoriae; S. Joseph first | § XXXII n. 6, § XXXIII, § XIX n. 2 (pdf 53, 67, 68); pdf 984, 988, 989 [img]; Ordos 19-20 Feb 1913 | _mprio9, hi_lo9, lowmem9, nomem9, memrota9 | 26, 28, 29 Jan, 15-20, 28 Feb |
| part09c: Memoriae of an octave "Per Octavam", and its octave day at I Vespers | pdf 930, 937, 957, 958, 997, 1306 [img]; § XXI n. 4; Ordo 19 Feb 1916 "oct. diei S. Cath." | octmem9, v1_memoriae, table _octmem | S. Raymund 24-30 Jan; S. Vincent 24, 28, 29 Jan; S. Catherine de Ricci 14-20 Feb |
| part09c A2, A6: proper hymns, chapters, versicles; the Chairs of S. Peter with a Confessor's Common | pdf 912-917, 931-937, 940-945, 949-955, 961-969, 992-997, 1017-1020, 678 [img] | r2_rules.json | 17, 18, 22, 23, 25, 26, 27, 28 Jan, 2, 12, 13, 21, 22 Feb |
| rub09 32: placeholders of Memoriae | pdf 949 [img] (S. Agnes), 955 [img] (S. Paul the Hermit), 1392-1393 [img] (a Virgin: "cum eo ad núptias") | r2_rules, NOTOK_C9 | 15, 17, 22, 27, 28, 29 Jan, 5, 8 Feb |
| rub09 30: endings of middle prayers | v1 p. lxv, pdf 71 [img] | finish09.py reopen | 17 Jan V and wherever a prayer came with its ending written out |
| rub09 35: ninth responsory instead of the Te Deum on a Simplex after Septuagesima | § XIV n. 2, pdf 50 | fmat9 | 30 Jan, 3 Feb |
| rub09 36: cues left in the ninth responsory | pdf 421, 491 [img] | finish09.py cell | 24, 31 Jan, 7, 14, 21, 28 Feb |
| rub09 40: Benedicámus with double Allelúia | v1 pdf 417 [img] | bened9 | 23 Jan V |
| rub09 43: "Laus tibi" from the Compline of that Saturday | v1 pdf 417 [img] "Nec deinceps dicatur Allelúia" | bened9 | 23 Jan C |
| rub09 41: words of the hymns | v1 pdf 88, 89, 106, 107, 108, 213, 214, 239, 627, 1393 [img] | HYWORDS9 (all twelve hymns of the list) | 24, 31 Jan, 7, 10, 14, 21, 28 Feb; Virgins 20, 21, 30 Jan, 5, 6 Feb |
| part09a A4: lessons closed twice | v1 pdf 381 | f09's rule, now taken over | 14 Feb |
| part09a A5: "Non repetatur ℟." | v1 pdf 422 [img] (Sundays, Terce to None), 238 [img] (In pace); weekdays of Passiontide pdf 126 [img] | NR9 (a mark in build.py, read by finish09.py) | Sundays 24 Jan to 28 Feb; Compline 13 to 28 Feb |
| rub09 17 and part09a A5: Compline of Lent, "In pace", "Média vita" with its ℣. | v1 pdf 238-239 [img] | compr9, nunc9, nuncrow9 | 13 to 28 Feb |
| Compline and the Hours outside Lent (f09's rules, taken over) | see r09's delivery 1 | | "In manus" 23 Jan to 9 Feb, double Allelúia on Tota Duplicia 14 to 23 Jan |
| part09a B4: the seven Penitential Psalms | v1 p. 355, pdf 441 [img] | PSPEN9 (note in the choir view) | 10 Feb None |
| chk09 N3: Preces at Compline of a Simplex on a Saturday | § XIV n. 4, § III n. 1; Ordo 4 Jan 1913 | ordpost9 | 30 Jan (19, 26 June: delivery 3) |

Also in delivery 1: the Martyrology at Prime on the days the Mutanda move (rulings of 9, 12 and 21 Dec): the slip of B. Francis for 15 Jan, the Holy Name announced for 17 Jan, the slip of Lourdes for 11 Feb, the slip of the Espousals first for 20 Feb (mart9, r2_rules `_mart`; Martyrologium 1890, pdf 13R, 14R, 25R, 29L from the notes of the reading, not looked at again).

### Transfers of 2027 (rub09 item 10) and where I differ from chk09
27 Feb S. Antony, 3 Mar B. Marcolinus, 11 Mar B. Margaret of Hungary, 13 Mar S. Peter Nolasco, 15 Mar Commemoration of the Passion, 16 Mar S. Andrew Corsini.
chk09 puts the Passion first (27 Feb), S. Antony 3 Mar, and so on. The rubric (§ XXIV n. 2, v1 pdf 56 [img]) says of the feasts of the Passion: "transferenda sunt eo ordine, quo venerunt, dummodo infra Quadragesimam hæc translatio fiat"; order of arrival, then, as long as it stays in Lent.
The Ordos bear it out: 1890, Comm. Passionis of 11 Feb. on 27 Feb., AFTER B. Bernardus of 9 Feb.; 1884, SS. Lanceæ of 7 March after B. Henricus of 2 March; 1913, Pret. Sanguinis of 7 March on 11 March, before S. Agatha of 5 Feb., because no later feria of Lent was left.
In 2027 S. Antony (17 Jan), B. Marcolinus (24), B. Margaret (26) and S. Peter Nolasco (31) came before the Passion (2 Feb), and the fifth free feria, 15 March, is still in Lent. chk09 checked its engine on 1913 only, where both readings give the same day.

### The checker chk09 (check09.py --ref v615 --new), what it calls NEW, and why each stands
- CAL 27 Feb: the transfer above. MEM 19 Jan L V "superfluous Sunday": the Sunday that has no other place (v1 pp. 289-290; rub09 26; Ordo 13 Jan 1913), which its table does not know.
- MEM 15-20 Feb: only the name of the octave (it knew the old antiphon). MEM 20 Feb order S. Joseph, octave, feria: Ordo 20 Feb 1913, "In L. m. Jos. oct. Cath. et fer."
- PLACE, NOCT, PSALM, CUES of 15, 17 Jan, 11, 20 Feb: it reads the page of the OLD day (Holy Name on 15 Jan, Espousals on 11 Feb). HOUR 27 Feb: "Iste Conféssor ... Sóbrius, castus" is the form for a day that is not the day of death (Ordo 7 Dec 1916).
- PLACE 28, 29 Jan: S. Paul the Hermit from the Common of a Confessor, as p. 869 says. PLACE 6 Feb: Genesis 11 is printed for that Saturday (pdf 432). CUES 26 Jan "Cálicem salutáris": a verse of Psalm 115.

### For Joseph
- Ash Wednesday, Lauds (10 Feb), and 23-24 March: "fiat Memoria de Officio votivo in Feriis quartis celebrari solito" (v1 p. 354, pdf 440). Which votive Office is said on Wednesdays in the house the site follows (S. Thomas, or a Saint of the Order)? Left out until he says.
- chk09's question (which two Simplex feasts yield in 2027; four Duplex feasts without a free feria): open, delivery 3.
### For the coordinator
- New, not in any list: the movable feasts are never announced in the 1909 Martyrology at Prime. "Festa mobilia ... unumquodque post Kalendarum et Lunæ pronuntiationem immediate præponatur Lectioni Martyrologii illius diei" (Martyrologium 1890, pdf 8R; the list follows there). I can add it in the next delivery from the page images on the laptop.
- 1954 Office, 1 Feb Vespers: the Prosa Invioláta stands only in the citation.
- after.sh and en_in.py also change 39 days outside this delivery and common.json (English that v615 had not yet taken in, e.g. "Secúndum Joánnem" in the English column of 5 March); I put those back to HEAD, so as to deliver only what my corrections cause.
### Not checked
The page in a browser; the English beyond the lines I added (61, AI, in r2_rules `_en`); chant ties (tools/chant/match_offices.py) for the changed texts.

### Checks of delivery 1 (22 Dec)
Two whole-year builds with different hash seeds: identical (445 files). after.sh 1909 and en_in.py 1909 run again: nothing changes. qc_office.py 1909: no kind of fault more, "in præparatione" 148 -> 126, English missing 2574 -> 2430 (whole year).
check09.py --new against v615: every NEW explained above (CAL 1, MEM 15, PLACE 41, HOUR 3, NOCT 10, PSALM 1, CUES 30; VESP, GEN, COUNT, RESP, SCRIP 0). Gaps "in præparatione" left in these days: only the Office of the Dead on 4 February (left alone by order).
Changed days: all 46, 14 January to 28 February; nothing else in data/. Difference to v615, 999 places: moved feasts 508 (15, 17 Jan, 11, 20, 27 Feb with their I Vespers and Compline); Terce to None 118; Matins lessons 61; Lauds and Vespers (hymn, chapter, versicle, endings) 61; choir notes that follow the text 61; Memoriae 54; Compline 52; Matins, other 51; Prime 33.

## Delivery 1, corrected and handed back a second time (22 Dec, on v619): 11 January, 14 January to 28 February 2027
Why the first copy lacked corrections its report claimed (chk09's A to D): the take-over compared the OLD build with the new one, line by line. Where the old build was already right but the live day was stale, no difference was seen and the live day stayed wrong. Now the finished DATA is compared with the finished build (every difference settled one by one), not only build with build.

| finding | page [img] | where | days |
|---|---|---|---|
| A, H: "Amen." after the last strophe | pdf 962, 988, 1298, 1316; Holy Name pdf 901 | r2_rules `_bvm`, Apparition, Holy Name | 16, 17 Jan; 1, 2, 10, 11, 19, 20 Feb |
| B: Summi largítor (monstrat; servórum; precámur Dómine), Jam Christe sol (dehíscant, Da, pœn-), Ecce jam noctis and Nocte surgéntes (noster, in omni ... mundo, stops) | pp. 2-3, 21 (pdf 88, 89, 107) | HYWORDS9 | 24, 31 Jan, 7, 10, 14, 21, 28 Feb |
| J: Christe qui lux es: tenébras, réquies; the direction "Ad hunc Vers. genuflectatur" stood before the wrong strophe. posture.py has it at "Quos Sánguine mercátus es" | p. 152 (pdf 238); Completorium 1911 p. 53 | HYWORDS9; the line is gone | 13-28 Feb |
| C, E, I: titles of the lessons | pdf 899, 910-911, 913-914, 919, 921-923, 926-928, 932-934, 940-943, 950-952, 960, 964-966, 969, 972-974, 977, 979, 992-995, 1003, 1017-1019, 1025-1027 | r2_rules `lesson_heads`, `homily7` | 14, 18, 20-23, 25, 28 Jan; 1-3, 5, 6, 8, 13, 17, 22, 24, 27 Feb |
| D: "Memoria Oratiónis ..." (genitive) | heading of the site | finish09.py mem_title | 25 Jan V |
| F: Seven Founders, ℣. Lætámini in Dómino | pdf 1008, 1011 | r2_rules | 17 Feb V |
| machine note at the hymn removed (the hymn was read on the page) | pdf 940 | build | 24, 25 Jan |
| 11 Jan: the Gospel at the Pretiosa (was "in præparatione"); title of the homily | p. 300 (pdf 386); pdf 895-896 | fill09.py; r2_rules | 11 Jan |
| English: five talents; "palm tree *"; "Upon his head" for "Corónam de lápide pretióso" (Sext of Martyrs); "this parable:"; the latchet; 16 lines still empty though filed or short | | en_fix.json (rules marked 1909), en09.py `_en`, `_en_fill` | D1 days; the latchet 1 Jan (one line) |

Note on chk09's "Corónam": at Terce and Vespers the two lines were right as a pair (the English had them in turned order); only at Sext and None the crown was lost. Changing the second line alone would have said the crown twice, so both lines now follow the Latin.
The 1954 Office has the same English faults (five talents, palm tree, latchet): not touched here.

### Checks of the corrected delivery 1
- Two whole-year builds, the second with another hash seed and the order of os.listdir/glob shuffled: identical (447 files). The finished data beside the finished build: the only differences left are the choir directions (posture.py is newer than the build), the Pater noster lines of v619, and three hand fills that are kept (2 Feb Matins, six antiphons; 17 Feb Terce, chapter and ℟.; large initials at the Pretiosa).
- Line by line against origin/main (v619): 48 days, 278 Hours; every changed line stands under a finding in d1_table.tsv (387 rows), none left over.
- posture.py over the result: 0 days change. after.sh 1909 and en_in.py 1909 a second time: nothing changes.
- check09.py --new against v619: the same 101 NEW lines that chk09 went through on 22 Dec (none an error), no other. qc_office.py 1909 (whole year): no kind of fault more; "in præparatione" 148 -> 125, English missing 2574 -> 2382.
- r09b's words: apply_pairs.py run on a COPY of this data: a second run changes nothing, 4 February is then right, and nothing of this delivery is undone. It must still be run on the merged data: it also sets right "Ságuinis", "Clympo" in the hymn of the Prayer in the Garden, which delivery 1 now shows at Vespers of 26 January too.
- office_page.py (1909, all eight Hours, 390 and 1300 px) on all 48 days: problems 0. Four places looked at on the page itself (27 Feb Matins, 15 Feb Compline, 25 Jan and 17 Jan Vespers).
- Copy for the merge: /tmp/r09a/D1final (48 day files, to lie on v619's common.json; 9 tool files, fill09.py among them: the Gospel at the Pretiosa without accent and large initial, as on the other days). v619 plus this folder is the worktree, byte for byte.
- The `lesson_heads`, `homily7` and Gospel at the Pretiosa of 11 January and one English line of 1 January are the only changes before 14 January.
### Still marked or open after delivery 1
- The note "Partes própriæ ... ex lectióne machinæ" on 26 Jan, 4, 19, 26 Feb; the Office of the Dead of 4 Feb.
- 472 places on these days without English (664 before): mostly the Martyrology and the Offices of 26 Jan, 4, 19, 26 Feb; four of them are Martyrology entries whose Latin this delivery changes (read on 14, 16 Jan, 10, 19 Feb).
- UNTIL DELIVERY 2 IS IN: B. Marcolinus (live 27 Feb) and the Commemoration of the Passion (live 20 Feb) have no day in 2027. Their days are 3 and 15 March, and with them move B. Margaret of Hungary (11 March), S. Peter Nolasco (13 March) and S. Andrew Corsini (16 March).
- after.sh 1909 over the merged data will also correct English on days outside this delivery (the en_fix rules and `_en` hold for the whole year); those lines were not reviewed for the other days.

## Delivery 1b (22 Dec, on v621): 11 January to 31 March 2027. Folder /tmp/r09a/D1bfinal (replaces D1final)
Every changed line stands under its finding in /tmp/qc/out/r09a/d1b_table.tsv (1-31 March against the live version, 11 January - 28 February against D1final). Pages marked [img] were looked at as images.
| finding | rule and page | where in the code | days |
|---|---|---|---|
| rub09 10: the feasts of March in their order | § XXIV n. 13 [img pdf 58-59] | next_transfer9 | 3 B. Marcolinus, 11 B. Margaret, 13 S. Peter Nolasco, 15 Commemoration of the Passion, 16 S. Andrew Corsini |
| rub09 13: homily named on the page | pdf 1033, 1036, 1037, 1051, 960, 971, 1055 [img] | _hom | 1, 4, 6, 10, 13, 16, 17 March |
| rub09 11, 41: hymns of Passiontide and II Vespers of the feasts | pp. 3, 22, 128 (pdf 89, 108, 214), 648, 958, 977, 676 [img] | r2_rules.json, tempora_hymni.json (r09b's file, copied), HYWORDS9 | 5, 7, 14, 19-24 March |
| rub09 17, part09a A5: Compline of Lent and Passiontide | p. 152-153 (pdf 238-239), p. 401 (pdf 487) [img] | COMPR9, compl9, nonrep9 | In pace to 12 March, In manus and O Rex gloriose from 13 March |
| part09a A8: Invitatory | pp. 402, 412, 419, 421, 423 [img] | invit_row(passio, stop) | 14, 21-24 March |
| part09a A4: double ending; rub09 36: cues, "Magíster dicit., pag. 15" | pp. 9, 15, 401 (pdf 95, 101, 487) [img] | mat_lessons9, matins | 14, 21-24 March |
| blessings of ferias by the weekday | p. 295 (pdf 381) [img], pp. 421, 424 | lessons_mix9 | 23, 24 March |
| part09a A6, rub09 19: Preces, Pretiosa of Constitutions, 24 March Vespers and Compline | pp. 420-426 (pdf 506-512) [img] | preces9, gospel9, vespers, ordpost9 (COMPLEND9) | 22-24 March |
| rub09 27: Memoria said twice | pp. 417, 418, 422 [img] | comms_ord9, main | 21, 23 March |
| Wednesday's votive Office, S. Thomas (part09a A7) | § XVII n. 4-7, § XXXII n. 7 (pdf 52, 67) [img]; pp. 354, 423, 425; Joseph 12 Dec no. 5, 6; Ordo 1913 5 Feb., 18-19 Mar.; 1916 3 Feb., 8 Mar., 18-19 Apr. | VOT_EXTRA9, votmem9, v1mem_post9 | Memoria: 3 Feb Lauds, 10 Feb Lauds, 23 March Vespers, 24 March Lauds. No Wednesday, Monday or Friday is free for the Office itself (S. Vincent: no day free, so no Memoria either, n. 7) |
| octave day of S. Thomas under Passion Sunday | pp. 952, 958, 967-968 (pdf 1038, 1044, 1053-1054) [img] | v1_memoriae, r2_rules.json | 13, 14 March |
| Sunday's Memoria first on the Saturday before | § XXXIII n. 2 (pdf 68) [img]; Ordo 1913, 8 March | sunfirst9 | 13, 20 March |
| Triduum: no Amen after Réspice; Pater noster; Kyrie and verses after Benedictus; Martyrology and Pretiosa in full; Holy Saturday Vespers and Compline (rub09 45, part09a A8, B5, B6) | pp. 441-447, 457-465, 472-479 (pdf 527-533, 543-551, 558-565) [img of the places changed] | triduum9, pret_tri9, kyrie_tri9, pater9 | 25-27 March |
| Easter week, Prime: Pater noster and Credo | pp. 483, 489 (pdf 569, 575) [img] | easter9 | 28-31 March |
| Litany of the Saints and Discipline (choir) | § XXXVIII (pdf 69-70), p. 156 (pdf 242), pp. 418, 421, 423 [img] | litany9 | 9 Feb, 21-23 March |
| movable feasts in the Martyrology (new finding: none was announced) | Martyrologium 1890, pp. xj-xij (IA copy pdf 14-15) [img] | mart9, r2_rules.json _festmob | 23, 25 Jan, 3, 9, 18, 25 Feb, 4, 11, 14, 19, 20, 24, 28 March |
| B. Isnard's slip | Joseph, 12 Dec no. 4 | mart9, _festmob slip | 19 March (for the 20th) |
| titles of lessons and Gospels | each feast's page [img] | r2_rules.json lesson_heads, homily7 | 2, 6, 7, 8, 9, 19, 20 March |
| words: 305 pairs of r09b approved by rev09b, and pair 256 as "Aríum" | /tmp/qc/out/r09b/review.md | day files only | 11 Jan - 31 March |

### Checks of delivery 1b
Two whole-year builds (the second with shuffled reading order and another hash seed) identical. November to February of the new build against the accepted one: only the 8 places of D1 days named above, Cónditor alme (4 Saturdays of Advent 2027, r09b's file) and the Litany note of 18 Dec 2026.
qc_office.py 1909: 6 kinds of fault (live 9), none new; English missing 2505 (live 2574), in præparatione 123 (live 148). check09.py --new: what is NEW in March was looked at: its own order of transfers (settled in D1), names filled into versicles of the Common, the Constitutions (not in its book), the Memoria of S. Thomas.
posture.py, en09.py, en_fix.py, apply_pairs.py: a second run changes nothing.

### Doubtful, for the coordinator
- 14 March Vespers: octave day of S. Thomas before the Sunday, by the letter of § XXXIII n. 1; the Ordo of 1913 (9 March) puts the Sunday first in the like case.
- 20 March Vespers (Compassion): the Memoria of the octave of S. Joseph is kept; the page (p. 978) ends it "in Laudibus ac Vesperis Dominicæ", which could be read of this evening.
- B. Isnard: the slip gives two ranks ("Festum Duplex.", under it smaller "Festum semiduple[x]"); the first is kept. I read the slip in the transcription of mart1890_b.json, not on the image.
- Salve Regína and Pie Pater after the Hours in Paschaltide stand without Allelúia (part09a B3): the general rule of p. 508 would add it, p. 147 does not print it. Not changed.
- The running cycle of the Constitutions now has four more days in March (22, 23, 24, 26); 12 April (live) repeats a portion until delivery 2 comes.
- S. Gregory the Great (live 13 March) and S. Romuald (live 16 March) have no day until delivery 2: in the new build they fall on 7 June and 7 April.
- The Office of the Commemoration of the Passion stands largely without English, as before (live: 20 Feb.).
- office_page.py (all Hours, two widths) on 40 changed days, all of March among them: 0 problems. The other 40 days were not run again: they differ from D1final only in words (r09b), English and, on 23 and 25 Jan, 18 and 25 Feb, one line of the Martyrology.
- English that after.sh 1909 changes outside 11 January - 31 March: /tmp/qc/out/r09a/en_outside.tsv, 77 different lines, 1,550 places on 251 days (249 places filled that were empty; 1,301 reworded). NOT in the folder.
- Left as in the live version: about 30 long rubric notes of 25-27 March ("Full rubrics") stand in Latin in the English column.
- Noted for delivery 2 (coordinator, 22 Dec): S. Vincent's monthly Office, S. Thomas on Wednesdays from April (§ XVII n. 4: a feast of three Lessons that cannot be moved within fifteen days is kept, with a Memoria of S. Thomas); octave day of the Ascension, 13 May: the Sunday homily, lessons j-ij, Pretiosa John 15; r09b's note: the paragraphs "Sabbato ante Dominicam ..." of the Martyrology.

## Delivery 1c (22 Dec, on v621): the reviewer's F1-F8, days 14 January to 31 March 2027. Folder /tmp/r09a/D1cfinal (replaces D1bfinal)
Table of every changed line: /tmp/qc/out/r09a/d1c_table.tsv (date, Hour, column, old, new, page, finding).

| Finding | Page seen | File and function | What stands there now |
|---|---|---|---|
| F1 a Memoria joined to a feast moves with it | § XII n. 3, v1 p. xliij, pdf 49 [img]; pdf 938, 946, 1015 [img]; Ordo 1913, 2-3 March | build.py annex9, tr9, _calendar9, mov_ents9 | S. Timothy: gone from 23 Jan V and 24 Jan L, stands 2 March V and 3 March L, last. S. Polycarp: gone from 25 Jan V and 26 Jan L, stands 10 March V and 11 March L, last. S. Valentine: gone from 20 Feb V and 21 Feb L; goes with B. Aimo, who by the present list of transfers falls on 22 April (not 16 June): V 21 and L 22 April. Prayer endings follow. Later months: S. Pudentiana to 10-11 Sept., S. Petronilla to 30 Nov.-1 Dec., SS. Marcellinus and Peter to 10-11 Dec. |
| F2 Octave of S. Vincent, 24 Jan L | § XIX n. 2, pdf 53 [img] | none | NOT changed, see below |
| F3 Psalm 94 | pdf 87, 133, 417, 457, 488 [img] | build.py invit_row | the words that are the Invitatory itself are left out of the Psalm, the table no longer goes by the weekday: 24, 31 Jan, 7 Feb the short verse; 14, 21, 28 Feb, 14, 21, 22, 23 March the whole one; 21 Feb second verse "Quóniam non repéllet"; 14 March fourth verse "Sicut in exacerbatióne"; the English with them. Also 4 April and the Sundays of Advent |
| F4 14 March V | § XXII n. 5, pdf 55 [img]; Ordos 1884, 1890, 1913 | build.py sunsimp9, _mprio9 | Memoria Dominicæ, then the octave day of S. Thomas (long ending). Also 12 Dec V (octave of the Conception) |
| F5 15 Jan, Pretiosa | the English of Matins vij | r2_rules.json _en | English in the English column; the same line stood in Latin on 1 February too, now right |
| F6 strophes run together | pdf 88, 89, 107 [img] | the days 14 Jan-28 Feb are now taken whole from the build, no longer line by line | blank lines stand in all 13 places (11 days) named |
| F7 28-30 March V | p. 485, pdf 571 [img] | build.py easter9 | "℟. Quia Dóminus regnávit a ligno, allelúia." |
| F8 headings | p. 420, pdf 506 ("Ad Memoriam de S. P. N. Dominico") | build.py VOTM9 | "Memoria de S. Thoma Aquináte", "Memoria de B. Maria Virgine" (and, for later months, "de S. P. N. Domínico", "de Córpore Christi") |
| Small: "Pacíficans." | pp. 640-641, pdf 726-727 [img] | acc09.py, r2_rules.json _words | written out twice, with its English |
| Small: accents | words with i are not to be told from the dot in the scan; put right by the book's own way with the same words | new file acc09.py, table _accents | 154 lines (among them all the reviewer names), no letter changed |
| Small: English halves | | r2_rules.json _en | Matins ix and Sext of 14 March (Sext also 21 March), Sext "With thy comeliness * And thy beauty" |
| Small: De Vestitu | Mart. 1890, Constitutiones p. 13 [img]: the stop is lost at the end of the line, the capital follows | _words | "Fratres nostri. Ubi vero" |

**F2: why it was left.** § XIX n. 2 lets the octave of sola Memoria give way to "festa Duplicia, et supra, aut Octavæ Solemnes, et supra"; it does not name the Sunday. The other octave of sola Memoria, S. Andrew's, is kept in
Lauds on Sundays by the Ordos: 1916, 3 Dec. ("In L. m. S. Andreae et B. M. V."); 1913, 7 Dec. ("In L. m. VI. And. et BVM"); 1884, 7 Dec. ("m. Ambr. Andr. et BVM"). Against it stands only Ordo 1913, 26 Jan. (Raymund and Our Lady,
no Vincent). So 24 January keeps "Memoria de Octava S. Vincentii Mart." The Ordos were read in our transcriptions, not on the image: the laptop was not connected. To take it out would be one word in oct_entries9.

Found and put right on the way: 22-24 March, Sext: the short responsory stood in Latin in the English column ("De ore leónis"); Terce of the same days a stray star at the end of its English; three Lent prayers (2, 3, 11 March) needed their English with the short ending.

### Checks
- Two builds, the second with another hash seed and the files read in shuffled order: identical. after.sh, en_in.py and r09b's pairs run once more on the finished data: nothing changes.
- The English of 14 January to 31 March stays word for word as in D1bfinal wherever the Latin is the same, but for the lines named above.
- qc_office.py 1909: the same 6 kinds of fault as before, none on these days, "in præparatione" 123 as before. check09.py --new: what is new against D1bfinal is the Memoriae of F1 (it expects them on their old days) and F8's headings, no other.
- office_page.py on 32 of the changed days, desk and phone width: no problem. Not opened in the browser: the other changed days (most of them accents only).

Not changed though named: the Invitatory said once before the first verse (whole site, may wait).

### The 69 days changed against D1bfinal, and why
- 2027-01-14: accents (Matutinum, Vespera, Prima)
- 2027-01-15: accents (Matutinum, Laudes); F5 English of the Pretiosa (Prima)
- 2027-01-16: accents (Matutinum, Prima); first letter of the Pretiosa Gospel plain, as on the other days (Prima); small list (Sexta)
- 2027-01-17: accents (Matutinum)
- 2027-01-18: accents (Prima); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-01-20: accents (Matutinum)
- 2027-01-22: accents (Prima)
- 2027-01-23: accents (Laudes); F1 a Memoria moved with its feast (Vespera)
- 2027-01-24: F3 Psalm 94 (Matutinum); F1 a Memoria moved with its feast (Laudes); F6 blank lines between strophes (Laudes); accents (Prima)
- 2027-01-25: F1 a Memoria moved with its feast (Vespera)
- 2027-01-26: accents (Matutinum, Vespera, Prima); F1 a Memoria moved with its feast (Laudes); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-01-27: accents (Matutinum)
- 2027-01-28: accents (Matutinum)
- 2027-01-29: accents (Matutinum, Prima); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-01-30: accents (Matutinum, Prima); F8 heading (Laudes); small list (Sexta)
- 2027-01-31: F3 Psalm 94 (Matutinum); accents (Matutinum); F6 blank lines between strophes (Laudes)
- 2027-02-01: accents (Matutinum); F5 English of the Pretiosa (Prima)
- 2027-02-02: accents (Laudes)
- 2027-02-03: F8 heading (Laudes)
- 2027-02-04: accents (Matutinum, Prima); first letter of the Pretiosa Gospel plain, as on the other days (Prima); small list (Sexta)
- 2027-02-05: accents (Vespera); small list (Sexta)
- 2027-02-06: accents (Matutinum, Laudes); small list (Sexta)
- 2027-02-07: F3 Psalm 94 (Matutinum); accents (Matutinum); F6 blank lines between strophes (Laudes)
- 2027-02-10: F8 heading (Laudes); F6 blank lines between strophes (Laudes); accents (Prima); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-02-11: accents (Matutinum)
- 2027-02-13: accents (Matutinum, Prima); small list (Sexta)
- 2027-02-14: F3 Psalm 94 (Matutinum); accents (Matutinum, Prima); F6 blank lines between strophes (Matutinum)
- 2027-02-15: accents (Laudes, Prima)
- 2027-02-16: accents (Matutinum)
- 2027-02-17: accents (Matutinum, Prima, Sexta, Nona)
- 2027-02-19: accents (Vespera); F6 blank lines between strophes (Completorium); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-02-20: accents (Matutinum, Laudes, Vespera, Prima, Tertia, Sexta, Nona); F1 a Memoria moved with its feast (Vespera); F6 blank lines between strophes (Completorium)
- 2027-02-21: F3 Psalm 94 (Matutinum); accents (Matutinum); F6 blank lines between strophes (Matutinum, Laudes); F1 a Memoria moved with its feast (Laudes)
- 2027-02-23: accents (Matutinum)
- 2027-02-24: accents (Matutinum, Prima)
- 2027-02-25: accents (Matutinum)
- 2027-02-26: F6 blank lines between strophes (Completorium); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-02-27: F6 blank lines between strophes (Completorium)
- 2027-02-28: F3 Psalm 94 (Matutinum); accents (Matutinum); F6 blank lines between strophes (Matutinum, Laudes); first letter of the Pretiosa Gospel plain, as on the other days (Prima)
- 2027-03-01: accents (Matutinum)
- 2027-03-02: accents (Matutinum); F1 a Memoria moved with its feast (Vespera)
- 2027-03-03: F1 a Memoria moved with its feast (Laudes); accents (Prima)
- 2027-03-04: accents (Matutinum)
- 2027-03-05: small list (Matutinum); accents (Laudes, Prima)
- 2027-03-06: accents (Matutinum)
- 2027-03-07: accents (Matutinum)
- 2027-03-08: accents (Matutinum, Prima)
- 2027-03-09: accents (Matutinum); small list (Sexta)
- 2027-03-10: F1 a Memoria moved with its feast (Vespera)
- 2027-03-11: accents (Matutinum, Prima); F1 a Memoria moved with its feast (Laudes); small list (Sexta)
- 2027-03-12: accents (Matutinum, Prima)
- 2027-03-13: accents (Prima)
- 2027-03-14: F3 Psalm 94 (Matutinum); small list (Matutinum, Tertia, Sexta); accents (Vespera); F4 order of the Memoriae (Vespera)
- 2027-03-15: accents (Vespera)
- 2027-03-16: accents (Matutinum, Prima)
- 2027-03-17: accents (Matutinum, Prima)
- 2027-03-18: accents (Matutinum); small list (Sexta)
- 2027-03-19: accents (Matutinum, Sexta, Nona)
- 2027-03-20: English found for the prayer of S. Joseph (Laudes); accents (Completorium)
- 2027-03-21: F3 Psalm 94 (Matutinum); small list (Matutinum, Tertia, Sexta); accents (Prima)
- 2027-03-22: F3 Psalm 94 (Matutinum); small list (Matutinum, Tertia, Sexta)
- 2027-03-23: F3 Psalm 94 (Matutinum); F8 heading (Vespera); small list (Tertia, Sexta)
- 2027-03-24: accents (Matutinum); F8 heading (Laudes); small list (Tertia, Sexta)
- 2027-03-25: accents (Matutinum, Prima)
- 2027-03-26: accents (Matutinum); small list (Prima)
- 2027-03-27: accents (Matutinum, Prima)
- 2027-03-28: F7 versicle after Christus resurgens (Vespera)
- 2027-03-29: accents (Prima); F7 versicle after Christus resurgens (Vespera)
- 2027-03-30: accents (Prima); F7 versicle after Christus resurgens (Vespera)

# D2p1: April to June 2027 (22 Dec 2026) — folder /tmp/qc/out/r09a/D2p1
Base: origin/main d8be0e71 (its data/office1909 is that of D1c but for psalter/08.json). `data/office1909/2027/*.json`: 95 day files, 28 March to 30 June (dates.txt); **common.json is not changed**: every day carries its new texts itself, so the files are only copied over. `tools/` (5 files) and `tools.patch` (against origin/main). `table.tsv`: 648 changes, each with its page and all its dates and Hours. `inv09.py` + `data_live/`: see "Invitatory".
Two builds (one with another hash seed and shuffled lists) identical. After them two texts were set right in rule and day file alike and the stretch 3-25 April built again: "Audístis" (12 April), and one Memoria of an octave too many at Vespers of 11 and 12 April (the octave of a moved feast stood twice, as the day within it and as its octave day).

## Which Office on which day (calendar § XXIV n. 10, 13, 17)
7 Apr. S. Romuald; 8 S. Scholastica; 12 octave day of the Annunciation; 16 B. Nicholas; 19 B. Alvarus; 22 B. Aimo (with the Memoria of S. Valentine printed under him: § XII n. 3, "transferatur simul et Memoria"); 27 B. Villana; 7 June S. Gregory the Great; 15 S. Benedict; 16 B. Ambrose Sansedoni; 17 S. Gabriel; 21 S. Francis of Paula; 25 Stigmata of S. Catherine; 28 S. Ambrose. 26 May (S. Philip): II Vespers with his Memoria only (Ordos 1890, 1913, 1916).

## Kinds of change and their reason
- **Allelúia of Paschal time** on antiphons, versicles, short responsories, Benedicámus, and on Salve Regína and Pie Pater after the Hours (28 March to 22 May): § II; v1 p. 508, pdf 594.
- **Double Allelúia of the short responsories** outside Paschal time: § XVI n. 2, § XX, § XXII n. 2; Completorium 1911 pp. 7, 40.
- **Strophes at Prime to None and Compline** of the season and of Our Lady: v1 pdf 594, 1108, 1124.
- **Compline**: of Our Lady 4-12 April; antiphon of the Ascension 5 May, of Pentecost 15 May (v1 p. 154, pdf 240); common Compline from the eve of Trinity (v2 pdf 258).
- **Memoriae**: feasts of three lessons at the eve's Vespers and at Lauds only (§ XIII n. 6); Martyrs and Confessors in Paschal time by v1 p. 125*, pdf 1431; Rogation days v1 pp. 534-535; 30 June v2 pp. 560-562; octave of Trinity.
- **First Nocturn**: feasts of nine lessons moved into June read the feria's Scripture; on Sundays S. Paul (13 June S. Anthony, Hebrews 4: § X n. 6, v1 p. xlij, pdf 46).
- **Patronage of S. Joseph, 18 April**: one Nocturn, its own Paschal form (v1 pp. 678-681, pdf 764-767).
- **Gospel at the Pretiosa**: v1 p. 300, pdf 386 (the Gospel of Matins); 28 May to 2 June "Caro mea".
- **English**: "From the chapter, of the following: ..." instead of the Latin; 285 lines still in preparation in these months (536 before), none of them new.

## The Invitatory, said whole once before the first verse
v1 p. 1, pdf 87 (crop: D2p1/invitatory_v1_p1_pdf87.png): "Invitatorium. Veníte, exsultémus Dómino : * Jubilémus Deo salutári nostro. **Quo dicto sequitur** ℣. Præoccupémus ... **Deinde repetitur** : Veníte". Again v2 p. 207, pdf 289. Cæremoniale 1869 n. 225: "primo semel dicitur Invitatorium integrum, deinde primus Versus Psalmi, et iterum totum Invitatorium". The site began with the verse. Sure. A day on the page: D2p1/invitatory_page_2027-05-10.png.
`python3 inv09.py TREE/data/office1909 2026-11-01 2027-03-27 --write` brings it into the live days (142 with April-June already copied: only those that lack it; run twice it changes nothing; tried on a copy of origin/main, its Invitatory is the rebuild's in every day). `data_live/`: the same 144 days as my build has them, with the Invitatory and with corrected English lines besides (47 kinds, no Latin word else): instead of the script, if wanted. July to December get it with their own deliveries.
1924, only for information: the machine text of its Psalter pp. 1-2 has the same order (page not seen); the live 1954 Office shows the Invitatory twice before the first verse (3 Nov 2026). Not touched.

## Findings of others, April to June
gaps09's 40 pieces for these months: my build had made its own; compared line by line: same Latin, but for the feasts that moved (S. Scholastica lesson j, B. Nicholas, B. Alvarus), the 12 April pieces that fall away, and "nequítia" without comma at Vespers of 7 May. The faults named by revgaps no. 7 (8 and 12 April) are corrected. No piece is left "in præparatione" from 28 March to 30 June.
"Vita dum præsens vegetávit ejus." : v1 p. 122*, pdf 1428, prints the stop once, the same words on that page and on pp. 67*, 68* (pdf 1373-1374) without: taken as a slip of the press, corrected by r2 `_words`.
25 June, lesson iv "videdátur": the letter is cut off at the edge of pdf 1133; the same words whole on p. 1051, pdf 1137: "videbátur".

## For Joseph / not checked
- S. Michael, 8 May: built by the page (v1 pdf 1231-1233); his answer of 18 December was given for vol. 2.
- Where lesson v is divided when nine lessons are read as three (S. Scholastica, BB. Nicholas, Alvarus): the book does not say.
- 4 June (Sacred Heart): still marked "ex lectióne machinæ": not read by me.
- 6 of 1185 kinds of test are not met, each looked at: the test, not the day, is wrong (Compline of the Annunciation has its own antiphons; one Allelúia on 15 May, v1 p. 558; and so on).
- Ordos: only our transcriptions, the laptop is not reachable.

---
# Delivery 2, portion 1b (22 Dec, evening): 28 March to 30 June 2027 with rev09b's corrections. Folder /tmp/qc/out/r09a/D2p1b (replaces D2p1)

All 119 rows of /tmp/qc/out/rev09b/fixes.tsv are in; row by row in D2p1b/changes.tsv (where it is done, page, remark). Each was looked at on the page first.

## Where I did otherwise than proposed
- Row 65 (27 May in the Martyrology): no gap. The page stands twice in our scan, once with the slip lifted (pdf 25); the covered words are read there. (revlat found the same; the texts are now identical.)
- Rows 105-119: the notes of the margin are taken out of the text, not thrown away; they stand under the entry (apply_restore.py puts them).
- Row 87 (14 May, after Compline): not only the direction but the whole text: Psalm 69, Kyrie, Pater noster, the seven versicles, the seven prayers (vol. 1 p. 159, pdf 245).
- 30 June, Lauds ("doubtful"): "Qui vivis et regnas per omnia saecula saeculorum" IS the short ending of the prayer that begins its ending with "Qui vivis" (vol. 1 p. lxv, pdf 71); left.

## Built besides, because the book has it and it stood on no day (Joseph, 22 Dec: nothing is left out)
- The Litany of Our Lady every Saturday after the Salve Regina, with the Prose Inviolata (in Paschal time also Regina caeli), versicle and prayer: vol. 1 pp. 154-156, pdf 240-242 (tools/b09/lit09.py). 13 Saturdays here.
- The Obits of the Masters of the Order at Prime: announcement before the Commemoratio Fratrum, Psalm 129, versicle, prayer (one, several, bishop): vol. 1 pp. xxxiv-xxxvj and 27, pdf 38-40, 113 (tools/b09/obitus09.py, all 62 days of the year). 12 days here.
- Ready in the generator for the days to come: the Litany of the Saints with Psalm 69, Preces and Orations written out before every feria (pp. 156-159), "Ad Disciplinas" written out (p. 160, § XXXVIII n. 4).
- Three directions that I had cut or put in my own words are the book's again: the direction of 2 November ("Sed dicto Pater noster ..."), the page numbers of Ash Wednesday, "Et tunc loco ejus, nonum Responsorium repetatur" (§ XIV n. 2), "Si recitatus fuerit Obitus ..." (p. 27).
- Martyrology, found beside revlat's work: 25 May "incorruptum. Memoria." (p. 109, pdf 24), 24 June "aliique incendio" (p. 132, pdf 38).

## Merged into the generator
The changes of /tmp/wt-a (22 Dec, 18:17 and after): psalter words, small s in "Spiritui sancto", no asterisks in the Gloria of the Invitatory, revlat's Latin in fix/*.json and the Martyrology, acc09.py as a step of after.sh. The Martyrology is no longer touched by the accent list (its page prints fidei, filii, affixus without the accent).

## Checks
- Two builds (another hash seed, shuffled file lists): identical. 116 tests from fixes.tsv on the days (tb.py): 116 met, 0 not.
- 7 changes of order or place in the Memoriae against D2p1: only 11, 12, 15 May and 5 May, as rev09b asks (§ XXXIII n. 1-2; Ordo 1913, 5 and 6 May).
- No line newly without English. apply_la.py and apply_restore.py were tried on a copy of /tmp/wt-a with these 95 days: 130 of 171 corrections of revlat stood there already, the others were put by the scripts and are IN the delivered days; 4 cannot stand there (17 June Matins, 12 April and 1 June Prime have another lesson of the day now).
- **apply_restore.py is not idempotent**: where the old words remain inside the new ones (all pasted slips and margin notes) a second run puts them a second time. tools/lead/apply_restore.py in the folder has one line more and changes nothing on a second run (tried). Use it, also over the other days.
- tools/check/qc_office.py 1909 on the copy: no new kind of fault from me but "a psalm without its antiphon" (Psalm 129 at the Obits: right, vol. 1 p. 27).
- In the browser (office_page.py, phone and wide): 28 March, 24 April, 11, 14, 26 May, 4, 5, 20, 25 June: 0 problems.

## Not done
- The English of 285 lines of these days is still "in preparation" in my tree (most are in /tmp/wt-a now). The English of lit09.py and obitus09.py is my own (AI), as is that of the strophes in fixes.tsv.
- la_additions.json, 27 May: the slip prints "assequúti" (p. 111, pdf 25), the file has "assecúti". Left to its maker.
- The same Litany, Obits and rubrics are missing on the live days of November to March: a script follows.

---
# Delivery 2, portion 2 (22 Dec, 23:10): July, August, September 2027. Folder /tmp/qc/out/r09a/D2p2 (92 days, all texts inside each day)

Built with the generator of D2p1b (rev09b's corrections, /tmp/wt-a's changes, Litany of Our Lady, Obits of the Masters: 21 days here). table.tsv: every kind of change against origin/main d8be0e71, with page and dates.

- What rev09b's findings change here: 1 July Vespers (S. John before the Latin Gate, octave day of S. John Baptist, Octave of the Apostles: Ordo 1916, 1 July) and 16 August Vespers (B. Aemilia, octave day of S. Lawrence, Octave of the Assumption: Ordo 1916, 16 August); the rest of the Memoriae stood right.
- 885 tests from rub09, part09a, c, d: 882 met; the 3 others are 8 July (the feast has moved) and the two notes "Officium Defunctorum, in praeparatione" of 12 July and 6 September, which is the lead's own section.
- Two builds identical. The two scripts of the lead run over the days: everything stands. 1 line newly without English (30 September, Martyrology, S. Eustace: three notes of the book stood inside the old text).
- In the browser: 21 days earlier (1, 4, 5, 8, 10, 12, 17 July; 10, 11, 21, 22, 29 August; 4, 6, 9, 11-15 September; 4 February), 0 problems.
- Not checked: the English of the days beyond lines of my own; the pages of the days that no finding names.

---
# D2p1b and live0, second round (22 Dec, 23:40): rev09b's fixes2.tsv, all 22 rows (D2p1b/changes2.tsv: where each is done)

- The Obits and the Anniversaries stand at Prime of the day before, with the Martyrology of their date: "Si vero illo die mensis qui pronuntiatus est in Martyrologio, aliquis Magister Ordinis obierit, vel Anniversarium fuerit" (Caeremoniale 1869 n. 298, p. 76, read in the site's text; rev09b saw the image). My mistake. 12 days in D2p1b, 24 in live0.
- The Litany of Our Lady: short ending of Gratiam tuam; the form of Paschal time from 27 March to 15 May; its own directions of the choir (n. 1764, n. 772) through tools/office/posture.py, which is why that file is in both folders. These pieces, the Litany of the Saints, "Ad Disciplinas" and the Obits now pass finish09.py untouched, with the English of lit09.py.
- "Ad Disciplinas" never on Saturday. perfidia = perfidy (3 and 6 April, also 24 April and the lesson of S. Hermenegild). S. Pius V: "for the crushing of the enemies of thy Church" on all his days. "Familiars". The English sentence in the Latin column at the Pretiosa is out (every day).
- The chant reader's places: 17 and 18 April had the alleluia already in D2p1b; 19 April "ad nuptias Agni, alleluia: accumbit" is in now; 23 May "firmati sunt" stands (the page prints "firmat", vol. 2 pdf 252: a misprint, corrected; no note on the page).
- Checks: two builds identical; 116 tests of the first list and 8,189 of the second on D2p1b, 12,900 on a copy of the live days: met, but for "gates of hell" on 2 November, which belongs to the Office of the Dead. add09.py: 57 days and 129 with the Pretiosa sentence, nothing unplaced, a second run changes nothing.

---
# D2p2, second round (23 Dec, 00:15): 92 days, 1 July to 30 September, with the generator of D2p1b's second round
- Obits and Anniversaries at Prime of the day before (27 days); Litany of Our Lady as corrected; English of rev09b's rows.
- New find: "Lectio sancti Evangelii secundum ... Cap. ..." was missing over the Gospel of lesson vij on 31 days of the year (feasts whose proper pages gave the Gospel without its heading). The page has it each time (machine text of both volumes, page by page; the 25 Gospels with their pages stand in build.py, GHEAD9). Here: 1, 2, 5, 6, 9-12, 17 July, 12, 17 September. In April to June: 24 May, 7, 11, 14, 24, 25, 26, 29, 30 June: see D2p1b/headings.
- Two builds identical; 885 tests, 3 not met (as before); 8,239 checks of fixes2.tsv's kind: all met; 90 Gospels, none without heading.

## D2p3: 1 October to 31 December 2027 (23 December 2026)

| finding | § and page | file and line | dates |
|---|---|---|---|
| Rosary: II Vespers had the hymn of I Vespers; its own hymn Te gestiéntem gáudiis, its chapter; chapters headed "?" and "Ecc1i."; heading of lesson viij; virginitátis | vol. 2 pp. 826-837, pdf 908-919, all pages read | r2_rules.json, Festivitas SS. Rosarii | 2, 3 Oct |
| octave day of the Rosary (Memoria): its antiphons, "in præparatione" till now | pp. 837-838, pdf 919-920 | build.py feast_common (movable octave day with ut_in_festo) | 9, 10 Oct |
| All Saints, II Vespers: a Memoria of its own octave, taken out | pp. 936-937, pdf 1018-1019 (none printed); § XXI | build.py, animarum9 | 1 Nov (the same stood live on 1 Nov 2026) |
| Dedications: antiphons of Lauds from the Common read by eye, and repeated after each psalm | pp. 20*-21*, pdf 1134-1135 | r2_rules.json _common ded | 12, 18 Nov |
| B. Zedislava: whole Office (common, first Nocturn, homily, prayer, lessons iv-vj, English) | pp. 1018-1019, pdf 1100-1101 | r2_rules.json | 23 Dec (moved from 28 Nov, Sunday) |
| headings of lessons that the eye files left out (book of Scripture, Father and sermon, source) | each with its page in r2_rules.json _heads (86) | build.py lesson9r | Oct-Dec in the days; Apr-Sept (69 headings) by heads/add_heads.py |
| accents: words of three syllables without accent | the rule of acc09.py; 250 forms added | r2_rules.json _accents | whole year |
| Memoriae carried with a transferred feast (S. Petronilla 10 Nov, SS. Marcellinus and Peter 1 Dec, S. Pudentiana 11 Sept, S. Valentine 22 Apr, S. Timothy 3 Mar): checked, RIGHT | § XII n. 3, pdf 49; § XXIV n. 10, pdf 58 | - | - |

Not done, listed: 10 Nov Anniversary of the Brethren and Sisters stands as a note (the Office of the Dead is the lead's section). 10 Nov 2026 (past) Matins lesson i mixes the Gospel and homily of the Common with Romans 8; 17 Dec 2026 (past) lessons i-ii give the blessing twice.
The asterisk at "Lectio j. *", "Lectio iv. *", "Lectio vj. *" of the feasts of 21 March to 4 April (vol. 1 pdf 1076-1078, 1129, 1139): no explanation found in the book; without effect in 2027, these feasts being kept outside Lent and Paschal time.

Checks of D2p3: two builds identical (second hash seed, shuffled lists); 858 tests of rub09, part09a, c, d: 850 met (6 name a day from which the feast has moved, 1 test was wrong itself, 1 is the note of 10 Nov); 8,181 tests of Obits, Litany, Ad Disciplinas; 87 Gospels all with heading; no line without English except the note of 10 Nov; qc_office: the faults of the two Dedications gone, no new kind; browser 9 days, 3 groups, problems 0. Not done: the whole read word by word beside the page (read whole: the Rosary; the rest by the eye files of earlier readers).

heads/add_heads.py TREE --write: for the days 23 Dec 2026 to 30 Sept 2027 (live0, D2p1b, D2p2): 69 headings of lessons, 10 of Gospels (it takes the place of D2p1b/headings), 447 pieces with accents, English of 6 lines (31 Dec, 18 and 22 Feb, 3 Mar, 5 May, 30 Sept). A second run changes nothing. Later rebuilds give the same from r2_rules.json (_heads, _accents, _en).

## Rubrics read from the pages that stood on no day (23 December 2026)

Count over the finished days (live0, D2p1b, D2p2, D2p3): 1,539 rubrics stand in tools/b09/fix/*.json, 1,357 of them on no day (some twice in the files). Now:
- 237 placed, 258 places, by rubrics/add_rubrics.py TREE --write (table rubrics09.json: dates, Hour, place, Latin of the book, my English, page). They are notes of the "Full rubrics" view; one is always shown: 24 June, Lauds, "Ultima verba hujus Antiphonæ, scilicet Benedíctus Dóminus Deus Israel. hodie omittuntur in Cantico Zacharíæ ..." (vol. 2 p. 541, pdf 623 [img]), because it changes what is said.
- 1,116 not placed, each listed with its reason in rubrics/not_placed.tsv: 637 only name a piece or its page, and the piece itself stands on the day; 158 belong to the Commons; 104 are for a case or season that does not occur 23 Dec 2026 - 31 Dec 2027; 104 are a reader's own note; 71 votive and daily Offices (none on any day of 2027); 26 of the rites; 16 of the Office of the Dead.
The Latin is as the earlier readers took it from the page; I saw again on the page only that of 24 June. General rubrics of the Sunday printed at the first Sunday after the Octave of the Epiphany stand on 20 June, the first Sunday in 2027 whose Office is of the Sunday in ordinary time.
The mark "(Sanctorale in præparatione)" stood in the title of 21 Sundays and ferias of 2027 and is no longer true: taken out of build.py, and out of the days by heads/add_heads.py.
Browser for the rubrics: 9 days, 3 groups, problems 0; in the normal view they do not show and leave no empty box (seen 20 June Lauds in both views).

## For Joseph (left open)
1. S. Michael on 8 May by vol. 1 pdf 1231-1233, against the answer of 18 December.
2. Which Simplex feasts give up their day when Duplex feasts find no free day (§ XXIV n. 17).
3. The Office of the Dead on the four Anniversaries in the 1909 Office (4 Feb, 12 July, 6 Sept, 10 Nov).
4. Whether the 637 directions that only name a piece or its page shall also be printed on the days.

## R4: the second reader's rows (rev09c, part A), and the Office of the Dead (23 December 2026)

| finding | § and page | file | dates |
|---|---|---|---|
| S. Francis of Paula: lessons j-iij were Proverbs 4, which the page gives only "Tempore Quadragesimæ"; now 1 Kings 16, the Scripture of the feria, with its heading; the responsories stay those of the Common, since the page orders no others | vol. 1 p. 1042, pdf 1128 [img]; vol. 2 p. 226, pdf 308 [img]; § X nn. 5-8, pdf 45-46 [img] | r2_rules.json _noct1 (k: quad), _feria pt3-1; R4/4_june21.py | 21 June |
| the same direction on other feasts: every feast that is kept in 2027 on another day than its own, and every "Tempore ..." or "In Quadragesima" over a Nocturn (vol. 1 pdf 1036, 1046, 1048, 1054, 1128, 1174; vol. 2 has none): no other is wrong | those pages | - | - |
| accents wrongly put by the table: Maii (nine days), prædicent (3 June), Eadem (19 Aug), innumeraque (25 May), debitaque (19 July): taken back. 17 Aug prints "Máii" and keeps it (vol. 2 p. 707, pdf 789 [img]) | fixes.tsv rows 1-4 | r2_rules.json _accents; R4/heads.json undo | as named |
| headings: S. Romuald, S. Hermenegild, S. Anthony; Gospel of 8 Sept; homily of S. Hilary "Congregátis ígitur" | vol. 1 pdf 978, 1174; vol. 2 pdf 609, 844, 1179 | r2_rules.json _heads, _homsrc; build.py GHEAD9; R4/heads.json | 7, 15 April, 13 June, 8 Sept, 11 July, 20 Oct, 6 Nov |
| the source printed after the Father's name: the 21 days of fixes.tsv, and ten more found by a search of the whole year (27 Dec 2026, 26 and 27 Dec 2027, 13 Nov, 8, 9, 10, 13, 15, 21 Dec). 16 Oct (S. Bruno, vol. 2 pdf 565) prints none | each with its page in R4/heads.json, sources | r2_rules.json _homsrc | 34 places |
| 24 June, lesson vij: no "In illo témpore:" | vol. 2 pdf 622 [img] | r2_rules.json, Natívitas S. Joánnis Baptístæ | 24 June |
| Office of the Dead on the four Anniversaries, a section of its own after Compline; all rubrics of pp. 174*-193*; the prayers in the order of the page (for one dead; on every Anniversary; in the ordinary Office), what does not touch an Anniversary in "Full rubrics" | vol. 1 pp. 174*-193*, pdf 1480-1499 [img of 1480, 1481, 1483, 1484, 1487, 1492, 1497-1499 seen by me; the rest read by revgaps] | build.py dead9, finish09.py, fix/defunctorum09.json; R4/5_dead.py | 10 Nov 2026; 4 Feb, 12 July, 6 Sept, 10 Nov 2027 |
| the notes "(Officium Defunctorum, in præparatione)" are out | - | build.py comm_eye9 | the same |
| older English that came back with D2p2 and D2p3 (580 pieces, 155 days) replaced by the English that stood approved in the tree before | - | R4/later/1_en_keep.py (used inside D2p2, D2p3) | July to December |
| 30 Dec 2027, Vespers: the antiphon of S. Silvester was not repeated after the Magnificat | vol. 1 p. 222, pdf 308, sends to his I Vespers | build.py (nat-1230); R4/later/6_small.py | 30 Dec 2027 |

Delivery R4 (over origin/main v640): `bash R4/run_r4.sh TREE`, then tools/office/posture.py 1909. It touches 171 days: 10 Nov 2026, 23 Dec 2026 to 30 June 2027, and in the second half only 12 July, 5 and 6 Sept, 10 Nov (Office of the Dead, note taken out). July to December get their headings, sources and rubrics inside D2p2 and D2p3. A second run changes no text.
Tested on a copy of v640: 52 headings, 12 sources of homilies, 12 headings of Gospels, 254 pieces with accents, 196 rubrics placed, none without place; posture.py changes nothing after it; qc_office: no new kind of fault, 5 marks "in præparatione" fewer (the one rubric "always shown" more is that of 24 June, the "Alleluia in one only" on 7 Jan is a misreading of a rubric); browser: Office of the Dead on 4 Feb and 12 July in both views, Lauds 12 and 13 July, Matins 21 and 24 June: no empty box, no mark left, the button "Office of the Dead" only on its days.
Not done: the rubrics of rubrics09.json are still laid by the script, not by the generator.
The whole year (23 Dec 2026 to 31 Dec 2027) built anew with the tools of R4 and set beside the finished days, line by line, without regard to accents and points: nothing differs but the verses of hymns that apply_la.py puts in order, 14 misprints of the machine that it corrects (3, 5, 12, 15, 20 March), and the three headings of 24 April (S. Corona spinea), now in fix/fills_r3.json.

## R4 after the second reader (rev641), 23 December, commit in /tmp/wt-c1
All rows of fixes.tsv that begin with B, seen on the pages named there (pdf 290-297 of vol. 2, 374, 375, 385, 389, 1480-1499 of vol. 1; Cæremoniale nn. 640, 1976-1978):
- Office of the Dead: English whole on the five days, the day files equal to fix/defunctorum09.json letter by letter after the whole chain; the notes of the choir by nn. 640 (Anniversaries), 1976, 1977b, 1978c, 1978d; those of All Souls (nn. 1685, 1686) out; "familiars", "the gate of hell", "Canticum Ezechiæ Regis"; the prayers in the lead's exact English.
- 3_add_rubrics.py: "<" (before a piece) and "piece||line" (inside a piece); a rubric laid by it is never taken for a place. 34 rubrics moved; 15 that belong to no day of 2027 stand in not_placed with the reason; 9 May out.
- 20 June: the rubrics now come from the Sunday's own pages, vol. 2 pp. 208-215 (34 of them), not from vol. 1 pp. 298-303.
- 15 January: the three lessons of 1 Corinthians 6 under their rubric (vol. 1 pp. 288-289), English Douay-Rheims.
- "Novem Lectiones." a rubric on 9 Nov 2026 and 3 Feb 2027; 11 July, 5 Sept, 9 Nov 2027 come with their deliveries.
The tools of the laying stand in tools/b09/lay (run_r4.sh).
Not right in the reviewers' lists: 17 August "Máii" (rev09c row 91): the page prints the accent (vol. 2 p. 707, pdf 789, seen at 330 dpi).

## D2p2 after the second reader: 1 July to 30 September 2027 (commit 3aa8ee59 in /tmp/wt-c1, on R4 3a7e2d58)
The rows are those of /tmp/qc/out/rev09c/fixes.tsv (his page stands there); each was seen on the page before it was built. The rule for each stands in tools/b09/build.py or finish09.py with its page.

| rows | what now stands | page | dates |
|---|---|---|---|
| 9, 10, 22-31 | headings of the Gospel and the source after the Father's name | vol. 2 pdf 533-875, 1179 | 1, 2, 5, 6, 9-12, 17 July, 8, 17 Sept |
| 35-41 | the proper antiphons of II and III Nocturns; S. Laurence psalms 10, 16, 20 | vol. 2 pdf 672-673, 759-762, 783-784, 812-813, 822-823, 832-835 | 9 July, 10, 16, 28, 30 Aug, 4 Sept |
| 42-48, 59, 60 | II Vespers with the hymn (and ℣.) of I Vespers, where the page so orders | vol. 2 pdf 554, 666, 676, 700, 722, 787, 815, 825, 836 | 6, 9, 10, 22 July, 1, 16, 28, 30 Aug, 4 Sept |
| 52 | Quicumque on the Sunday within the octave of SS. Peter and Paul | vol. 1 p. 29, pdf 115 | 4 July |
| 53, 61 | Name of Mary: Sub tuum at both Complines; Solemnitas tua at II Vespers | vol. 2 pdf 850, 855 | 11, 12 Sept |
| 54, 64, 65, 75-78 | order of the Memoriae; no Responsory at first Vespers of an octave day; antiphons and ℣℣. of the Memoriae within octaves | § XXXIII n. 2, § XXXII n. 6; vol. 2 pdf 661, 832, 870, 871, 826; vol. 1 pdf 1381, 1401 | as in fixes.tsv |
| 73, 83, 84, 86, 87 | the approved English kept wherever the Latin has not changed (lay/1_en_keep.py) | data against data | the whole quarter |
| 91 | "Maii", "éadem", "Eadem" as printed; but 17 August keeps "Máii": there the page has the accent | vol. 2 p. 707, pdf 789 | 11 Sept |
| Pretiosa | Anniversaries announced the day before the day they are kept | vol. 1 pp. 174*-175* | 11 July, 5 Sept |
| Office of the Dead | the section after Compline | vol. 1 pp. 174*-193* | 12 July, 6 Sept |

Checks: rowcheck.py, 38 tests of his rows, none unmet; no missing text, no empty row, no line without English in the quarter; days outside the quarter unchanged but for one accent (16 Oct 2027, "éadem"); 90 Gospels with their heading; after.sh and en_in.py run again: nothing changed; qc_office: no new kind of fault ("a psalm without its antiphon" 36 to 63 is the De profúndis announced for the dead, which has none), marks "in præparatione" 71 to 36; browser: 4, 9 July, 10, 16 Aug, 5, 6, 8, 12 Sept, no empty box. Table of differences: D2p2r/table.tsv.

## D2p3 after the second reader: 1 October to 31 December 2027 (commit in /tmp/wt-c1, on D2p2)
Every row of rev09c for these months was seen on its page before it was built, and tested by script one by one: D2p3r/rows.tsv (30 rows: 49-51, 55-58, 62, 63, 66-72, 74, 79-82, 84-92; all met; 19 of them of weight A). Table of differences to the D2p3 he read: D2p3r/table.tsv.

Found and corrected beyond his rows:
| finding | page | file | dates |
|---|---|---|---|
| ℟. ix Libera me: the two repetitions "Quando cæli. usque ad Dum véneris. exclusive." ran on over "Dum véneris"; now they end at "et terra." | vol. 2 pp. 941-942, pdf 1023-1024 [img] | finish09.py (mark U+2064), r2_rules.json _r9def | 2 Nov |
| "℟. Deo grátias." was wanting after the close of the Prophets | vol. 1 p. 295 | finish09.py; lay/6_small.py | 4, 17, 19, 20, 23, 24, 26 Nov |
| Dom. iv of Advent: "Si vero hodie non evenerit" stood without the sentence it answers, "Quando Vigilia Nativitatis Domini hac Dominica evenerit, fiat Officium ut notatur infra in Rubrica pag. 198." | vol. 1 p. 188, pdf 274 [img] | lay/rubrics09.json | 19 Dec |
| four rubrics stood after the piece they order, now before it | vol. 2 pdf 945; vol. 1 pdf 787 [img] | lay/rubrics09.json | 10 Oct, 2, 6, 7 Dec |
| words in capitals after a drop initial (IN, POTEST, SIGNA, FILI, DOMINUS, VIDI) | typography of the print | finish09.py | 3, 6 Dec 2027; 12, 18 Nov, 3, 9 Dec 2026 |
| Martyrology English of 26 Nov: a note twice, the answer lost. Cause: the live English of that day was already shifted by one line, and 1_en_keep.py takes the Martyrology as one piece; it now refuses a piece whose lines do not answer line for line, and 6_small.py repairs it | - | lay/1_en_keep.py, lay/6_small.py | 26 Nov |
| the transfers of § XXIV n. 17 were reckoned for the last year of the build only, so that a build reaching into 2028 gave 2027 other seats; now each year by itself | vol. 1 p. liij, pdf 59 | build.py effective_calendar | (no change in 2027) |

Checks: no missing text, no empty row, no line without English in the quarter; 88 Gospels with their heading; after.sh and en_in.py run again change nothing; qc_office: no new kind of fault ("Dóminus vobíscum without the choice" 2 to 4 is Christmas Lauds, now as in 2026), marks "in præparatione" 36 to 18; browser: 11, 31 Oct, 4, 10, 26 Nov, 18, 19, 25 Dec, no empty box.
Still wanting (seen by a new comparison of the machine text of the pages with all days, rubcov.py): general rubrics of the temporal and of the feasts that stand on no day, about 25 for October to December (e.g. vol. 1 pdf 269, 273, 274, 790, 814, 820, 833, 840, 857, 863; vol. 2 pdf 393, 933, 936, 943, 949, 954, 1020, 1027, 1080, 1084) and others for the rest of the year (vol. 2 pdf 298, 299, 347, 348, 363). To be read on the page and placed: next job, if the lead agrees.

### For Joseph (open at the end of D2p3)
- S. Michael, 8 May: how it is kept beside the Offices of that week (see D2).
- Which feasts Simplex give up their day to an impeded Duplex, § XXIV n. 17 (vol. 1 p. liij): the book does not say; built in 2027: 27 April and 1 July (simple octave days), 19 October (S. Peter of Alcantara) and 13 November (S. Didacus), after the Ordos of 1890, 1913, 1916.
- About 637 directions of the book that only name a piece ("Psalmi ut in Psalterio, pag. 4") are not printed, since the piece itself stands in its place. Are they wanted too in "Full rubrics"?
