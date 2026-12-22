# chk09: independent check of the 1909 Office (22 Dec 2026 to 31 Dec 2027)
Read-only. Books: Breviary of 1909 (v1 = pars prior, v2 = pars posterior; "pdf" = page of the pdf), its "Mutanda et addenda" (v1 pdf 1560 / v2 1368), Ordos 1913 and 1916. Nothing of 1924.
Site read: /tmp/wt-live (v615, 73c0446e). Script: check09.py (this folder).

## 1. Rebuild test of the 1909 builder: PASSED
In a scratch worktree at origin/main 73c0446e, `B9_FROM=2026-11-01 B9_TO=2027-12-31 tools/b09/build.py` three times: PYTHONHASHSEED 0; 12345 with os.listdir/glob.glob shuffled; 777. 447 files each,
**0 differ** (sha256 of every file). `finish09.py` on two copies (seeds 0 and 4242 + shuffle): 0 differ. The build writes nothing into the worktree (git status clean).
But the full pipeline from scratch (build.py, finish09.py, fill09.py, en_in.py, after.sh 1909, in my scratch copy) gives **1,038 gaps "in præparatione" against 148 on the live site**: 890 pieces that are live today stand only in the day files
and would be lost by a rebuild that is taken over whole (hymns of Apostles 25 July M V, versicles 184, antiphons 211, short responsories 106, Pretiosa Gospels 69, prayers 67, hymns 51, lessons 35, Martyrology 23, chapters 17). Known in kind (FIXBRIEF, NOW.md § 4), now counted: `/tmp/chk09/gaps.py`.

## 2. New errors found (not in rub09, part09a/c/d, xmas09), soonest first

**N1. Matins, second and third Nocturn: the antiphons printed for the feast are replaced by those of the Common. A, CONFIRMED [page images seen]. Live site and builder alike.** (checkN.py)
The site has the proper antiphons of the first Nocturn, then falls back to the Common. Six antiphons each day:
| day | II Nocturn, book | III Nocturn, book | site | page (v2) |
|---|---|---|---|---|
| 9 July 2027, SS. John O.P. and Companions | Habitábunt in tabernáculo Dei / Dóminus pars hereditátis eórum / Ascéndent in montem Dómini | Oculi Dómini super justos / Juxta est Dóminus iis / Dóminus virtútum nobíscum | Dabo Sanctis meis / Sanctis, qui in terra / Sancti, qui sperant; Justi autem / Tradidérunt / Ecce merces | pdf 672-673, pp. 590-591 |
| 10 Aug, S. Laurence | Beátus Lauréntius orábat / Beátus Lauréntius dixit: Mea nox / Dixit Románus ad beátum Lauréntium | Strinxérunt córporis membra / Igne me examinásti / Interrogátus te Dóminum | Fílii hóminum / Scuto bonæ / In univérsa; Justus Dóminus / Habitábit / Posuísti | pdf 759-762, pp. 677-680 |
| 16 Aug, S. Hyacinth | Constituísti eum Dómine singuláriter / Intendébant turbæ / In signis et prodígiis | Divíni verbi sémine / In virtúte tua Dómine / Innocens mánibus | Invocántem / Læténtur / Dómine Dóminus; Dómine iste Sanctus / Vitam pétiit / Hic accípiet | pdf 783-784, pp. 701-702 |
| 28 Aug, S. Augustine (and 4 Sept, octave day) | Verúmtamen primam / Inde, ubi tempus / Nec satiabátur | Flebat autem ubérrime / Voces ígitur illæ / Adjúnctus inde Nebrídio | the same Common | pdf 812-813, pp. 730-731 |
| 30 Aug, S. Rose of Lima | Omnis glória Rosæ / Adjúvit Rosam / Fundaménta Rosæ | Surgénte Rosa / Exsúltet terra / Moveátur mare | Spécie tua / Adjuvábit eam / Læva ejus; Dum esset rex / Hæc est, quæ nescívit / Hæc est Virgo | pdf 822-823, pp. 740-741 |

