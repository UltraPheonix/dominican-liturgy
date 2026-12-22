# Review of the choir directions of "posture" (chk09, 22 Dec 2026)
Read-only; nothing in /tmp/wt-posture was changed. Reviewed: posture.py as uncommitted in /tmp/wt-posture, its data for both Offices.

## Verdict
Approved, except the changes 1-7 below. The rules agree with the pages; no rule was invented; prostrations stand on the right days; no note goes against the Breviary's own rubric.

## Question of n. 748 (one praying alone)
Page 212 (image): the names of Jesus, Mary, Dominic "tam in Choro quam extra Chorum"; Glória Patri "sive cum Fratres recitant privatim divinum Officium" (Rom. 1697).
Page 209, n. 737: these acts are for the choir, not for those who say the Office in private, "exceptis aliquibus inclinationibus capitis". So the book does say it, and the line STAYS (flag a right).
Only the word "solus" is not the book's: it says "privatim". See 6.

## To be changed
| # | Note, flag | Where | Now | Right | n., page seen |
|---|---|---|---|---|---|
| 1 | ⟨1433⟩, ⟨1480⟩ c | 1909: Lauds 25-27 Mar (3); 26 Mar Prime to Compline, 27 Mar Prime to None (10) | "...ad Pater noster, et sic manent donec Prælatus signum fecerit" | The Prelate gives TWO signs: at the first they begin Miserére, still prostrate; they rise at the second, after the last Pater noster. "... prosternunt se super formas ad Pater noster, et sic manent ad psalmum Miserére et orationem; dicto ultimo Pater noster, facto signo a Prælato surgunt." English likewise | 1433 p. 419; 1480 p. 432; both Breviaries' rubric "dicto post Orationem Pater noster, facto signo surgant omnes" |
| 2 | ⟨666⟩ c | 1954 Compline 1, 2, 3, 4, 5, 10 Mar 2027 | "Stant versi ad invicem, et deinceps non sedent usque ad finem Horæ", and further down ⟨1396⟩ "ceteri sedent" | "Stant versi ad invicem." when Média vita with ℣. Ne projícias follows (posture.py 128-131: count this verse in `prolix`). The 1909 will have the same fault as soon as r09a puts the ℣. in | 666 p. 189; 1396 p. 409; 656 p. 186 |
| 3 | missing | Both: 25-27 Mar, Lectio j, iv, vij (9 places each); 2 Nov, Lectio iv, vij | The last line says "surgunt" (⟨1429⟩, ⟨665⟩); nothing says that they sit | "Ad lectiones sedent." ⟨665b⟩ c in the Triduum; ⟨1978b⟩ c on 2 Nov. (On all other days the line stands at j, iv, vij; it hangs on "Jube domne", which these days lack) | 665 p. 189; 1978 p. 602 |
| 4 | ⟨867⟩ cf | Paschaltide, Matins of three lessons. 1954 (22 days): 7, 10, 14, 17, 21, 24, 25, 28 Apr, 1, 5, 8, 12 May (Sunday, Wednesday, Saturday); 5, 15, 16, 19, 20, 29, 30 Apr, 3, 10, 13 May (solemn feasts). 1909 (23 days): 7, 10, 11, 14, 17, 21, 24, 25, 28 Apr, 1, 2, 5, 8, 9, 12 May; 6, 8, 20, 29, 30 Apr, 3, 7, 10 May | "incipiendo a junioribus; ultimam Hebdomadarius" | the line ⟨869⟩. The rule was applied only when there is a homily; the book has also "Die Dominica ... necnon pro Feria IV. et Sabbato", and "In quolibet Festo autem solemni semper". (Which feasts are "solemn": I took Totum Duplex and solemn octaves; on the other days ⟨867⟩ is right) | 869 pp. 251-252 |
| 5 | ⟨792⟩ c | Both: at the Annunciation in the Martyrology (posture.py 380; martyr54.py) | "omnes prosternunt se" | "omnes veniam faciunt, donec Prior signum fecerit": the book calls it venia (stretched on the right side), not the prostration on the forms, which is what "prosternunt se" means in the lines of the Hours (24 Dec keeps the words of the Martyrology itself) | 792 pp. 224-225 (§ VII De Prostratione quæ dicitur Venia); 1633 p. 481 "fit venia ab omnibus" |
| 6 | ⟨748⟩ a | every Hour, both | "Qui solus recitat" | "Qui privatim recitat"; English "One who recites privately" | 748 p. 212 |
| 7 | ⟨646⟩ c | 1909 Matins, every day | "Stant, versi ad altare" after the bow, or the prostration, at Pater noster | "Surgunt, versi ad altare" as in 1954. (The Pater noster stands in another cell, so the program did not see it) | 642 p. 180 "se erigant"; 646 p. 182 |

