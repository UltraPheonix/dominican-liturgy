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
