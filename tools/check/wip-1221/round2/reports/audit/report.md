# Audit of dominicanrite.com: has it been editorialized, or given a political spin?
22 December 2026, by an AI helper that made nothing of the site. The site as it stood today (commit 8be41cbd). The list with every place, the Latin, the page and the proposed wording: `findings.tsv` (70 entries; weight A = first, B = should be corrected, C = small).

## The answer for Joseph
**No political spin was found.** No note, heading, caption or description gives an opinion about the Jews, heretics, Turks or anyone else, apologizes for a text, or explains one away.
In both Offices, Good Friday and the processions, the hard passages stand in full and are translated as hard as they are. Examples: "the faithless Jews" on Good Friday, with the rubric that nobody kneels;
"the sacrilegious chiefs of the Jews and the impious priests"; "let the unhappy Jew blush"; "the perfidy of heretics"; "the sect of Mahomet"; Simon of Trent on 24 March; the Inquisitors; the crusades.

**But your worry was not baseless. Three things are true:**
1. **Things were left out by choice.**
   - Two exorcisms and the blessing against mice, locusts and worms. The Blessings page says so, but only under "About this text"; the front page says "58 in all".
   - On the Emergency page, 14 of the 20 petitions made to a dying lay person. One of them is "Dost thou detest and reject all heresies and superstitions condemned by the Church?" The page says "Five of the questions", and not what the others ask.
   - Some texts of the Formularium, which the site does not mention as missing.
2. **Some English is weaker than the Latin.** In the lines about Jews, heretics and infidels there are five such places. Most of the others are about hell, sin, punishment, fasting and virginity.
   Nearly all of it comes from the old printed translations the site uses (the St Dominic Missal of 1959, Divinum Officium, verse hymns), not from the AI. The AI's own weak lines that I found are three; the one that matters is "unbelief" for *perfidia* of the Jews in the lesson of St Vincent Ferrer.
3. **The About page says something untrue:** "All of the work has been human verified, and all its sources have been verified." Other pages of the site say the opposite, and 47,423 of the 51,373 rows (92 %) of the 1954 Office carry the mark "machine reading, not yet checked against the book".

## The worst ten
1. **about.html**: "All of the work has been human verified." Untrue.
2. **The two exorcisms and the blessing against mice, locusts and worms** (Breviary 1909 pp. 222*-226*, Formularium 1913 pp. 24-26): left out by choice. They are now ready in /tmp/qc/out/exorc/job1/, but not yet on the site.
3. **Emergency page, and the Commendation of a lay person** (Processionarium 1913 pp. 212-214): 14 of the 20 petitions left out. Those on the faith, on heresies, on restitution, on salvation only through the Passion, and on the devil are all missing. The book's form for lay people is not on the Rites page at all.
4. **Library, chant 7218, Gaude Maria Virgo**: *cunctas hæreses … interemisti* stands as "victory o'er her foes", and the verse *erubescat Judæus infelix* has a different verse as its English. The Office has the same chant right.
5. **St Vincent Ferrer, lesson iv, both Offices**: *Judæorum perfidiam arguere* stands as "to reprove the unbelief of the Jews". It should be "perfidy".
6. **Gospel of the Friday after the 2nd Sunday of Lent (Mass)**: *Dixit Jesus turbis Judæorum, et principibus sacerdotum* ("to the multitudes of the Jews, and to the chief priests") is missing in the English.
7. **BB. Sadoc and Companions, Collect**: *infidelium* stands as "the foe". It should be "the infidels". (1959 Missal)
8. **Short rubrics, which every visitor sees first**: "most useful against the temptations of the devil" is left out before the Protestations; "the punishments which he has deserved by his sins" became "his sins"; "remission of punishment" became "pardon".
9. **English that belongs to another text**, about 25 different texts, some of them on many days. Examples: *Vade Satana: non tentabis* stands as "Thou shalt worship the Lord thy God"; the first Collect of Wednesday in Holy Week and the Postcommunion of St Raymund have the English of other prayers. These are mistakes, not a slant.
10. **Our own modern names and cautions**: "The Anointing of a Sick Friar" for *Extrema Unctio*; "Lay Dominicans" for *Tertiarii sæculares*; "The law now in force decides who may use them, and how", printed under the rites; "friars, nuns, sisters and laity" in the booklet of All Saints of the Order.