## Said twice (goes away of itself, if the order is kept)
8. 1909, 25-27 Mar, with Full rubrics: ⟨1427⟩ ⟨1432⟩ ⟨1433⟩ ⟨1479⟩ ⟨1480⟩ stand beside the Breviary's own rubric that says the same. They are needed while that rubric is shown only with Full.
   When r09a has the rubric shown to all, posture.py must run again after it; the same for the ℟℟. of the Hours and In pace in 1909, which now carry ⟨663⟩ (short) because they are doubled.

## Small, not wrong
- ⟨652⟩ "Ad antiphonam stant" and ⟨656⟩ in Hours with no antiphon before the psalms: Compline 25, 26 Mar (both), 27 Mar (1954); Prime to None 2 Nov (both).
- ⟨649⟩ "et post Glória Patri" on seven days when the Invitatory has none (1954: 14-16, 21-24 Mar 2027; n. 1398, p. 409).
- ⟨650⟩: the four friars and the verses two by two are n. 648 (p. 183), the rest n. 650: better two lines, each with its number.
- 1 Nov, Magnificat of the Dead: ⟨654⟩ "In Duplicibus ... alias unus"; n. 1685 (p. 498) simply "duo Cantores incipiant".
- 2 Nov Matins: no line for the bow at the first Pater noster and Credo (n. 764, p. 217, "etiam in ... Matutinis Defunctorum"); the little Hours have it.
- ⟨797⟩: the English has "stretched on the ground on his right side" (from n. 791), the Latin has not.
- ⟨1480⟩ at Vespers of 26 Mar: the paragraph of that Hour is n. 1517 (p. 443).

## For the builders
- 1954 Compline 28 Mar to 2 Apr 2027: ℣. Dómine exáudi and Benedicámus stand twice (two cells "Conclusio"): known already, part54a 12.

## What was checked
- Page images, whole pages: 57-58, 76, 179-193, 209-225, 251-252, 255-257, 391-393, 395-397, 399, 401-403, 408-409, 415-420, 424, 432, 443, 448-449, 453-456, 464, 475, 481, 497-499, 512, 514, 520-523, 601-603. Every paragraph number used in a note is on them.
- All 194 different notes read, Latin against the paragraph, English against the Latin, flag against its use; Latin and English carry the same flag and number everywhere.
- Hours in choir with Full rubrics, both Offices: 22 and 24 Dec 2026 (all Hours; Sext of the 1954 on 22 Dec not opened), 25 Dec (Matins, Lauds, Prime, Vespers; Compline 1954), 6 Jan (Matins, Lauds, Prime, Vespers), 10 Feb, 25-28 Mar, 2 Nov (all Hours), 16 May (all but Prime, Sext, None). Also single Hours of 1, 13, 14, 18, 27 Feb, 3, 24 Mar, 3-5 Apr, 1, 27, 28 Nov, and of a first, second and fourth Sunday.
- By script, all days 22 Dec 2026 to 31 Dec 2027, both Offices: prostrations by day against § XLI.1 (1924) and § XXXVIII.6 (1909); notes against one another in the same Hour; notes that name a Glória Patri or antiphon not there; doubled notes. Vigils of 14 Aug and 29 Nov also in the Ordo of 1944 ("usque ad Nonam exclus.").
- 10 Feb 2027: 1909 prostrate (n. 1375, p. 403); 1954 not, because of the Memoria of S. Scholastica (§ XLI.1): both right.
- View "when another Hour follows": 18 Feb, no note left without its line. View "alone": only ⟨748⟩.

## Not checked
The look on the page and on a phone; the booklets; the Completorium of 1911 and 1949 that he names; the days before 22 Dec 2026 except 1 and 2 Nov.
