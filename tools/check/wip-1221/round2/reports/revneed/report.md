# Second reading of "Wear / Have ready / Who may give it" (revneed, 22 Dec 2026)

Files: `table.tsv` (every row of 9 rites, the general absolution and the 58 blessings), `fixes.json` (only what must change), `make.py` (makes both).
Keys with `@` in fixes.json hold for one setting only (`viaticum@via=ord`, `burial@dead=chi`): they replace the row of the rite there, except the two that begin with "add:" or "…".

## Wrong for some users of the page
1. **vestim** (habit and scapular of St Dominic): no "who". Formularium p. 42, footnote: "Hæc et subsequens benedictio sunt juris Prælatorum, vel ab iis facultatem habentium"; "hæc" is this blessing, "subsequens" the veil. The list has it for the veil only.
2. **burial**: albs, deacon and subdeacon belong to a friar, a sister, or a lay person buried as the friars are. For the ordinary burial of a lay person and for a child the books name no vestments. Missing: the bearers' albs, the other priests' stoles, the black cope and the pall of the later exequies. The Cæremoniale (nn. 541, 543, 544) gives the subdeacon a maniple and names no stole for him.
3. **viaticum, not as Viaticum (1930)**: one server with a light and a bell; no canopy, no procession.
4. **dying**: the holy water is in the book of 1930 only, and only in the whole rite; 1913 has none.
5. **rosar**: stole and holy water may be left out only in the shorter form.
6. **papa**: the letters of the Holy See (indulgence and power) are missing; the short rubric also leaves the power out.
7. **dompasc**: "who" missing (parish priest, or a priest with faculty from him).
8. **anointing**: "who" missing (same words as Viaticum); vessel, towel, two candles; what Communion, several sick, and the faculty for the last blessing add.
9. **general absolution, with plenary indulgence**: the short rubric does not say who gives it to the friars.
10. **habit, profession**: the cappa, for both (Cæremoniale n. 571).
11. **commendation**: list right for 1930; 1913 names no colour: a note. The habit for the body and the bier are missing.
12. **velum, param, mappa, corpor, tabern**: the book says "others who have the faculty", not "priests".

## top=1 rubrics
Apart from 5 and 12 they lose nothing. The source note of aqvinc ("stands in the Formularium, p. 23, not in the Breviary") hangs on such a rubric, so it is hidden with it in the short view.

## Open, for the lead to decide
- **veil**: its blessing of the veil (1913 p. 157) is the same prayer as Formularium p. 43, which is reserved to Prelates and those with their faculty. The Processionarium says only "Sacerdos". Not in fixes.json.
- **burial**: black for vestments is only in Cæremoniale n. 563 ("omnibus Missis et Exequiis Defunctorum"); the Processionaria name black for the cope only. Not added.
- **anointing, several sick**: "for each" follows from the rubric for one; the book does not say it.
- **exit, adv, prel, conc, tert**: "who" could be added (wording in the table); the first rubric already says it.
- The data gives p. 43 for the reservation of the veil; it stands on p. 42.

## How checked
Page images read: Form. pp. 42, 50, 67; Brev. 1909 p. 214*; Proc. 1913 pp. 157, 166, 171, 192-193; Proc. 1930 pp. 161, 167, 171, 180-181; Cæremoniale pp. 152, 160, 161.
All other rows: against the Latin of the data (and machine text of the Formularium for footnotes and faculties), not against the image. Nothing outside the lists was checked, nor the page in the browser.