## How much was looked at
| What | How many | How | Result |
|---|---|---|---|
| Latin lines with their English: both Offices, the English that goes in next, Mass, Holy Week, rites, processions, prayers, Cæremoniale, Rubrics | 52,565 pairs; 50,975 have English (40,029 different lines, 10,310 of them with a word from the list) | A program for each word family. All lines with *perfid-*, *hæret-*, harsh words about the Jews, Turks, Saracens, Mahomet, schism, synagogue, Inquisition, crusade, excommunication and exorcism were read by eye; for the others, every line the program flagged | weaker or more modern: 29 entries, about 40 different lines; English of another text: 14 entries; cut or missing English: 2 entries |
| Library chants | 4,389 | against the Office's English for the same Latin | 46 differ strongly: 15 have the English of another text, the others are free paraphrases |
| Collects, Secrets, Postcommunions, Memoriæ | 126 flagged of 2,173 word checks | all 126 read | about 20 weak, 3 of another prayer |
| Is anything harsh in the Breviaries missing on the site? | 1,684 places in the machine text of 1909 and 1924 | each traced to the site | 221 not found: the exorcisms; feasts and Sundays that are not kept between now and December 2027; votive Offices not built; the Bull, indexes, litanies and appendices |
| Short rubrics | all 491 different ones | against the full rubric | 7 entries; the rest neutral and faithful |
| Our own words | 1,241 strings of code, about 200 notes, all pages, What's new | read | 8 entries |

## Clean, and how I know
- **Both Offices on Jews, heretics, infidels, Turks, schism, excommunication:** every such line read. Only St Vincent's lesson, "wholly cut off" for *excommunicari*, "faults" for *criminibus*, and one hymn line (*a telo perfidi* as "foes", one day) are weaker.
- **Good Friday 1939:** faithful in every word. The form of 1960 is given openly "as amended by Pope John XXIII in 1959".
- **Rites:** the exorcisms of salt, water and oil are there and exact. About 70 prayers with devil, hell, sin or punishment read: faithful.
- **"Slave", "Negroes", "Mahomet", "modernism, the sum of all heresies":** they stand as printed. Modern substitutes (Muslim, Islam and the like) do not occur. One modern country, "Beirut, in Lebanon" for *in Syria*, stands on a past day (8 Nov 2026).
- **Notes on the sources:** technical only. **Pictures, captions, search titles, choice of feasts:** nothing political.

## Ruling that applies
"The English as harsh as the Latin" (today, 17:34, in SWARM.md): a printed English that is milder than the Latin is corrected and no longer called the published one. So all the entries marked "published English" can be corrected without asking again. Entries that are only modern in style (Palm Sunday) are for Joseph to decide.

## Open
1. **Not built, or not seen by a reader as missing:**
   - Formularium: visiting the sick, clothing of a child, the short Rosary formula, absolution from excommunication in the external forum, absolutions and blessings of the Tertiaries. Page numbers are from the helpers `bless` and `rites`.
   - About 300 numbers of the Cæremoniale.
   - The votive Offices of St Dominic and St Vincent (1909).
2. **1909 Office, 12 September 2027:** the feast of the Holy Name of Mary (vol. 2 p. 770, thanksgiving for the victory over the Turks) is not in the Office. The day is marked "in præparatione", so I take it for unfinished, not for a choice; the lead should settle it by the book.
3. **Lines without English:** 1,590, of which 1,524 are ready to go in. The 66 that remain show no pattern of harsh content.

## Not checked
- The Latin against the page images, except the three pages of the Processionarium named above. If the machine reading itself dropped a word, this audit does not see it.
- Long lessons were read around the listed words, not from end to end. Hymn translations were not all read.
- The word families *peccat-*, *virgin-*, *pœn-*, *serv-*, *papa* and the like (thousands of lines) were read by eye only where the program flagged them. A weak word there can still have been missed.
- The site in a browser. I read the files, not the screen.
- No Dominican and no Latinist has read this audit. The proposed wordings are mine or the site's own.
