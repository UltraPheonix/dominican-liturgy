# rev09b: D2p1b (28 March to 30 June 2027) and live0 (additions, 1 November 2026 to 27 March 2027), 22 Dec 2026
Corrections, Latin and English: `fixes2.tsv` (A and B before live, C may wait). [img] = seen on the page image.

## Verdict
- **April to June (D2p1b): NO as it stands; YES after rows A and B.**
- **live0: NO as it stands; YES after rows A and B.** Its 5 evenings of the Litany of the Saints and its 14 headings are right as they are.

## My 119 rows
All are in: strophes, literal lines and pieces tested by machine, the changed pieces looked at. Where he did otherwise he is right:
- 26 May, S. John Pope: no gap is needed. Martyrologium pdf 25 [img] has p. 110 with the slip lifted: "Natális sancti Joánnis Papæ et mártyris. Qui a Theodoríco Itáliæ rege Ariáno Ravénnam evocátus ; ibídem". My row 65 falls. BB. Sanz and companions stand rightly there (calendar, 27 May).
- 30 June Lauds: "Qui vivis et regnas per ómnia sæcula sæculórum" is the short ending (p. lxv). My doubt falls.
- Every line that differs from D2p1 was gone through by its difference: the changes are mine, the additions below, Martyrology and lessons of revlat, and new English. No other change of the Office.

## The Obits of the Masters
- **Texts: YES.** All 62 names of pp. xxxiv-xxxvj, pdf 38-40 [img], numbers, "P" and "Cardinális", and p. 27, pdf 113 [img], read letter by letter: right. One Master, several, Pontificáli or Sacerdotáli: right on all 36 days. The place (before Commemorátio Fratrum; Psalm 129 after Fidélium) is right.
- **Days: NO, all 36 stand one day late.** The Martyrology is read at Prime for the next day, and the Obit goes with it: Cæremoniale n. 298, p. 76 [img]: "Si vero illo die mensis qui pronuntiatus est in Martyrologio, aliquis Magister Ordinis obierit, vel Anniversarium fuerit". Ordo 1913, 9 Nov.: "Cras Anniv." So the Obit of 8 April belongs to Prime of 7 April, the Anniversary of 10 Nov. to 9 Nov., that of 4 Feb. to 3 Feb.
- English: exact; but in live0 the ending is doubled ("Through Christ our Lord. Through Christ our Lord."), a fault of 167 day files.

## The Litany of Our Lady
- **Latin: YES**, pp. 154-156, pdf 240-242 [img], letter by letter, but for the ending of Grátiam tuam: the page has the short one, "Per eúmdem Christum."
- **Days: YES**, every Saturday ("Omni Sabbato per totum annum"): 13 in D2p1b, 21 in live0, Holy Saturday among them (Salve Regína is said, pdf 565).
- **Form: NO on 27 March, 3 April, 8 and 15 May**: Paschal time, but the form without Allelúia. 22 May rightly without.
- The choir directions beside it are those of the Litany of the Saints (B). English: right (three small remarks, C).

## The Litany of the Saints, Psalm 69, Ad Disciplinas (live0; 14 May in D2p1b)
- **Latin: YES**, pp. 156-160, pdf 242-246 [img], letter by letter. English exact, not milder ("eternal damnation", "assaults of devils").
- **Litany, 5 evenings: YES** (18 Dec., 9 Feb., 21, 22, 23 March): the ferial Offices are 19 Dec., 10 Feb., 22-24 March; Thursday and Friday are excepted (§ XXXVIII n. 1).
- **Ad Disciplinas: 10 Feb., 22, 23 March YES; 19 Dec. (Saturday) doubtful, I would take it out** (Cæremoniale n. 330; § XXXVIII n. 6).
- 24 March rightly none (Compline "absque Prostrationibus", v1 p. 426).

## The English as harsh as the Latin (D2p1b)
Tested by machine for some 25 harsh stems. Three are milder than the Latin: 6 April "the unbelief of the Jews" (perfídiam), 3 April "the Arian treachery" (perfídiæ), S. Pius V "defeat" (conteréndos). Three texts are still without English (7 and 15 May, 13 June).

## add09.py
Run on a copy of the live days: 58 days, everything placed, a second run changes nothing. The 14 headings fit their antiphons and prayers; the direction of Ash Wednesday agrees with the machine text of p. 355.

## Not checked
The new English of lessons and Martyrology beyond the machine test; revlat's Martyrology but for 26 May; the page of § XIV n. 2; apply_restore.py, tools.patch, the build; the browser; chant. The Cæremoniale but for p. 76 was read in the text of the site. For the lead: the R. O spem miram after the Salve on the fourth Sunday (Cæremoniale n. 1766) stands on no day.
