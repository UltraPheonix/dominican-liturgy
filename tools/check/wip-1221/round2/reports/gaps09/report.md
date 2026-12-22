# gaps09: the 1909 Office, pieces "in præparatione" (22 Dec 2026)
Base read: /tmp/wt-d109/data/office1909. Every page named was looked at as an image; machine text only found the place. Nothing of 1924, nothing written outside /tmp/qc/out/gaps09.

## Files
- `fills_r3.json`: 91 pieces, 98 gaps, by FEAST and piece (form of fills_r2.json, plus `src` = book page, pdf page, rubric). Two new fields, which need the small change in the next file:
  `only` = the text belongs to the day, not to the feast (Scripture of the feria, homily of the Sunday), so it is put in on that date alone; `end` = the antiphon said again after the canticle.
- `fills09.py`: tools/b09/fills09.py with 5 lines more for `only` and `end` (diff it). With the old fills09.py the file also works, but then `only` is not respected and the antiphon after the Benedictus of 19 and 22 April is missing.
- `defunctorum09.json`: the whole Office of the Dead for the four Anniversaries (101 rows, Latin and English), as a section of its own, h["Defunctorum"], the shape r54 used for the 1954 Office.
- `table.tsv`: every gap: day, feast, Hour, piece, book page, pdf page, what stood, what stands now, rubric.
- `test/`: copy of the day files with the fills put in. `work/`: scripts.

## Result
| | gaps | filled | left |
|---|---|---|---|
| 4 Feb - 6 Dec 2027 (37 days) | 104 | 98 | 6: the four Anniversaries (text ready in defunctorum09.json), 2 on 14 May |
| Nov, Dec 2026 (8 days, past; not in the task) | 19 | 9 (same feasts) | 10 |

No gap was found for want of a page or of a feast in the 1909 book: Mutanda et addenda had not to be used. No Martyrology entry is left in præparatione. Every filled line has English (98 gaps, none missing): the English filed for the same Latin, Douay for Scripture (Hebrews 13 new), AI for three texts of my own: S. Maximus v (4 July), the antiphon Hódie Joánnes Póntifex (3 Aug), and lines of the Office of the Dead.

## Rubrics that decided what stands in the gap
- 11 Apr S. Leo on a Sunday of Paschal time: lesson j from the Common, § X n. 8 (p. xlij, pdf 46); his page names the Common of a Doctor (p. 1081). pasch09.json had "left for Joseph": the rubric settles it.
- 12 Apr: the homily of the Sunday that S. Leo impeded, lessons j-ij, § VI n. 3, § XXI.
- 4 July: "Dominica infra Octavam", pp. 573-575 (pdf 655-657): j-iij of the Apostle from the Sunday's second Nocturn, vij-ix the Sunday's homily, and its Gospel at the Pretiosa (vol. 1 p. 300; Ordo 1913: "cuius Evang. in Pret.").
- 6 and 12 July, 2 and 11 Aug, 30 Oct: "Lectiones de Scriptura currente". 11 Aug vij-ix: "Homilia Dominicæ", that of 8 August (Ordos 1890, 1913).
- 22 Aug, octave day of the Assumption on a Sunday: j-iij the Apostle of Dominica xii. (§ XXII n. 6; Ordo 1890, 6 July). vij-ix "Homilia Dominicæ" (p. 717): I took the Sunday itself, Dominica xii. DOUBT: 15 August too was a Sunday (xi.), and § XXII n. 8 can be read of it; no Ordo I have shows this case.
- 29 Aug on a Sunday: j-iij the Apostle of Dominica xiii., § X n. 6.
- Lessons divided (S. Scholastica, BB. Nicholas, Alvarus): as in r09a's build (Ordo 1913, "divisa 5a"); where lesson v is divided the book does not say.

