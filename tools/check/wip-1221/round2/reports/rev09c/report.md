# rev09c: second reading of the 1909 Office, 23 Dec 2026
Corrections: `fixes.tsv` (A before live / B / C). [img] = seen on the page image. pdf = page of the pdf.

## A. The headings and accents (heads/add_heads.py), 23 Dec 2026 to 30 Sept 2027: YES, after five words are taken out of the accent table
- Run on a copy (live days + live0 + D2p1b + D2p2): 69 headings of lessons, 10 of Gospels, 447 pieces with accents; a second run changes nothing; no letter of any word is changed, only accents.
- **The 79 headings: all YES.** Each one seen on its page: the page prints it, in these words, over that lesson. English right in all (24 May, lesson iv: the page has "S. Bernárdi", not "sancti": C).
- **Accents: 68 places seen on the page** (all but two of the words with a, e, o, u; a sample of 34 with i). Right but for these, to be taken out of the table (and of `r2_rules.json`, `_accents`):
  "Maii" (the page never has Máii; 9 days), "prædicent" (from prædicáre; 2 days), "eadem/Eadem" (nominative; 1 day), "innumeraque", "debitaque" (no accent on the page).
  An accent on i cannot be told from the dot in this scan; there I judged by the language.
- **Still missing after the script (rows B):** the source over lesson ij of 7 April and lesson iv of 13 June, the heading over lesson ij of 15 April; the heading of the Gospel on 8 Sept; the heading of the homily on 11 July; and the source of the homily, which the book prints under the Father's name, on 21 days, e.g. 24 June "(Lib. 2. in Luc.)".
- Found beside it: 24 June lesson vij begins "In illo témpore:", which the page has not (B); 21 June (S. Francis of Paula) reads Proverbs 4, which the page gives only "Tempore Quadragesimæ": in June the Scripture of the feria, 1 Kings 16 (A, in D2p1b).

## B and C (D2p2, 1 July to 30 Sept.; D2p3, 1 Oct. to 31 Dec. 2027): NO as they stand; YES after the rows "A before live" of fixes.tsv
I tested a copy of the live days with D2p1b, D2p2 and D2p3 laid over it (without the headings of part A). fixes.tsv: 92 rows. The rows of weight A for these two deliveries:

**1. Proper texts that the build does not read** (the same family chk09 named on 22 Dec., N1, N2, N4)
- Antiphons of the II and III Nocturn from the Common in place of the feast's: 9 July, 10, 16, 28, 30 Aug., 4 Sept. (fields nants2, nants3); 10 Aug. also psalm 16.
- Hymn of II Vespers: 6, 9, 10, 22 July, 1, 16, 28, 30 Aug., 4 Sept., 10, 15 Oct., 25 Nov. (1 Aug. is right on the live site.)
- 11 Oct. (octave day of S. Francis): six responsories. 12 Sept.: antiphon at the Magnificat.

**2. December**: Compline on 17 and 18 Dec.; last strophe of the Hours, versicle of II Vespers on 18 Dec.; versicle of the Memoria of Advent on 17 and 18 Dec.; last strophes on 9 Dec.; Memoria of Our Lady too much on Sunday 12 Dec.

**3. Memoriae**: S. Peter of Alcantara missing on 18 Oct., S. Didacus on 12 Nov. (first Vespers); 15 Sept. "Nativitátem hodiérnam", "Natívitas tua" (the site has "Solemnitátem", "Solémnitas"); 2 Oct. versicle "In conspéctu Angelórum" (printed on the page).

**4. Vespers before a solemn octave day**: a Responsory stands after the chapter on 5 July, 3 Sept., 7 Nov., 14 Dec.; the pages name chapter, hymn and versicle only, and the four Ordos say "sine R." (the live days have it too).

**5. Prayers**: 31 Oct. Terce, Sext, None have the prayer of the last Sunday (the live day is right); 21 Nov. "in unitáte ejúsdem Spíritus sancti".

**6. Others**: 4 July Quicúmque; 11 and 12 Sept. Compline; Prime on 4 to 10 Oct. "Qui natus es de Vírgine María" (the page of the Rosary: "per totam Octavam, etiam in festis Sanctorum").

**7. English**: 30 Sept. "English in preparation" where the live day has the English of the Martyrology; hymns of the Commons with two translations mixed (7 July, 20 Aug., 13 Sept., 19 Oct.); 1 July, 3 Oct. In all 210 lines (625 places) have another English than the live site for the same Latin, mostly weaker or freer: en_lines.tsv puts them side by side. One rule mends them: a Latin line that has an English on the live site keeps it.

### What I read, and what is right
- **Calendar**: every day against the calendar pages (images); every feast of the year that is Duplex or more has its Office in 2027; transferred feasts in the order of § XXIV; octaves; ranks.
- **Every day by script**: whose Vespers and how (§ XXV); the Memoriae and their order at Lauds and Vespers (§ XXXII, XXXIII, Ordos 1884, 1890, 1913, 1916); psalms; number of lessons; Te Deum; Preces; Quicúmque; versicle of Prime; double Allelúia; last strophes; Compline; antiphons and chapters of the little Hours against Lauds; prayers of all Hours; first Nocturn (Scripture of the week, "de Communi", "de Scriptura currente", Sundays § X n. 6); antiphons of the Sundays and of Advent; Obits, Anniversaries, De profúndis with its prayers (44 days); Gospel at the Pretiosa (184 days).
- **Every piece the pages print** from July to December and for the transferred feasts is in the day, in its Hour, word for word against the machine text, but for the rows; ending of 288 prayers; every printed direction "Ad Memoriam" of volume 2 and of December.
- **Whole days read, piece by piece, beside their pages**: 2, 20 July; 4, 11, 22 Aug.; 14, 22 Sept.; 3, 10 Oct.; 1, 2, 12, 18 Nov.; 8, 18, 23 Dec. (sixteen); besides these 10 Aug. (Matins) and the Sundays 17, 31 Oct. and 28 Nov. by the order of the Psalter and the week. The parts from the Commons were tested by script, not read again page by page.
- **The points he asked for**: Rosary with its octave: right but for the versicle of Prime (4 to 10 Oct.) and the English of the Invitatory. All Saints II Vespers and All Souls: right. Both Dedications: right (12 Nov. lacks S. Didacus at Vespers). B. Zedislava: Latin right on the pages; his English is faithful and as strong as the Latin (one spelling: "Zdislava" in the Collect).
- **table.tsv**: all 1429 rows gone through by kind; the general rows (Compline, Prime, Martyrology, Pretiosa, strophes, accents) read one by one; those of the feasts, Memoriae and lessons through the tests above, not each by eye.

### Not checked
- Rows marked "machine text" were not seen on the image. The accents of the new lessons only as words, not each on the image.
- The new English (334 longer lines): hard words and length by script, about a tenth read; not every line.
- No browser: how the days look on the page was not seen.
- Days before 1 July only where a fault touched them.

### Open for Joseph
- Which Simplex yields to a transferred Duplex (1 July, 19 Oct., 13 Nov. and 27 Apr.); the Ordos support what stands.
- Office of the Dead on the four Anniversaries (12 July, 6 Sept., 10 Nov., 4 Feb.): still only a notice.
- The title of 21 Sundays and ferias says "(Sanctorale in præparatione)"; that is no longer so (C).

### After the corrections
tools/ holds my tests (set the folder in lib.py): mem, octm, plur (Memoriae), iiv2 (II Vespers), hourt, inv2, ali (pieces of the page), endt, orq (prayers), obit, pret, dirs, enl. They run in about ten minutes and should come back empty.