**N2. 10 Aug 2027, S. Laurence, III Nocturn: wrong psalm. A, CONFIRMED [img].** Site Psalms 10, 14, 20; the page prints Psalms 10, **16** ("Exáudi Dómine justítiam meam"), 20 (pdf 760-761, pp. 678-679). Ordo 1916, 10 Aug: "In Mat. 8us Ps. ppr."
All other psalms printed by number or first words on the feasts' own pages (235) are said on their day and Hour (checkP.py).

## 3. The calendar worked out from the book alone (cal09.py; cal09.tsv = the Calendarium of both volumes, compared by machine with the book: every name and rank agrees but 19 Oct, Simplex)
**Validated on the printed Ordo of 1913:** my engine gives the same feast on every day of that year, transfers included (339 of 362 by machine; the other 23 looked at: feasts of the Polish province, or the same feast under another spelling;
one real difference: S. Francis of Paula of 2 April, which that Ordo leaves out).
What the Ordos of 1913 and 1916 show and the site's builder must do: order of arrival, Duplex and Totum Duplex mixed (§ XXIV n. 13); only Apostles and Saints of the Order go before the others (SS. Philip and James of 1 May on 21 May, S. Antoninus of 10 May on
3 June 1913, before B. Sibyllina, Duplex, waiting since 18 March); when the year has too few free ferias, Simplex octave days and Simplex feasts are given up (§ XXIV n. 17).
**23 Dec 2026 stays S. Dominic of Silos: CONFIRMED** (closes rub09 item 10b). 2026 is 6 ferias short; with 6 to 8 seats of § XXIV n. 17 every feast that waited since spring has its day, and the last free feria falls to the last that came.

**2027 with the "Mutanda" (Holy Name 17 Jan, B. Francis de Capillas 15 Jan, Apparition 11 Feb, Espousals 20 Feb, B. Zedislava 28 Nov): the table for the fixer.** Fixed days: natives as in cal09.tsv; transferred:
27 Feb Commem. of the Passion; 3 Mar S. Antony (17 Jan); 11 Mar B. Marcolinus; 13 Mar B. Margaret of Hungary; 15 Mar S. Peter Nolasco; 16 Mar S. Andrew Corsini; 20 Mar Compassion; 5 Apr Annunciation; 6 Apr S. Vincent Ferrer (octave day 13 Apr); 7 Apr S. Romuald;
8 Apr S. Scholastica; 16 Apr B. Nicolaus Palea; 19 Apr B. Alvarus; 22 Apr B. Aimo; **27 Apr B. Villana (octave day of S. Agnes)**; 7 June S. Gregory; 15 June S. Benedict; 16 June B. Ambrosius; 17 June S. Gabriel; 21 June S. Francis of Paula; 25 June Stigmata of S. Catherine; 28 June S. Ambrose;
**1 July S. John before the Latin Gate (octave day of S. John Baptist)**; 8 July B. Albert of Bergamo; 10 July Conversion of S. Augustine; 17 July S. John Nepomucene; then
| | choice A: 20 July, 3 Aug given up | choice B: 22, 27 Sept given up |
|---|---|---|
| 20 July / 3 Aug | B. Andreas Abellonius / S. Peter Celestine | S. Margaret / Finding of S. Stephen keep their days |
| 9 / 11 / 13 Sept | B. Columba / S. Servatius / B. Louis de Montfort | B. Andreas Abellonius / S. Peter Celestine / B. Columba |
| 22 / 27 Sept | SS. Maurice / Cosmas keep their days | S. Servatius / B. Louis de Montfort |
Both: 16 Oct BB. Petrus Sanz; 20 Oct B. Maria Bartholomaea; 25 Oct BB. Guillelmus; 27 Oct B. Jacobus Salomonius; 10 Nov BB. Alphonsus Navarrete; 1 Dec BB. Sadoc; 9 Dec Translation of S. Peter Martyr; 11 Dec S. Norbert; 14 Dec B. Joannes Massias; 17 Dec B. Joannes Licius; 23 Dec B. Zedislava.
Why: with the moves four Duplex feasts have no free feria in 2027 (S. Norbert, B. Massias, B. Licius, B. Zedislava). § XXIV n. 17: "transferri debent primo in dies Octavas Simplices, deinde in festa Simplicia". There are just two such octave days without a feast (27 Apr, 1 July); the book does not say
which Simplex feasts. **For Joseph** (or the lead): A or B. The Simplex that yields has a Memoria (§ XXXII n. 3) unless a free feria follows within fifteen days (§ XIV n. 6): none does.
Also: § XXIV n. 16 gives the homily of an impeded Sunday the first claim on a free feria; the Ordos of 1913 (16, 18, 19, 22 Apr, 17 July) and 1916 give the feria to the waiting feast. I followed the Ordos, as the site does.

