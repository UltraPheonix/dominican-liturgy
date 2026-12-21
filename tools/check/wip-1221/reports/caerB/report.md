# caerB: the Cæremoniale of 1869, ceremonies proper to seasons and feasts, against both Offices (21 Dec 2026)

Articles p4c1a1 to p4c1a7, p4c2a7, and p4c2a1 where a procession belongs to an Hour. All 708 paragraphs are in ledger.tsv, one line each.
"1954" = the Office of 1924, "1909" = that of 1909. [img] = seen on the page of that Breviary; [text] = its machine text. Scripts: work/ (lib.py, g.py, sk.py, q2.py).
Things already in rub09, rub54, xmas09, xmas54, options, part09a/c/d or part54a are only pointed to in the ledger.
Pages 460-461 of the book: the text has nn. 1571-1573 (p. 460-461) complete.

## A. Wrong or contradictory (dates from 21 December on; past ones named)

**1. Compline in Lent: no kneeling at "Quos sánguine mercátus es". B, CONFIRMED.**
- 1954: 40 Complines, 13 Feb to 24 Mar 2027. 1909: a rubric "Ad hunc Vers. genuflectatur" stands on 34; missing on 19, 20, 26 Feb, 5, 12, 20 Mar.
- N. 1392: "ad illa verba Quos sanguine mercatus es, Fratres in Choro genua flectant"; n. 770 the same. Cause: posture.py line 130 does not know these words.
- Note, choir, at the head of the hymn or before the strophe Defénsor noster: "Ad verba Quos Sánguine mercátus es genua flectunt. ⟨1392⟩"

**1b. "Média vita": nothing on its verse. missing-note, both.** 27 Feb to 12 Mar 2027 (1909 to 13 Mar).
- N. 1396: "Ad Versum autem sedeat Chorus, qui cantetur ab uno cui injunctum fuerit, in medio Chori"; n. 656.
- Before ℣. Ne projícias: "Versum cantat unus, in medio chori; ceteri sedent. ⟨1396⟩" (The verse itself is lost in 1909: part09a A5.)

**2. The solemn lessons of the Martyrology (Prime). B, CONFIRMED.**
- 24 Dec 2026 and 2027, **1909**: no choir notes, and the two rubrics of the book ("hic altiori voce", "Prosternant se fratres") show only with full rubrics, also to one praying alone. 1954 has them right.
  N. 1347: "facto signo a Prælato, surgant; et ipse Cantor ... cantet Lectionem ... Postquam dixerit Factus Homo, Conventus prosternat se ... et ipsis sedentibus, Cantor prosequatur". **Due in three days.** Remedy: the three notes of 1954 and flag c.
- Annunciation, **1909**: announced on 24 March 2027 with no venia. The feast is kept on 5 April, so the lesson belongs on 4 April, with the venia, and must be left out on 24 March.
  N. 1633b: "Si vero transferatur ad Feriam II. post Octavam Paschæ, tunc prædicta Lectio Martyrologii cum solemnitate pridie hujus diei erit transferenda". Ordo 1913, 30 March (same case): "Hodie in lectione Martyrologii præmittitur lectio de Annuntiatione, et habetur solemne Capitulum."
- Annunciation, **1954**: announced with the venia on 4 April 2027 (martyr54.py, date written in by hand), but its own Office keeps the feast on 6 April, after St Vincent on the 5th. "Pridie hujus diei" is then 5 April. One of the two dates is wrong; rub54 found 6 April right.
- Easter Day 28 March 2027, **1909**: "Hac die, quam fecit Dóminus" with its notes is missing. N. 1546: "a Lectore dicitur (stantibus Fratribus, discooperto capite, ut moris est) Hac die quam fecit, etc. Deinde (iisdem sedentibus) pronuntiantur Calendæ". 1954 right.
  No movable feast is announced in the 1909 Martyrology on any day (n. 293: "primo loco legantur"). The front pages of the 1890 Martyrology are not in the readings on the laptop: the text for 1909 must be found (SUSPECTED only as to its words).

**3. The Gospels after the ninth responsory: no choir note. missing-note, both.** Matins 25 Dec 2026, 6 Jan 2027, 25 Dec 2027.
- N. 1354, 1369c, 741. At the head: "Stant omnes, detecto capite, versi ad Evangelium. ⟨741⟩"; full rubrics: "Dum cantatur nonum Responsorium, Diaconus a Prælato petit benedictionem, et Evangelium cantat. ⟨1354⟩" (6 Jan: ⟨1369⟩).

