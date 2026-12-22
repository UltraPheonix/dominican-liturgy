# revlat: second reading of the Latin corrections, both Offices

**State: all 274 rows of the three makers decided, on the page images.** Files in /tmp/qc/out/revlat/:
- `la_fixes_1.json` (47 corrections, 22 Dec 2026 to 31 March 2027) and `la_fixes_2.json` (369, from 1 April 2027 on); together `la_fixes.json` (416). Each: office, dates (every date the string stands on, past ones too), hour, old, new, book, page, verdict, seen, note, src, origin (which row of which maker). `"apply": false` = do not apply before the question below is answered (4). `"misprint": true` = the page prints the error; correct only with a note (11).
- `la_additions.json`: 10 entries of a printed supplement which the site does not read (question 2). Apply after la_fixes.json.
- `hand_ranks.tsv` and `hand/*.png`: printed and handwritten ranks (question 1).
- `check.py [ROOT]`: proves that every `old` stands once in the Latin of its Hour on every date, that `new` is not there, and that no two corrections touch each other. `additions.py` proves the additions on the corrected text.

Pages: 1890 = clean Internet Archive copy /tmp/mart/m.pdf ("IA pdf n"); "local pdf n" = Joseph's copy, martyrologium_1890.pdf (pdf number of the site minus 42). IA lacks book pp. 225, 227, 265: read in Joseph's copy.

## Needs a decision

**1. Handwritten ranks. Your brief and a ruling of Joseph disagree.** Your brief: print wins. tools/OFFICE_GOAL.md records: "DECIDED by Joseph (9 Dec): follow the 1890 print AS AMENDED by its pasted printed slips ... AND by the hand changes to ranks in this copy (option 3)"; TODO.md repeats it. The site carries that out. The four corrections to the print are therefore written but marked `"apply": false`.

| feast (read at Prime of) | printed 1890 | by hand (= site) | Breviary 1909, Calendar and Proper |
|---|---|---|---|
| 10 April, B. Antonius Neyrot (9 April) | Festum Duplex | "semiduplex" above, Duplex struck | Duplex; Duplex (p. 1080) |
| 28 April, S. Paulus a Cruce (27 April) | Festum Duplex | "Memoria" beside, Duplex struck | Duplex; Duplex (p. 1112) |
| 26 May, S. Philippus Nerius (25 May) | Festum totum Duplex | "totum" struck | Totum Duplex; Totum Duplex (p. 1186) |
| 4 June, Translatio S. Petri M. (3 June) | Festum totum Duplex | "totum" struck | Totum Duplex; Totum Duplex (p. 1196) |

No printed 1909 source gives any of the changed ranks; "Mutanda et addenda" (vol. 1 pdf 1560 and vol. 2 pdf 1368, the same text; read in the machine text) names none of these days.
The same on 19 more days (hand_ranks.tsv): wherever I saw the print, it agrees with the Calendar of 1909, and the hand does not. Also: from January to March the site keeps the print, from April on it follows the hand; the two halves of the year are treated differently.
14 April, S. Hermenegild: the rank was lost. I give the printed "Festum Duplex."; if the hand stands, "Festum Semiduplex."

**2. The printed supplement "Elogia recentiora ... Martyrologio addenda"** (IA pdf 440-446; the lead took it for 17 February). It has entries for feasts that stand in the Calendar of 1909 on the same day and rank. Of these the site lacks: 17 May, 23 May, 27 May, 9 June, 22 and 23 June, 2 Dec., and the new ranks of 15 Oct. and 15 Nov. (la_additions.json).
Three more stood on the site on the WRONG day, because the pasted slips were read into the entry they cover: S. Antonius Maria Zaccaria (5 July), the Martyrs of Tonkin (11 July), B. Raymundus (5 Oct.). In la_fixes_2.json they go out of the wrong entry and, "moved to its day", into the right one (Prime of 4 July, 10 July, 4 Oct.). The English must move with them; Zaccaria needs English.