**N4. Second Vespers: the hymn (and twice the versicle) of the Common instead of the feast's, volume 2. A, CONFIRMED [img].** (part09c A4 named some of these days "book not opened"; 22 July is new.) Rubric each time "Hymnus ... ut in j. Vesperis". (checkV2.py)
| Vespers of | book | site | page (v2) |
|---|---|---|---|
| 4 June 2027, Sacred Heart | Quicúmque certum quǽritis (printed out) | Deus tuórum mílitum | pdf 470, p. 388 |
| 9 July, SS. John and Companions | Mártyrum virtus; ℣. Ora pro nobis beáte Joánnes | Sanctórum méritis; ℣. Lætámini | pdf 676, p. 594 |
| 22 July, S. Mary Magdalen | Lauda mater Ecclésia | Hujus obténtu, Deus alme | pdf 700, p. 618 |
| 16 Aug, S. Hyacinth | In hoc Hyacínthi júbilo | Iste Conféssor | pdf 787, p. 705 |
| 28 Aug, S. Augustine | Magne Pater Augustíne | Iste Conféssor | pdf 815, p. 733 |
| 30 Aug, S. Rose | Tellúris omnes íncolæ | Virginis Proles | pdf 825, p. 743 |
| 10 Oct, S. Louis Bertrand | Dum Ludovíci glória; ℣. Ora pro nobis | Iste Conféssor; ℣. Amávit eum | pdf 962, p. 880 |
| 15 Oct, S. Teresa | Regis supérni núntia | Virginis Proles | pdf 974, p. 892 |
| 25 Nov, S. Catherine V.M. | Catharínæ collaudémus | Virginis Proles | pdf 1095, p. 1013 |

**N3. Preces missing at Compline of three Saturdays: 30 Jan, 19 June, 26 June 2027. A, CONFIRMED** (rub09 had it as SUSPECTED). A Simplex has Preces "in Completorio utriusque diei" (§ XIV n. 4); the solemnity of Sunday begins only at Matins (§ III n. 1), so § XXXIX n. 4
("nisi in Dominica die") does not reach the Saturday evening; Ordo 4 Jan 1913, a Saturday of three lessons before a Sunday: "In Comp. Preces". The site itself does it rightly on Saturday 2 Jan 2027. (checkG.py)

**N5. 20 March 2027, Compassion of Our Lady, first Nocturn: the third psalm is missing. A, CONFIRMED [img].** Site: Psalms 6 and 12 only (eight psalms in all). Book: Psalms 6, 12, **30** with the antiphon "Defécit in dolóre vita mea: et anni mei in gemítibus" (v1 pdf 750-751, pp. 664-665). (checkC.py: the only nine-lesson Office of the whole year with fewer than nine psalms.)

**N6. 9 June 2027 Vespers, Memoria of BB. Diana, Caecilia and Amata:** ℣. "Diffúsa est grátia"; should be "Ora pro nobis beáta Diána cum Sodálibus tuis": "Prædictus ℣. dicatur etiam ante Laudes et in ij. Vesperis" (v2 pdf 601, p. 519 [img]). B, CONFIRMED.

