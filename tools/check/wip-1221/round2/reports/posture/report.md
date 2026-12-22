# posture: the choir directions of both Offices (tools/office/posture.py), 22 Dec 2026
Worktree /tmp/wt-posture (v615 + this), uncommitted: posture.py, 846 day files, office1909/common.json. Old program: out/posture/base/posture_v615.py.
Book: Cæremoniale S.O.P. 1869, every paragraph a rule stands on seen on the page image (pdf page = book page + 27): pp. 57-58, 75-76, 179-193, 211-219,
222-225, 251-252, 391-397, 399, 401-403, 408-409, 416-420, 424, 432, 443, 448-449, 453-456, 464, 475, 481, 497-499, 512, 514, 520-523, 601-603. Also Completorium 1911
pp. 20-21, 52-53 (images), Brev. 1909 v1 pdf 238 (image), general rubrics 1909 § XXXVIII.6 and 1924 § XLI (checked texts).
Tools: cmp.py v (against v615), ver.py (is each note on its line, once), pros.py (prostrations by day), r.py (a day as the site shows it), fb.py (the builders' list).

## Corrected (finding -> paragraph, page -> function in posture.py -> places 1954 / 1909)
| Finding | Cær. n., p. | Where in posture.py | 1954 | 1909 |
|---|---|---|---|---|
| A4, B9 "deinceps non sedent" before a long responsory; ⟨659⟩ ⟨661⟩ missing | 659, 661, 666; 186-189 | respons(), prolix | 3 | 156 |
| A6a, B8 Ash Wednesday, None: false prostration (the word Kyrie in a rubric) | Brev. 1924 § XLI | ky(), prostrate() | 1 Hour | - |
| A6b Compline after the feria's Vespers (15 June, 13 Aug 2027): prostrate | Brev. § XLI.1 / § XXXVIII.6 | prostrate() | 2 | - |
| Wednesday of Holy Week, Vespers and Compline: no prostration | 786, 1424-1425; 223, 416 | prostrate() | (right) | 2 |
| A6c no order to prostrate at Terce, Sext, None; now before the Kyrie (n. 674) | 674; 192 | day_, Preces | 72 | - |
| A7 the blessing of Compline: "super nos" the common form, "super vos" the Prelate's (Full rubrics, under its own rubric); no word changed, only flags | 222, 669b; 58, 190 | blessing() | 418 | 423 |
| A9 who sings the long responsories of the Hours and In pace (by the rule of n. 218) | 218, 660-661, 1392; 57, 187, 408 | respons(), season | 82 | when the double ℟. is mended |
| A1 (note only) Terce of 13 ferias: ⟨663⟩ ⟨757⟩ instead of ⟨660⟩ | 218, 663 | respons() | 13 | - |
| A10, B1b Média vita: one sings the verse, the rest sit | 656, 1396; 186, 409 | day_ | 14 | when the verse is there |
| ⟨655⟩ "sic manent usque ad finem Horæ": the book says it of the uncovered head, not of standing | 655; 185 | day_ | 1262 | 1279 |
| A8, B1 kneel at Quos Sánguine mercátus es | 770, 1392; 219, 408 | KNEEL | 40 | 40 |
| A8 kneel for the whole Sub tuum | 771; 219 | day_ | 38 | 31 |
| A8 Sit nomen Dómini (Ps. 112), Sanctum et terríbile (Ps. 110), and wherever the words are said; "stando" added | 749; 213 | day_ | 302 | 451 |
| A8 Ps. 148: all stand | 652; 184 | day_ | 197 | (had it) |
| A5 Te Deum under "Canticum Te Deum" | 654, 770 | day_ | 5 | - |
| A5 Gospel of the Pretiosa | 665c, 758; 189, 215 | day_ | 329 | - |
| A5 Gospel of Matins, title without accent or lost | 665c | day_ | 17 | 20 |
| A5 versicles "Glória et honóre", "Glóriam et magnum", "Adjutórium" (Lauds); responsory under the chapter | 663-664, 757; 188, 215 | VERS, respons() | 24+15+1 | 27+93+22 |
| A5 Benedicámus at Prime / Fidélium at Prime / Glória Patri of the Pretiosa | 668, 669, 757 | day_ | - / 417 / 417 | 418 / 423 / 424 |
| A5 blessing before the Rule or the Constitutions; they sit covered | 743, 758; 211, 215 | day_ | 59 | 19 |
| A11, B7 Triduum: lessons, responsories, versicle by one, Pater without Et ne nos | 1428-1430; 417-418 | day_ (tri) | 3 days | 3 days |
| B11 (directions only) 1909 Triduum: Pater, prostrations, sign of the cross, shown in choir; the bow at Réspice on Thursday | 1427, 1432-1433, 1435, 1479-1480, 1519; 417-419, 432, 443 | tri_(), open_() | 5 (bow) | 34 + 5 |
| A11, B7b All Saints: first and last lesson by the officiant, the rest from the seniors | 867b; 251 | day_ | 2 | 2 |
| A11d days of three lessons; Paschaltide with a homily | 867, 869; 251-252 | day_ | 106+24 | 63+19 |
| B7c All Souls: responsories by two, readers, 1977/1978/1685 in 1909, no "ad Glória Patri" at Prime, bow at the prayer | 1685-1687, 1976-1978c; 498-499, 601-602 | dead_(), souls | 2 days + V. 1 Nov | same |
| A12, B2 1909 Martyrology: 24 Dec ⟨1347⟩; the Annunciation ⟨792⟩; Hac die ⟨1546⟩ ready | 792, 1347, 1546, 1633b | day_ (mart) | (martyr54.py) | 2 + 1 |
| A14 1909 Preces of Compline: silent Pater and Credo, the bow | 672; 191 | book09() | - | 5 |
| A15, B14 the old English note in the Latin | 669 | OLD | - | 2108 removed |
| A17 invitatory: who sings; they bow to each other | 648-650; 183 | day_ | 414 | 420 |
| A20 bow at the last Pater of Compline also when another Hour follows | 223, 669b | day_, nf() | 418 | 423 |
| (new) the notes on Fidélium hide with their line when another Hour follows | 669 | nf() | 2077 | 2108 |
| B3 Gospels after the ninth responsory | 741, 1354, 1369c; 397, 401 | day_ | 3 | 3 |
| B4 (note) Aspíciens; a responsory begun again: all stand | 659, 1335b; 187, 392 | day_ | 2 + 44 | 2 |
| B9b, Easter Day to Tuesday: the procession | 1551-1554; 454-455 | day_ (proc) | 3 | 3 |
| B15 Holy Saturday Vespers: one note, not two | 652 | day_ | 1 | 1 |
| A16 notes that were nowhere: 639-640, 646, 654 (little Hours, Compline), 664 (little Hours), 672-674, 742, 748 (choir; and for one alone, flag a), 750, 751, 752, 760, 766, 784, 797, 871 | as numbered | day_ | all days | all days |
| C1-C11: 1334, 1339, 1346, 1348-1349, 1361, 1369b, 1426b, 1431, 1435, 1452, 1479, 1536, 1558, 1585, 1619 (ready), 1731-1732, 1735, 1755, 1758, 1761-1762, 1766 | as numbered | day_ | yes | yes (1558: text in a rubric only) |

Suspected, settled by the page: All Souls lessons (n. 1978c, p. 602: "qui per hebdomadam ad ea notati sunt"); Annunciation (n. 1633b, p. 481: the lesson is moved to the eve of the day kept).
Not settled by the book, left: Ps. 149 and 150 on Saturdays in 1954 (33 days): n. 652 speaks only of the three psalms together.

## For the builders (proof; all seen again in v615 by fb.py unless said)
1. 1909 Psalm 94 begins "Præoccupémus": 24, 31 Jan, 7, 14, 21, 28 Feb, 14, 21, 22, 23 Mar, 4 Apr, 28 Nov, 5, 12, 19 Dec 2027 (v1 pdf 457; caerB 5; build.py 642-643).
2. 1954 Terce "peccávi tibi Sana.": 26 Jan, 16, 17, 21, 23 June, 8 July, 14, 26 Aug, 7, 13 Sept, 12, 20 Oct, 10 Nov 2027 (pdf 155).
3. 1954 I Vespers 3 Feb, 23 June, 16 Aug 2027: the responsory stops at the ℣. (pdf 1277, 1424, 1599).
4. 1954 Lauds 25, 26 Mar 2027: after the third Christe eléison "Deinde duo Fratres in medio Chori ... Dómine miserére. Christus Dóminus" lacking (n. 1432, p. 418 seen; pdf 630, 652).
5. ℟. Líbera, 2 Nov 2027, both: after Dies illa the resumption is "Quando cæli ... usque ad Dum véneris exclusive"; 1909 prints the rubric as words of the verse.
6. ℟. Aspíciens, 28 Nov 2027, both: not begun again after Glória Patri (n. 1335b, p. 392 seen).
7. Obits of the Masters and the Anniversaries at the Pretiosa of the day before (nn. 298, 300, p. 76 seen): both.
8. 1909: In pace and ℟℟. of the Hours from Septuagesima said twice (n. 218, p. 57 seen; v1 pdf 238 seen: "Non repetatur"); Média vita without its ℣. 27 Feb-13 Mar.
9. 1909 Christe qui lux: "Ad hunc Vers. genuflectatur" stands before the strophe Defénsor; the Completorium 1911 p. 53 (seen) has it before the line "Quos Sánguine" alone; lacking on 19, 20, 26 Feb, 5, 12, 20 Mar.
10. Martyrology: 1909 announces the Annunciation on 24 Mar, should be 4 Apr 2027 (kept 5 Apr); 1954 announces it 4 Apr, its Office keeps it 6 Apr, so 5 Apr (martyr54.py); 1909 Easter "Hac die quam fecit" lacking.
11. 1909 Triduum: Kýrie, Pater noster etc. only with Full rubrics; 25 Mar Prime: the rubrics of the Pretiosa stand as prayers. 2 Nov: Pater, Et ne nos of the nocturns only in a rubric.
12. 1909 24 Mar 2027 Vespers still has Kýrie and Pater (n. 1424, p. 416 seen); Compline 22, 23 Mar has no Preces.
13. 1909 17 Dec 2027 Vespers: the Memoria of Advent has no Ant. O Sapiéntia (n. 1339, p. 393 seen). NEW.
14. 1909 12 May 2027 Vespers end after the psalms; 12 Dec 2027 and 4 Apr 2027 Lauds: Memoria of our Lady superfluous; 3 Apr Allelúia ℣. Hæc dies only in a rubric; "Hic genuflectitur" at Ave maris stella and O Crux ave left out.
15. 1954 Terce, Sext, None with Preces: "Kyrie ... Pater noster. Et ne nos." stands as one cue (29, 29, 14 days), at Lauds in full.
16. Gospel title lacking: 1954 4, 6 Mar, 14 Aug, 12 Dec 2027; 1909 19 Mar, 24 June, 2 July, 17 Sept 2027 (new).
17. finish24.py l. 708, finish09.py l. 74 give "super vos" to every priest: blessing() in posture.py now mends it; the source may be changed to c / cf.
18. Prime, both: Fidélium after "Si non sequatur aliqua Hora" has no flag n (417, 423 days).
19. en09.py is not at rest on v615: `after.sh 1909` changes 194 English lines on 51 days (en09_dates.txt; "English in preparation" and Latin left in the English get their English). Not mine; I ran posture.py alone on the 1909 data so that only directions differ.
20. js/office.js: the tunes of Benedicámus and of the hymns (caerA 19).

## A slip of mine
03:12: I stopped my own check with `pkill -f "tools/check/qc_office.py 1954"`, a pattern for the whole machine, not my process id. It stopped my own run; I found no trace of another helper's, but whoever had
`qc_office.py 1954` running at 03:12 and got an empty or short output should run it again.

## Checks on the final data (03:2x)
- posture.py a second time: 0 days changed, both Offices. `after.sh` twice (03:0x): posture 0 changed; 1909 see builders' item 19, so the final 1909 data is v615 + posture.py alone.
- cmp.py against v615, all days, all Hours, Latin and English: apart from direction lines only (1) the flags and order of the two Benedictio lines of Compline (418, 423), words the same; (2) on 5 Complines
  of 1909 (2, 4, 7, 8, 12 Jan 2027) the lines "Pater noster, secreto." and "Credo in Deum, secreto; deinde alte:" added. cmp_final.txt lists every kind with counts.
- qc_office.py 1954 and 1909: output identical to v615's (no new fault). ver.py: every note on its line, none twice.
- office_page.py, 10 dates (24, 25 Dec, 6 Jan, 10, 18 Feb, 25, 26, 28 Mar, 4 Aug, 2 Nov 2027), both Offices, two widths: page.txt (0 problems) and again on the final data page2.txt.
- Read as in choir, Basic and Full, and as one alone: feria 18 Feb, Sunday 24 Jan, 4 Aug, 10 Feb, Triduum, 28 Mar, 13 Jan, 2 Nov; not every Hour of each in both Offices.
- Not checked: how the longer Full pages look on a phone; booklets of the Office.
For the publisher: 1954 day files grow about 8 %, office1909/common.json 14.2 -> 15.4 MB (3.65 -> 3.85 MB gzipped).

## After the review (review.md): the 7 changes, each paragraph looked at again on the page
| # | Done | Places 1954 / 1909 |
|---|---|---|
| 1 | ⟨1433⟩ ⟨1480⟩: "... et sic manent ad psalmum Miserére et orationem; dicto ultimo Pater noster, facto signo a Prælato surgunt." (p. 419, two signs; p. 432) | - / 3 + 10 |
| 2 | ⟨666⟩ Compline with ℣. Ne projícias: "Stant versi ad invicem." (pp. 189, 409, 186); the 1909 follows of itself when the ℣. is there | 6 / - |
| 3 | "Ad lectiones sedent." Lectio j, iv, vij 25-27 Mar; iv, vij 2 Nov ⟨1978b⟩ (p. 602). In the Triduum with ⟨665c⟩, not ⟨665b⟩: on p. 189 "Ad Lectiones autem sedeant omnes" is the third part of n. 665; the second (b) is the bow at the blessing, which is not given these days | 9 + 4 / 9 + 4 |
| 4 | ⟨869⟩ in Paschaltide on Sundays, Wednesdays, Saturdays and solemn feasts (pp. 251-252), solemn() | 18 / 21 |
| 5 | ⟨792⟩ "omnes veniam faciunt" (pp. 224-225, 481). For martyr54.py line 65: `VENIA = C('792', 'Omnes veniam faciunt, donec Prior signum fecerit.', 'All make the venia, stretched on the ground on the right side, until the Prior gives the sign.')` | martyr54 / 1 |
| 6 | ⟨748⟩ "Qui privatim recitat" (p. 212; p. 209) | 3325 / 3373 |
| 7 | ⟨646⟩ 1909 Matins "Surgunt" (pp. 180, 182) | - / 421 |

**Not followed, with the page:** in 4 the reviewer counts the days of solemn octaves and every Totum Duplex as solemn feasts. The book defines them: n. 575, p. 163, "In Festis Solemnibus, in his scilicet quæ correspondent
Duplicibus primæ aut secundæ classis", and n. 576 sets "Totis Duplicibus et Duplicibus ordinariis, necnon et infra Octavas Solemnes" apart; n. 133, p. 35, lists the second class (Apostles, Saints of our Order ...), n. 134 the common ones.
So ⟨867⟩ stays on 1954: 15, 16, 19 Apr, 13 May; 1909: 8 Apr (S. Ambrose, common), 7 May (octave day of S. Catherine).
The small remarks of the review ("not wrong") are left as they were.

## Delivery
`bash /tmp/qc/out/posture/apply.sh WORKTREE` (posture.py and proof.py beside it). Data must be committed in WORKTREE first. posture.py runs last, after every builder.
Tested in a scratch clone of my own (removed): on v615, and on v615 with the 1909 data that stood in wt-r09a at 04:xx (read only): (a) and (b) OK both times; a prayer word changed on purpose is found, uncommitted data is refused.
The proof lets pass, beside direction lines: the flags and order of the two Benedictio lines of Compline (never their words) and the silent Pater noster / Credo of the 1909 Preces of Compline.
qc_office.py after the 7 changes: identical to v615, both Offices. office_page.py was not run again after them (only wording and notes changed).