**3. Notices "Sabbato ante Dominicam ..."** The Patrocinium B.M.V. (printed after 6 Nov.) is only for the Saturday before the second Sunday of November: left out on 5 Nov. A like notice stands inside the entry read on 30 Sept. (Rosary); not changed, to be looked at.

## Against the English reader's la_book (175 rows)
115 agree word for word. In the other 60 the page is on the side of `new`; most are accents or closing crosses that la_book left as the site had them. Those that touch the English or contradict la_book:
- 11 July (3/65): la_book keeps the slip of Tonkin at the end; it belongs to Prime of 10 July.
- 5 Nov. (3/295): la_book has the notice of the Patrocinium at the end; not read that day.
- 14 April (2/128): la_book "Festum Romæ"; now "Festum Duplex. Romæ": the English needs the rank.
- 4 Oct.: S. Placidus "Memoria." instead of "Festum Simplex." (printed supplement, Calendar 1909).
- 26 July (3/87): the page has a colon, "Maximiáno : capitáli".
- 21 June (3/34) and 10 Oct. (3/238): la_book sets a stop ("baptizári.", "Solemnis."); the page has none. Not changed.
- 5 July (3/54): "Domínicæ", not "Dominícæ". 8 Oct. (3/236): "Paulo", not "Páulo". 26 April: "Octava", not "Octáva". 18 Aug., 1954 (3/130): semicolon, "nostri; quæ".
- 1954, 3 Dec. (3/348): the page has "Epíscopi. ex"; the comma of la_book only with a note.
- Stars that refer to the margin stay in the Latin, because they are printed; la_book left them out.
The two 1909 rows of 23 May (None) and 2 Oct. (Vespers) agree; they are written as several corrections because the words stand 2 or 3 times.