**4. ℟. Aspíciens, first Sunday of Advent. 28 Nov 2027 (29 Nov 2026 past), Matins. A, CONFIRMED.**
- Both: after "In pópulo Israel" the responsory is not begun again. 1924 pdf 288 [img] and 1909 v1 pdf 248, p. 162 [img]: "Finita resumptione post Glória Patri, ℟. Aspíciens reincipiatur usque ad ℣. j. Quique terrígenæ exclusive"; n. 1335b.
- 1909 also has a line too many, "℟. Núntia nobis ...", before ℣. Qui regis Israel [img].
- Note: "Responsorium cantat Prior, vel alius cui Cantor injunxerit; dum reincipitur, stant Fratres donec totum fuerit percantatum. ⟨1335⟩" Now it says only "Sedent ...".

**5. 1909, Psalm 94 at Matins loses its opening. A, CONFIRMED.** Seen while checking nn. 1395, 1399, 1403.
- Site begins "℣. Præoccupémus fáciem ejus" (Monday 22 Mar "Jubilémus Deo"). "Veníte, exsultémus Dómino, jubilémus Deo salutári nostro" is gone although the invitatory is another.
- 15 days: 2027-01-24, 01-31, 02-07, 02-14, 02-21, 02-28, 03-14, 03-21, 03-22, 03-23, 04-04, 11-28, 12-05, 12-12, 12-19. Past: the four Sundays of Advent 2026. (Right on 20, 27 June, 12 Sept, 17, 31 Oct, where the invitatory is Veníte exsultémus.)
- Book: v1 pdf 457, p. 371 [img] "Psalmus 94. VENITE, exsultémus Dómino : jubilémus Deo salutári nostro : præoccupémus fáciem ejus"; pdf 247 [img] "Invitatorium. Ecce venit Rex ... Psalmus Veníte exsultémus"; pdf 488 [text].
- The three Sundays from Septuagesima, pdf 417 [img and text]: the first verse is only "Veníte exsultémus Dómino : jubilémus Deo salutári nostro", then the invitatory, then "Quóniam Deus magnus": the site's "Præoccupémus ..." verse is not said at all.
- 21 Feb: after the second "Quóniam Deus magnus" the psalm goes on "Quóniam non repéllet" (p. 371 [img]; n. 1395 "intermittitur, postquam secundo dictum fuerit"). 14 Mar: "Sicut in exacerbatióne" (n. 1399). The site says both words again.
- Cause: tools/b09/build.py lines 642-643 choose the first verse by the day of the week, not by the invitatory. 1954 right.

**6. 1909, 12 Dec 2027 Lauds (13 Dec 2026 past): Memoria of our Lady superfluous. A, CONFIRMED.**
- Site: "Sub tuum præsídium" after the Memoria of the octave of the Conception. N. 1338: "omissis in Laudibus Memoria B. M. V." 1909 v1 pdf 385, p. 299 (Lauds) [text], and pdf 389, p. 303 (Vespers, the same words) [img]: "exceptis Dominicis infra Octavas Simplices ejusdem beatæ Virginis"; in Advent the octave counts as Simplex (n. 98). 1954 right.
**6b. 1909, 4 Apr 2027 Lauds: the same Memoria superfluous. CONFIRMED by nn. 153 D** ("in Laudibus Dominicæ in Albis, excepta Memoria de Cruce") and the Ordos 1913 and 1916 ("In L. m. Cruc." alone).

