# Review of r09a's first delivery (1909, 14 Jan - 28 Feb 2027) by chk09. Read-only.
Data read: /tmp/wt-r09a (uncommitted), 22 Dec 2026. "p." = page of the Breviary of 1909 vol. 1, "pdf" = page of the scan. IMAGE = seen by me on the page image.

## 1. S. Antony and the Commemoration of the Passion: r09a is RIGHT, chk09 was wrong
- § XXIV read whole on the images (pdf 56-59, pp. l-liij).
- n. 2: the Passion feasts "non possunt transferri ad aliam diem, nisi occurrente Officio potioris ritus; et tunc transferenda sunt eo ordine, quo venerunt, dummodo infra Quadragesimam hæc translatio fiat; nam illa festa non sunt celebranda extra Quadragesimam, nec sunt omittenda."
- n. 13: "Festa Duplicia, et supra, transferenda sunt eo ordine, quo venerunt." Its exceptions (SS. Cordis, Annunciation, S. Joseph, S. Francis; Apostles; Saints of the Order; Totum Duplex with Octave) do not name the Passion feasts.
- So the Passion feast has its own day (Tuesday after Sexagesima = 2 Feb, taken by the Purification), and when hindered it stands in the common line in the order of coming: S. Antony (17 Jan) 27 Feb; B. Marcolinus (24 Jan) 3 Mar; B. Margaret (26) 11 Mar; S. Peter Nolasco (31) 13 Mar; the Passion (2 Feb) 15 Mar, still in Lent; S. Andrew Corsini (4 Feb) 16 Mar.
- Witnesses (machine readings of the Ordos; the page images are on the laptop, which was not connected): 1890: Passion (hindered 11 Feb) on 27 Feb, after S. Andrew (20 Feb) and B. Bernard (26 Feb); Sindon (7 Mar) on 20 Mar after B. Henricus (15 Mar). 1884: Lance (7 Mar) on 27 Mar after B. Henricus (20 Mar). 1913: Precious Blood on 11 Mar BEFORE S. Agatha and B. Bernard, because too few free days were left in Lent: "nec sunt omittenda" then wins. 1916: no such case.
- The book does not leave it open. Only when the line is too long for Lent must the Passion feast go first. In 2027 that does not happen.

(The three Ordo pages were afterwards seen as IMAGES too: 1890 p. 17, 26-27 Feb; 1884 p. 14, 27 March; 1913 p. 27, 11 March. They read as given above.)

## 2. check09.py --new: 101 NEW lines (CAL 1, MEM 15, PLACE 41, HOUR 3, NOCT 10, PSALM 1, CUES 30)
All listed and looked at; none is an error of his.
- CAL 27 Feb: see 1. MEM 19 Jan: the omitted Sunday, pp. 289-290 (pdf 375-376 IMAGE). MEM 20 Feb: S. Joseph first, p. 1220 (pdf 1306 IMAGE). MEM 15-20 Feb: name of the octave only.
- 15, 17 Jan, 11, 20 Feb: the checker reads the page of the old day; the feasts' own pages agree (IMAGES, see 3).
- 6 Feb: Genesis 11 (pdf 432, page text). 22 Feb: the checker took the page of Paschal time; p. 934 (pdf 1020 IMAGE) orders the Common of a Confessor: he is right and live is wrong. 21 Feb hymn: right. 27 Feb hymn "Sóbrius, castus": p. 68* (pdf 1374 IMAGE).
- 28-29 Jan S. Paul the Hermit: p. 869 (pdf 955 IMAGE); order of the antiphons for several Confessors p. 68*, 78* (pdf 1374, 1384 IMAGE).