**N7. 3 July 2027 Vespers (B. Mark of Modena, Duplex, Saturday in the solemn octave of SS. Peter and Paul): the Memoria of the octave of the Apostles is missing;** the site has only the Sunday and the Visitation. It stands on 2 and 4 July, and at Lauds of 3 July.
§ XXXII n. 3 ("Memoria de Octava Solemni ..., si de ipsis non fiat Officium"), before the Sunday (§ XXXIII n. 1). Ordo 1 July 1916, the same evening: "V. seq. m. pr., oct. d. S. Joan. Bapt., Apost. et Dom." A, CONFIRMED (rule and Ordo). (mem09.py)

## 4. What passed (live site v615; "rebuild" = the builder of origin/main through the whole pipeline)
**22 Dec 2026 to 13 Jan 2027: no error left by any of the twelve tests.** Every place they point at was looked at: 1 January's texts from the lost pages (known; its ℟. i-iii also stand on v1 pdf 326-327, the vigil on a Sunday, which prints ℟. iv-ix word for word as the Circumcision has them),
special cases printed on the page (Innocents, vigils, Vespers in the Christmas octave as in the Ordo of 1913).
| test (check09.py) | right | what it showed |
|---|---|---|
| CAL, the feast of each day | 314 of 344 | the 30 are rub09 item 8, 10; § 3 above has the final table |
| VESP, whose Vespers | 349 evenings compared | wrong only 30 Jan, 29 Apr and 14 May (rub09 14; still open in the builder). The other places it points at are vigils and octaves with a prayer of their own, looked at one by one |
| MEM, Memoriae Lauds and Vespers | 540 evenings and mornings | known: rub09 9, 22, 23, 28, 31; part09a A7; part09d A1, A18; new: N7 |
| GEN, Preces, Te Deum, Quicumque, number of lessons, double Alleluia | rebuild 2,809 | the builder now has rub09 items 2, 3; still open there: items 6, 13, 19, 20 (2 Feb); new: N3 |
| COUNT, psalms, antiphons, versicles, lessons, responsories per Nocturn | 373 of 375 | 18 Apr (rub09 13); new: N5 |
| PLACE, 85,899 pieces on their pages | all but the known | no piece of a wrong feast, Common or week beyond part09c A1, A2, A4, A6, part09d A4, A5, A23 |
| HOUR, 14,415 pieces under their Hour | all | nothing |
| NOCT, 675 printed Nocturn antiphons | | new: N1; known: 1 July, 11 Oct |
| PSALM, 235 psalms printed on feasts' pages | | new: N2 |
| RESP, 2,754 responsories with their printed number | all | the 31 pointed at are misread numbers or the numbers of the votive Office |
| CUES, 985 chapters, hymns, versicles, antiphons named by the page | | known: part09c A1, A2, A4; new: N4 |
| SCRIP, Scripture of the day | 14 read, all of the right week and day | the 64 days of rub09 item 39 read the Common; scripture_2027.txt gives what is due each day, with the page |

## 5. For Joseph
Which two Simplex feasts give up their day in 2027 (§ 3 above, choice A or B). The book says "deinde in festa Simplicia" and no more.

## 6. Not checked
- Open by the rubrics: S. Philip Neri, 26 May 2027, has no Vespers at all (25 May: the Translation of S. Dominic, which has no other; 26 May: Corpus Christi). § XXV n. 3-4 wants one for each and cannot be kept for both; the site keeps the first, as n. 3 says.
- The words letter by letter, the English, chant, choir notes. The order of the Memoriae at Vespers (only at Lauds). Matins of Paschaltide feasts piece by piece (only counts, order of lessons, pages).
- The four moved feasts and B. Zedislava themselves (not built yet). S. Joachim, Holy Name of Mary, Patronage (not built yet).
- Triduum, Easter and Pentecost weeks: pages and counts only. The Little Office, the Office of the Dead beyond its pieces.
- Which feasts are not on the day of death (part09c A10).

## 7. How to run it again after a correction
`python3 /tmp/qc/out/chk09/check09.py FOLDER --ref /tmp/wt-live/data/office1909` (1 min 40 s): per test the faults GONE and NEW; the lines in /tmp/chk09/check09_*.txt. With `--new` when the four feasts are moved.