**7. Triduum, Matins 25, 26, 27 Mar 2027: four general notes say the contrary of the book. B, CONFIRMED.**
| Note on the site | Offices | Book |
|---|---|---|
| 664 "Versiculum in Duplicibus ... dicunt duo" | both | n. 1428 "Versiculus in Nocturnis cantatur ab uno, sub tono speciali" |
| 661 "duo Fratres responsorium cantant, ultimum vero quatuor" | both | n. 1430 "singula ab uno cui injunctum fuerit, cantentur in medio Chori; quod similiter fiat duobus diebus sequentibus" |
| 867 "incipiendo a junioribus ... ultimam qui facit Officium" | both | n. 1430 "Lamentationem primam cantabit ille qui facit Officium, qui nihilominus ultimam Lectionem dicet; secundam et tertiam ... digniores" |
| 665 "ad Et ne nos surgunt" (2nd, 3rd nocturn) | 1954 | n. 1429 "non pronuntietur Et ne nos, sed facto signo a Prælato, Lector incipiat" (the Breviary's own rubric on the page says it too) |

**7b. All Saints, 1 Nov 2027 (2026 past), both: note 867.** N. 1684 with n. 867b: the first and the last lesson by him who does the Office, "ad cæteras ... Fratres a majoribus ad minores". The note has the opposite order. B.

**7c. The Office of the Dead, 1 and 2 Nov 2027 (2026 past). B, CONFIRMED.**
- Both, Matins: note 661 "ultimum vero quatuor". N. 1686b: "Singula Responsoria cantentur a duobus, etiam nonum ... Finito ultimo Versu reincipiatur a Cantoribus ℟. Libera."
- Both, Matins: note 867 ("incipiendo a junioribus") has no ground in nn. 1685-1686, 1978c ("eas legere debent ... qui per hebdomadam ad ea notati sunt"). SUSPECTED.
- Both, Prime 2 Nov: note 652 "Ad Glória Patri surgunt omnes"; none is said (n. 1687; the Breviary's rubric on the page).
- 1909: missing are 1977 (Vespers: "sedeant Fratres"), 1978 (Matins, Lauds: "sedeant ... ad omnes Psalmos et Antiphonas"), 1685 (antiphons "a superioribus incipiendo"). 1954 has them. Cause: posture.py dead_() wants antiphon and psalm in one cell.
- Both, Vespers of the Dead, Magnificat: missing "Antiphonam ad Magnificat Prior incipit, Cantore ei deferente. ⟨1685⟩" (Lauds of 1954 has it).

**8. 1954, Ash Wednesday 10 Feb 2027, None: the choir is told to prostrate, at every other Hour to bow. B, CONFIRMED.** The word "Kyrie eléison" in the rubric on the Penitential Psalms misleads posture.py (prostrate()). If Joseph decides for the Preces (rub54 30), all Hours prostrate, as n. 1375; if not, None must bow too.

**9. 1909, Vespers: "deinceps non sedent usque ad finem Horæ" before a prolix responsory. B, CONFIRMED.** 135 Vespers from 24 Dec 2026 on (first: 24, 31 Dec, 5, 9, 13 Jan). N. 659: "dum Versus dicitur sedeat". Notes 659 and 661 are missing there, because in 1909 the responsory stands in the cell of the chapter. (General rule: caerA.)

**9b. 1909, Vespers 28, 29, 30 Mar 2027, ℟. Christus resúrgens: notes 659 and 661 are wrong.** N. 1551-1554: it is the procession: the cantors begin it, two friars sing the verse, Regina cæli on the way back. Both Offices lack a note:
"Dicta Oratione, Cantores incipiunt ℟. Christus resúrgens, et fit Processio; Versum cantant duo Fratres. ⟨1551⟩"; at Regína cæli: "Cantores incipiunt; Fratres revertuntur in Chorum. ⟨1554⟩"

**10. 1954, Lauds 25 and 26 Mar 2027: a line is lost. A, CONFIRMED [img] pdf 630 (p. 552), pdf 652 (p. 574).** After the third "Christe eléison" and before "Item Fratres ante gradus dicant: Kyrie eléison" the book has "Deinde duo Fratres in medio Chori stantes dicant: Dómine miserére. Et Chorus respondeat: Christus Dóminus factus est obédiens usque ad mortem." So also n. 1432. 27 Mar right; 1909 right.

**11. 1909, Lauds 25, 26, 27 Mar 2027: in the normal view the Kyrie, "Dómine miserére", "Christus Dóminus factus est", the three verses, "Mortem autem crucis" and the Pater noster are not there. A, CONFIRMED.** They stand only inside lines with flag f (full rubrics), which is off by default. After the antiphon of the Benedictus comes Psalm 50 at once. At the other Hours of the three days the prostrations and the silent Pater noster are hidden the same way. 1954 shows them always. N. 1432-1433, 1480.

**12. ℟. Líbera me, Matins 2 Nov 2027 (2026 past).** After ℣. j and ℣. iij the resumption is "Quando cæli, usque ad Dum véneris, exclusive" (1924 p. 1748 [img]; 1909 v2 pdf 1023 [text]).
- 1954: goes on "* Dum véneris judicáre sæculum per ignem". Should be "Quando cæli movéndi sunt, et terra." A, CONFIRMED.
- 1909: the rubric is printed as words of the verse: "... amára valde. Quando cæli. usque ad Dum véneris. exclusive." A, CONFIRMED.

**13. The announcement of the Anniversaries at the Pretiosa belongs to the day before. B.** part54a no. 13 gives 4 Feb, 12 July, 5 Sept, 10 Nov. N. 298: "Si vero illo die mensis qui pronuntiatus est in Martyrologio ... Anniversarium fuerit": the Martyrology pronounces the next day, so Prime of 3 Feb, 11 July, 4 Sept, 9 Nov 2027. The same for the obits of the Masters (first: 22 Dec 2026, for the 23rd).

**14. 1909, an English paragraph in the Latin. B, CONFIRMED.** With full rubrics, in choir, at the end of Lauds, Terce, Sext, None and Vespers (1,862 Hours from today): "In choir (Cæremoniale n. 669, p. 190): the Prelate or the Hebdomadarian says Fidélium gravely ...", beside the Latin notes 669 and 669b that replaced it. Cause: posture.py line 53, OLD looks for ⟦cf⟧, the line has ⟦ncf⟧.

**15. Holy Saturday, Vespers 27 Mar 2027, both: two notes 652 one after the other,** "stat chorus qui Horam inchoavit et alter sedet" and "Ad hunc psalmum stant omnes"; the only psalm is 116. C.

**16. 1909: the book's own "Hic genuflectitur" is left out** before Ave maris stella (30 Vespers; v2 pdf 647 [text]) and O Crux ave (v1 pdf 214 [text]); the choir note is there. C.

## B/C. Missing choir notes (missing-note, both Offices). Words of the book, shortened

| | Day, Hour, line | Note proposed |
|---|---|---|
| C1 | Vespers 27 Nov 2027, head | Hebdomada incipit in Choro dextro. ⟨1334⟩ (cf) |
| C2 | Vespers 17-23 Dec, antiphon O | Antiphonam O inchoat Frater cui Cantor imposuerit, incipiendo a majoribus; nullæ fiunt prostrationes. ⟨1339⟩ (cf) |
| C3 | Prime 24 Dec, before the Martyrology and at the Commemoratio | Fratres ad Capitulum progrediuntur, præcedente Prælato. ⟨1346⟩ (cf) / Fit sermo; deinde Prælatus dat absolutionem generalem, et ipse incipit Psalmum Laudáte Dóminum. ⟨1348⟩ (cf) |
| C4 | Lauds 25 Dec, antiphon Glória in excélsis | Antiphonam inchoat Prior, Cantore ei deferente; quæ tota ante Canticum dicitur. ⟨1361⟩ (cf) |
| C5 | Matins 6 Jan, antiphon Afférte | Antiphonam inchoat qui facit Officium. ⟨1369⟩ (cf) |
| C6 | Triduum | Matins, head: Ad inceptionem cujuslibet Psalmi una candela extinguitur; ad Benedíctus omnia lumina, et reliqua in tenebris dicuntur. ⟨1426⟩ (c). Benedictus: Antiphonam inchoat qui facit Officium, Cantore ei deferente. ⟨1431⟩ (cf). 25 Mar, Hours, Réspice: Fratres inclinant. ⟨1435⟩ (c). 26 Mar Matins, after lesson j: Lector, finita lectione, prosternit se inter pulpitum et gradus Presbyterii. ⟨1479⟩ (cf). Vespers 25 and 27 Mar, Magnificat: Antiphonam inchoat Prior (Sacerdos), Cantore ei deferente. ⟨1452⟩ ⟨1536⟩ (cf) |
| C7 | Terce, Sext, None 3 Apr 2027 | Allelúia cum Versu a toto Choro cantatur, Cantore hebdomadæ incipiente. ⟨1558⟩ (cf) |
| C8 | Terce 16-18 May 2027 | Hymnum inchoant duo Cantores. ⟨1585⟩ (cf) |
| C9 | Vespers 1 Feb 2027 (once the Prosa is there) | Prosam cantat uterque Chorus alternatim. ⟨1619⟩ (cf) |
| C10 | Vespers, first and second Sunday of the month | Post Vesperas fit Processio sanctissimi Rosarii; ad primam stropham Ave maris stella genua flectunt. ⟨1731⟩ / Post Vesperas fit Processio sanctissimi Nominis Dei. ⟨1735⟩ (cf) |
| C11 | Compline every day, Salve Regina | In Duplicibus et Totis Duplicibus duo Antiphonam incipiunt, in medio Chori; alias unus, in sede sua, versus ad Altare. ⟨1755⟩ / Dum cantatur, Hebdomadarius Fratres aqua benedicta aspergit. ⟨1758⟩ / Versiculum dicunt Ceroferarii, qui et Antiphonam O lumen incipiunt. ⟨1761⟩ / fourth Sunday: Cantor incipit ℟. O spem miram, quod Fratres genuflexi prosequuntur ad Altare S. P. Dominici. ⟨1766⟩ (cf) |

## Right (tested by script over all days, or read)
No prostration at Vespers of 17-23 Dec; bows from Lauds of 24 Dec; none 28 Mar to 22 May; 1954 Vespers and Compline of 24 March; kneeling at Veni Creátor, Ave maris stella, O Crux ave, Tantum ergo, Adsumus; note 660 in 1954; note 771 at every Compline; Prime's versicle by season (1954 on all days); octaves of Easter, Epiphany, Pentecost, Corpus Christi by the day; prayer of the Vigil at I Vespers of the Apostles.

## D. The four Anniversaries: where does the Office of the Dead stand in the day?

**The Cæremoniale nowhere orders Vespers on the eve for an Anniversary.** That is said of All Souls alone (n. 1684b). For the Anniversaries it gives the day and, for the weekly Office, the hours; no paragraph gives an hour for the Anniversary itself.
- N. 1974: "Notandum quod Anniversarium quodlibet (Ordinis) eo die quo positum est in Breviario debet celebrari (Brev.), nisi occurrerit impedimentum pro Missa de Requiem celebranda, ut infra declaratur, n.° 1982, in quo casu transferatur in sequentem diem similiter non impeditam."
- N. 1975: "Officium Defunctorum hoc modo agatur in Conventu: Singulis septimanis post Sextam, vel Nonam diei, vel post prandium tempore jejunii, dicantur Vesperæ pro Defunctis. Vigiliæ autem usque post Vesperas diei differri poterunt, si Priori melius videatur, qui cum Cantore curet ut tali die et hora dicantur quibus possint Fratres omnes melius convenire." Its note: "Extra Chorum vero poterunt Fratres quando voluerint Officium Defunctorum recitare, et quidem illud dividendo, dummodo totum Officium persolverint ante Dominicam sequentem." N. 628 repeats it and adds only: "In Anniversariis autem et quando solemniter fit Officium pro mortuis, pulsetur secundum usum locorum."
- N. 1973: "Quod si Anniversarium quodcumque Ordinis evenerit ... infra Hebdomadam, quocumque die fuerint prædictæ Vigiliæ recitandæ, eædem pro supradicta obligatione sufficiant."
- N. 1972: "Vigilias pro Defunctis: Vesperas, scilicet, et Matutinum cum novem Lectionibus."
- N. 1977b: "Postea Pater noster, si immediate non sequitur Matutinum vel alia Hora": Matins may follow Vespers at once.
- N. 1978c: "in quatuor vero Anniversariis Ordinis tertium et sextum et nonum Responsorium a duobus". N. 640: begun in the choir where the tabella hangs. N. 1979: "In omni Anniversario: Deus indulgentiarum; Deus veniæ; Fidelium".
- N. 1982: the Mass of the Anniversary is sung even on a Duplex, but not on feasts of precept, Sundays, Ash Wednesday, privileged vigils and octaves, or feasts of the first and second class; then it moves with the Office to the next free day. N. 1684b, 2 November only: "finitis Vesperis de omnibus Sanctis statim incipiantur solemniter Vesperæ Defunctorum".

**What settles it is each Office's own later book:**
- 1954. Breviary 1924, p. 146* (pdf 2044 [img]): "Officium debet esse persolutum ante Missam pro Defunctis." Ordo 1944, at all four: "Offic. Defunct. in quatuor Anniversariis O. N. in Choro persolvi debet inter Vesperas diei Missam pro defunctis præcedentis et ipsam Missam (Ex Rubr. Brev. § XLIII)." So from Vespers of the eve to the Mass of the day: Vespers of the Dead on the eve after Vespers, Matins and Lauds on the day before the Mass, is right; all on the day before the Mass is right too. Outside choir: any time in the week.
- 1909. Breviary v2, pp. 174*-175* (pdf 1288-1289 [text]): the rule of nn. 1972-1974, "eo die, quo positum est in Breviario", and no hour. By nn. 1975 and 628: on the day itself, Vespers after Sext or None, Matins and Lauds after it or after Vespers of the day. Nothing puts Vespers on the eve. The Ordo 1913 gives no hour.
- 2027 dates: 12 July and 10 Nov are free in both; 5 Sept is a Sunday, so 6 Sept. 4 Feb has the Translation of St Catherine, Totum Duplex: not first or second class in the 1924 Office, so free; in 1909 the book excepts only a Totum Duplex "quod ceteris ejusdem ritus in concomitantia sit præponendum": I read it as free (SUSPECTED).

## Mass or Holy Week pages contradicted by these articles
None seen. They were not searched.

## Not checked
- 82 paragraphs on which lesson, psalm or antiphon is taken on feasts of April to November and in the Commons: text of the Breviary, not ceremony (part09c, part09d, part54c).
- The English of the notes; the site in a browser; the days before 21 Dec only where a finding repeats.
- Notes nn. 632-806 as general rules: caerA. The front pages of the Martyrology of 1890.