## Checks
1. Read on the image; 2. compared by program with a second Latin of the same text where there is one (differences settled on the image, a dozen machine slips corrected: e.g. "ádditum", "cogitatiónes", "veniéntium", "pérmanet"); 3. the final text of every lesson read once more against the page.
The accent on i can seldom be told from its dot in this scan: where the page is not clear the word has the accent the book gives it elsewhere.
Book misprint corrected: p. 343 "Non enin habémus" -> "enim" (22 Aug, lesson ij).
4. April-June compared with r09a's working build A5, made independently: the same texts in 23 pieces; the others differ only as listed under "For r09a".
Test: put on the copy: 100 pieces, 16 gaps left (those named), Latin and English lines equal in number.

## Not filled
- **14 May Vespers** (Magnificat, prayer): not a gap but a wrong Office. Friday after the octave of the Ascension with a feast: all of B. Ægidius ("Si festum in hac sexta Feria evenerit, nulla Memoria fiat de Ascensione", p. 554, pdf 640). r09a's build has it so.
- **The four Anniversaries.** The Office stands in defunctorum09.json; the site needs a place for it (r54's section). Its Matins differ from 2 November: lessons from Job, only three verses in R. ix, three prayers (pp. 178*, 181*-187*, 192*).
  **The date of the third is wrong on the site:** 5 Sept 2027 is a Sunday; "nisi in illo die occurrerit Dominica ... transfertur in sequentem diem similiter non impeditam" (p. 175*, pdf 1481): Monday 6 September. 4 Feb stays: a Translation of a Saint of the Order is not among the preferred feasts (§ XXV: "non autem Translat.").
- Past days of 2026: 10 and 28 Nov, 5, 11, 12 Dec: looked at only in the list.

## Faults seen beside the gaps (not corrected by me)
1. **4 July 2027: the whole Matins and Lauds are of the wrong Office** (R. "Simon Petre", antiphons "Petrus et Joánnes"). The book prints its own: Invitatory, hymn Aurea luce, R. "Ecce ego mitto vos" and the rest, Lauds of the Common of Apostles, hymn Olívæ binæ (pp. 573-575).
2. 11 Aug, Pretiosa: has "Vos estis sal terræ"; should be the Sunday's Gospel, Luke 10 "Beáti óculi" (Ordos 1890, 1913).
3. 22 Aug, Matins: the octave day has its own blessings (Alma Virgo vírginum; Sancta Dei Génitrix; Nos cum Prole pia; Ab hoste malígno; Jesus Maríæ Fílius; Stella María; Evangélica léctio; In omni tribulatióne; Ad societátem ... Regína angelórum), pp. 715-717; the common ones stand there.
4. 6 Dec, S. Nicholas: lesson viij is raw machine text ("HOMO, qui péregre proficiscitur ... rationem"), lesson v "Palestinam": page "Palæstínam" (pp. 699-700).
5. 2 Nov, R. ix: the book's cues stand in the verses ("Quando cæli. usque ad Dum véneris. exclusive.") instead of the words.
### For r09a (his build A5 against the page)
- S. Scholastica, lesson ij lacks its title "Ex libro secúndo Dialogórum sancti Gregórii Papæ. Cap. 33." (p. 896).
- 12 April homily: page "pastor", not "Pastor" (p. 516). S. Leo j "consistens", S. Paul of the Cross j "Carissimi", 4 May Vespers "invenit": accent (consístens, Caríssimi, ínvenit).
- S. Catherine's prayer: no comma after "imitatióne" (pp. 1119, 1123). 4 May: antiphon "quærite et inveniétis: pulsáte et aperiétur" without commas on Tuesday (p. 535).
- He still has 18 April (Patronage of S. Joseph) with 8 antiphons and versicles open; the live day has none.

## Not checked
The page in a browser; chant ties for the new texts; whether each feast keeps its day in r09a's July-December (he had not reached it): the `only` dates must be looked at again if one moves (6, 12 July; 2, 11 Aug; 30 Oct). The psalms of the Office of the Dead (by reference to the psalter, not read again). The older texts around the gaps, except where named above.