## Rows where the site is right (as printed): no change
- 1909 Martyrology: 13 and 14 Jan. (no stop printed); 20 Jan. "expánsis. orántes"; 11 Feb. "vírginis. quæ"; 17 March "Epíscopus. sanctórum"; 27 Feb. "Rufini Justi"; 6 Feb. "Anguli"; 30 March "Thecuæ" (printed with e caudata); 20 April the cross; 27 April "Corsínii"; 29 May "Cesaréæ"; 1 June "imbecíllior. conditióne"; 22 June "Trúcius"; 1 July "Wintóniæ in Gállia"; 28 July "Constantíno"; 10 Oct. "Antoníni", "Solemnis In". The stars of 26 Jan., 24 Feb., 17 and 24 March, 30 March are printed; their side-notes are not shown on the site.
- 1909 Breviary: 19 Jan. "allíceret, Dignus"; 15 March "lámbite,"; 4 June "stemúsque" (not in the book's Errata).
- 1954: 6 Feb. "Auguli"; 21 April "Has inter Vírgines"; 5 Nov. "questiónes"; 18 Aug. "sortem custodívit": BOTH books print it (1909 vol. 2 pdf 342); the Vulgate has "fortem".
- 1954, typewritten slips (21 and 26 July, 29 Sept., 2 and 11 Oct., 14 Nov., 13 Dec., 22 March): the slips have few accents or none, and the site has some. Accents would be ours, not the book's: for the lead. The slip of S. Pius X (19 Aug.) is of 1954 or later, S. Lawrence's of after 1959: whether they belong in the 1954 Office is also for the lead.

## Errors of the makers' lists found on the page
3 April "celebrátur." is printed whole; 2 Jan. a comma after "Germáno"; 26 April, 26 July, 8 Oct., 18 Aug. as above. lat09/mart_fixes.json is not to be used: en3's la_book is better, and `new` here was read again.

## Found besides (136 corrections, origin "revlat")
Mostly lost accents, closing crosses, stops after the rank, drop capitals cut off in the entries that had to be read anyway; 34 places "Abbatis" for "Abbátis"; the end of 25 April "civitáti"; Constitutions: 5 Dec. 2026 running head in the text, 19 Dec. 2026 the beginnings of the lines of p. 6 in the text, 22 March and 1 June "sint" for "sunt". The Constitutions of the source file that are not read before 2028 have more damage (portions 15 and 16 cut at the line ends; "Conventus" in Arabic letters in several): not corrected here, list by machine in w/constf.txt.

## Not certain, not checked
- 28 Feb. 2027 (1954) "sua prædicatióne": the letters "su" are lost under a pen stroke in our 1925 copy; "sua" is printed in 1890.
- 16 Oct. "Antiochíæ": last letter worn away on the only page I have.
- 28 Nov. (1954), "Tu autem" twice: taken out without looking at the page (`seen`: false).
- Of the 1909 Martyrology I read the entries named in the lists. The entries of April to December that no list names were only searched by pattern (split capitals, digits, stops, "Abbatis").
- hand_ranks.tsv: print not seen for 9 Aug. and 2 Sept.
- Where `src` names a file, the string was found there by program; I changed nothing outside this folder. For the 1954 Breviary the place is the list FIX of tools/office/fix24.py.

## Nothing left out (restored, 22 Dec. 2026): la_restore.json, la_additions_en.json
Order: la_fixes, la_additions, la_additions_en, la_restore. Proof: `python3 check_restore.py [tree] [dates to show]` (additions and restorations in memory; every old text stands once, Latin and English of every cell touched have the same number of lines): 166 records, 186 places, 159 cells, 0 faults on /tmp/wt-a. Builder: restore.py.
- The four notices "Sabbato ante Dominicam ..." on their Saturdays: 7 Nov. 2026; 21 Aug., 11 Sept., 2 Oct., 13 Nov. 2027; taken out of 14 Aug., 7 and 30 Sept. 2027.
- All side notes of the 1890 margin (39 entries). S. Roch (18 Aug.): the note has no star in the text. 3 Sept.: the star on the site is a pen mark and goes out.
- Decrees, directions and Gospels of the slips and of the supplement; leap-year rubrics (23, 24 Feb.); "Sic semper terminatur Lectio Martyrologii".
- 1954: S. Lawrence of Brindisi (end), S. Louis de Montfort (English), S. Prisca (18 Jan.; covered by a slip in 1925, text of 1890); 60 records of ranks printed in 1925 and not blotted out.
- 1954, 7 May, S. Stanislaus: the site had "qui prídie hujus diéi", which is not on the page; the page has "qui sequénti die ... Festum Duplex."
- 1954, 8, 10, 22, 27, 28 Nov. and 16 Dec. 2026: the English was that of another book, with years and remarks in brackets, and at S. Clement "Pope Nicholas I" against the Latin (Hadrian II). Text and English of 2027 put in.
- Paragraphs still "English in preparation": filled (two of the Constitutions, 5 and 19 Dec. 2026, translated by me; the others from reveng/en_final.json).

### Still missing, not filled
- 1954 Martyrology: ranks covered with black ink in our copy of 1925, at least 76 places. In 47 one still reads "Festum [covered] I (II, III) classis"; in 28 the rank is covered and "Memoria" written by hand. The words under the ink cannot be read. 8 May: the sentence "Ipsius autem festum ..." of S. Stanislaus is erased. 7 Oct., S. Mark: "Memoria." struck through, not read with certainty. Ranks of the entries supplied from 1890 are not given.
- 1909, 27 May: the decree slip on BB. Sanz and companions is cut off at the edge of the scan.
- 1909 supplement: "In Indice Obituum ... Januario 8. Obitus venerábilis Fratris Joséphi Maríæ Larróca ...": the site has no list of the Deaths.
- 1909: printed ranks which the hand changes replace (hand_ranks.tsv; Joseph's ruling of 9 Dec.), among them "Memoria." of S. Maria Magdalena de Pazzis and S. Praxedis.
- 1909 Office of S. Joachim (22 Aug. 2027), Name of Mary (12 Sept.), Patrocinium B.M.V. (8 Nov. 2026, 14 Nov. 2027): announced in the Martyrology, but not in the titles of the days on the site.
- 1909, 35 cells: the English gives the rank as "Feast: Totum Duplex" (Duplex, Simplex), elsewhere "A wholly double feast"; not changed.
- The entries of the 1925 Martyrology that no list names were not read letter by letter by me; 7 May shows that mart25/sub25.json can hold words that are not on the page.
