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