## 3. Days read beside the images
Whole Office read: 15, 17, 18 Jan, 2, 4 (not the Anniversary), 10, 11, 20, 27, 28 Feb, with the I Vespers of the moved feasts; also 27 Jan, 17 and 22 Feb (17 Feb: images of pp. 914-917 and 922-925 only). Every antiphon and prayer of the feria and Sunday from 10 to 28 Feb was matched by script to its page and Hour (pp. 352-386, page text): all in the right place.
Order, choice, psalms, chapters, responsories, versicles, lessons and Memoriae agree with the pages, except:

### MUST CHANGE, caused by this delivery
A. "Amen." lost after "In sempitérna sæcula." at the end of the hymn, 18 places: Compline 1, 2, 10, 11, 19, 20 Feb; Prime, Terce, Sext, None 2, 11, 20 Feb. Live has it. p. 876 (pdf 962 IMAGE), p. 1212 (pdf 1298 IMAGE), p. 902 (pdf 988 IMAGE): "In sempitérna sæcula. Amen." Cause to look at: `hymn_dox` in r2_rules.json ends without Amen.
B. The report says the words of the hymns are corrected on 14, 21, 28 Feb; in the data they are not:
   - Matins 14, 21, 28 Feb: "Grave offendísse monstra" -> "monstrat" (p. 2, pdf 88 IMAGE).
   - Lauds 21, 28 Feb: "Mentis diéscant" -> "dehíscant"; "Dans tempus" -> "Da tempus"; "pænitens" -> "pœnitens"; "pæniténtiæ" -> "pœniténtiæ" (p. 21, pdf 107 IMAGE). 14 Feb Lauds is right.
C. 27 Feb Matins, lesson i: its title is missing: "De Epístola beáti Pauli Apóstoli ad Philippénses. Cap. 3." (p. 824, pdf 910 IMAGE); lesson iii "Cap. 3. et cap. 4." (p. 825, pdf 911 IMAGE).
D. 25 Jan Vespers, heading "Memoria Oratio D. N. J. C. in Monte Oliveti" -> "Memoria Orationis D. N. J. C. in Monte Oliveti" (grammar; the heading is the site's).

### Old faults, also in live, on days he delivers
E. Same lack of the lesson title, lesson i: 18 Jan "Incipit Epístola prima beáti Petri Apóstoli. Cap. 1." (pdf 913 IMAGE; also lesson iv "Sermo sancti Leónis Papæ. (Serm. 1. de SS. Petro et Paulo.)" and the homily "(Comm. in Matth. cap. 16. post initium.)", pdf 914 IMAGE); 2 Feb "De libro Exodi. Cap. 13.", ij "De libro Levítici. Cap. 12.", iv "Sermo sancti Augustíni Epíscopi. (Serm. 13. de Tempore.)", homily "(Lib. 2. Comment. in c. 2. Luc.)" (pdf 964-966 IMAGE).
   From the page text only (image still to be seen by the fixer): 21 Jan Eccli. 51 (pdf 921); 22 Jan Rom. 8 (926); 23 and 28 Jan Eccli. 39 (932, 950); 25 Jan "De Actibus Apostolórum. Cap. 9." (940); 5 Feb 1 Cor. 7 (972); 13 Feb "De Cánticis canticórum. Cap. 8." (992); 22 Feb "Incipit Epístola prima beáti Petri" (1017); 24 Feb Acts 1 (1025).
F. 17 Feb Vespers, Memoria of the Seven Founders: ℣. "Amávit eum Dóminus" -> ℣. "Lætámini in Dómino, et exsultáte justi. ℟. Et gloriámini omnes recti corde." (p. 922, pdf 1008 IMAGE: II Vespers "℣. Lætámini. ut in j. Vesperis"; p. 925, pdf 1011 IMAGE, says the same of the Memoria in Paschal time).
G. 4 Feb, misreadings of the machine text (pp. 607-613, pdf 693-699 IMAGES): ℟. iij "Vígo" -> "Virgo"; lesson iij "in córporo meo" -> "in córpore meo"; ant. 2 of Nocturn II "in córporo suo" -> "in córpore suo"; lesson vj "fuísent" -> "fuíssent", "Pónifex" -> "Póntifex"; lesson ix "Christus córporer teri" -> "córpore teri", "nóluit latère" -> "latére"; Lauds ant. 3 "óperam dabit" -> "dabat"; Benedictus ant. "pótuít" -> "pótuit"; words without accent (transmíserat, benefícia, Miríficam, Divínis, nequítia, crucifíxus, ratiónem, oratiónibus). The note "Partes própriæ hujus Officii ex lectióne machinæ sumptæ sunt, nondum cum libro collátæ" may go when these are in: the Office is now read against the pages. Still so in r09b's worktree.
H. 17 Jan (I Vespers, Matins, II Vespers): the three hymns of the Holy Name lack "Amen."
I. 17 Feb lesson i: the title begins "(Post Cineres)", which is a rubric (p. 917, pdf 1003 IMAGE), not part of the title.
J. Compline of Lent: "Ad hunc Vers. genuflectatur" is not on p. 152 (pdf 238 IMAGE). It stands on 13-18, 21-25, 28 Feb and is lacking on 19, 20, 26, 27 Feb. Its source is the Completorium of 1911 (posture's report, point 9): it should stand on all days or on none.
K. Other misreadings met: "Dómimine" (7 Nov, antiphon), "símilc" for "símile" (27 Nov 2026, 9 March, 2, 21 Aug, 8 Oct, 27 Nov, 22 Dec 2027).

## 4. English and the texts of the two files
- The 61 lines of r2_rules `_en`: every one read against its Latin: sense right, Scripture as the Douay. Three (S. Andrew a Peschiera; the prayer "Omnípotens sempitérne Deus, qui cæléstia"; S. Joseph) say "You/Your" where the rest say "thee/thy": wording to be made one, not an error.
- The Latin of r2_rules: the pieces of 15 Jan, 17 Jan, 18 Jan, 2, 4, 11, 20, 22 Feb seen on the images; the others compared by script with the page text, every difference read: no error found in what he typed.
- `_noct1` (127 feasts) and `_hom` (153): each row set beside the words of its page (page text): all agree.
- `_mart`: the four slips agree with the filed reading of the Martyrology (mart1890.json); the pages themselves not seen (the scan on the laptop does not hold January and February).
- fills_r2.json (357 keys, 426 pairs): English read against Latin. WRONG:
   - "Corónam de lápide pretióso, allelúia." => "Upon his head, alleluia." -> "A crown of precious stones, alleluia." (24 April None; the same wrong English on nine other days, 9-29 April; also in live).
   - 1 Jan ℟. iij, last line, "Cujus non sum dignus corrígiam calceaménti sólvere." => "Whose shoe I am not worthy to loose." -> "The latchet of whose shoe I am not worthy to loose."
   - "Dómine quinque talénta tradidísti mihi" => "Lord, Thou deliverest unto me five talents behold," -> "Lord, thou deliveredst unto me five talents: behold," (all Confessors, whole year; also in live).
   - Homily "Símile est ... thesáuro": "this parable The kingdom" lacks its colon. In "Justus ut palma" (Sext/None) and "Hæc est domus Dómini" the star stands inside the phrase ("like the palm * tree").
- English still "in preparation" though it is already filed: the homily "Sint lumbi", lessons vij-ix, on 8, 9, 12, 15, 18 and 27 Feb (tools/office/b24/en24.json has it; the 1954 Office shows it on 27 days); the slip of B. Francis (Martyrology read on 14 Jan). 84 of the 426 pairs in fills_r2 file the words "English in preparation" as if they were English.

## Not checked
The page in a browser; chant ties; the Martyrology pages; the feasts of the other days of these six weeks beyond the script comparison; the Office of the Dead of 4 Feb.

## For Joseph
Nothing new. (r09a's question on the votive Office of Wednesdays stands: p. 354, pdf 440 IMAGE.)
