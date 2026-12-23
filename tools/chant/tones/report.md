# Common tones in Latin: the site against the Order's books (23 Dec 2026)
Letters: FA h, MI g, RE f, DO e, SOL i, LA c. P13 = Processionarium 1913 (Regulæ cantus), P30 = the edition of 1930, A33 = Antiphonarium 1933,
C11 = Completorium 1911, T27 = Triduum 1927. All notes below were read on the pictures; the machine text only found the places.
Tables: examples.tsv (339 rows), rules.tsv (61 rules), office_pointing.tsv (every prayer of the Office and how the Missal points it).
Trial code, NOT on the site: proposed/ (mtones.js, tones.js, psalm.js and .diff). With it 328 of 339 rows agree; before, 289.

## A. WRONG ON THE SITE NOW (the most often sung first)

**1. Office, nearly every prayer (Lauds, Vespers, Hours, Compline): the bend stands in the wrong place.** The Breviary prints only a colon; `orationProc`
counts back from the end and so sings a FLEXIO at the colon, where the book has the ELEVATIO, and no flexio later.
"Altera fit ad signum [flexa] (vel in Missali ad punctum cum virgula ;) ... altera vero ad duo puncta" (P13 p. 405, 2°).
Heard every night: Concéde nos: site gaudé(h)re(f), then nothing to the end; book sa-lú-te(g) gau(f)dé(h)re(h) : ... tristí(h)ti(f)a(f) ; (P13 p. 407; C11 pp. 24-25). Also
Concéde quæsumus omnípotens De-us (C11 pp. 26-27). Counted in 2027: of the prayers found also in the Missal, 318 of 372 (1909) and 330 of 392 (1954) are wrong; 169 and 121 are not in the
Missal data: open. *Change:* js/tones.js `prayer()`: before `orationProc`, take the ; and : of the same prayer in data/orations.js (third column of office_pointing.tsv), pointing 'book'.
For the open ones: at least the elevatio at the colon; where the flexio falls must be read or decided. At Mass this is right (825 of 843 prayers follow the Missal's signs).

**2. Compline, Vísita quæsumus, every day, both Offices (seen in the browser): the second half and the whole conclusion have wrong notes.** Site: custódiant and super nos semper all on FA, Sancti De(h)us(f),
sæ(g)cu(f)ló(h)rum(h). Book (C11 pp. 15-16): custó(h)di(f)ant(f), su-per(g) nos(f) sem(h)per(h), tu(h)um(f), San(g)cti(f) De(h)us(h), sæculó(h)rum(f). Cause: conclusion on the same line + the old `prayerBody`.
*Change:* `prayer()`: Vísita through `orationProc` with istam; repélle: custódiant; semper: (done in proposed/, gives the page exactly).

**3. Every solemn versicle (Lauds, Vespers, Compline, Matins, little Hours; about 3,500 a year): the last note.** Site ends FA-MI (`hGFE/fg/hg.`), all books FA-RE: `hGFE/fg/hf.`
P13 p. 395, P30 p. 406, A33 p. 5, C11 p. 14 (7 examples). *Change:* js/tones.js `versicle()`, tail.

**4. Benedicámus Dómino at Lauds and Vespers: every feast has the ferial melody** (score 7994), Christmas and St Dominic too (seen in the browser: 8 Dec 1954 Vespers, 29 June 1909 Lauds).
533 times (1909) and 461 times (1954) in 2027, feasts and octaves; the ferias are right. Cause: js/office.js `makeToneCtx` looks for "I. classis"; the titles say "I classis" (1954) or only "Totum Duplex" (1909).
*Change:* rank from the title. 1954, A33 pp. 11-12: I class 4206 (our Lady 4227); II class 7984; Totum Duplex, greater Sundays, octave days of solemn octaves 7985; Duplex, lesser Sundays, within solemn octaves 7986; Semiduplex, Simplex, our Lady on
Saturday, simple octaves 7993; three lessons, feria 7994. 1909, P13 pp. 399-400: Solemnissima and Solemnia 7984 (or 4227 or 4206); Apostles and feasts of that rank 7985; other Tota Duplicia, Sundays, Saturday at Vespers 7986; Duplicia and Simplicia 7993; other days 7994.
Paschaltide has no notes, though both melodies are printed (P13 pp. 400-401; A33 pp. 12-13). In 7985 and 7986 the ℟. has a natural (`iy`) which no page has: the flat holds to the end of the line.

**5. Epistle and Gospel: Fratres: Caríssimi: Caríssime: Dómine:** site RE, Fra(f)tres(h), Ca(f)rís(f)si(f)mi(h). Book MI: Fra(g)tres(h), Ca(g)rís(g)si(g)mi(h) (P13 pp. 416, 419, 423, 427; P30 p. 429; 6 examples).
124 readings of the Missal begin so. *Change:* js/mtones.js `medE()`, `if (a.length < 2)`: MI, not RE. tools/hw39/test_mtones.js expects RE: it is the test that is wrong.

**6. Chapters** (js/tones.js `chapter()`; 74 of 269 texts in 1909, 54 of 245 in 1954):
 - last word a monosyllable or a Hebrew name: site or(h)ta(f) est(f), A(h)men(f); book or(h)ta(f) est(g), A(f)men(g) (p. 404; Regi sæculórum at Prime);
 - the same at the mediatio: site illumináre(g) Je(f)rú(h)salem; book Je(h)rú(g)sa(f)lem(h) (p. 403); no flexio there either (p. 402);
 - "Ad punctum interrogativum ... non fit modulatio": Mulíerem fortem quis invéniet? is all on FA; the site bends there.
 - One member only (102 and 94 texts): the site makes no mediatio; the book wants two to four members "pro sensu verborum": where to divide is OPEN.

**7. Versicles in the wrong tone.** Before the lessons of the Triduum and of the Office of the Dead the book has a tone of its own, A porta ín(g)fe(g)ri(g) (p. 395, 2°; T27 p. 19); the site gives the solemn one (22 and 30 times in 2027).
Solemn by mistake, should be simple (p. 395, 3°): A porta ínferi at Prime (66 and 73 days), Ora pro nobis beáte Pater Domínice and the versicles of the Litanies after Compline on Saturdays, 1909 (C11 p. 26).
Simple versicles ending on a monosyllable or Hebrew name: site ad-ju-vá(h)bunt(h) me(f); book MI RE FA, ad-ju-vá(g)bunt(f) me(h) (p. 396 "Item alia differentia"; 85 and 179 times). *Change:* `versicle()` and `solV` in `segments()`.

**8. Lamentations of the Triduum (Matins, first nocturn, 3 days, both Offices)** are given the common lesson tone. They have their own melody (T27 pp. 7-13). *Change:* no tone there until the melody is in.

**9. Lessons at Matins.** (a) 1909: the title sings the chapter number: "secúndum Lucam.(f) Cap..(g)", 1,057 times; book form: secún(h)dum(f) Lu(g)cam(c). (b) Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis (66 and 104 lessons): book De(h)us(f) |
Convertími(h)ni(g) ad(f) me(h) | sal(h)vi(f) é(g)ri(c)tis(c) (P13 p. 413, P30 p. 426); site De(g)us(c), all FA, é(g)ri(g)tis(g).

**10. Epistle and Gospel, inner cadences** (`medE`, `questE`, `finalE`; with no. 5, 329 of 557 readings change):
 - si, sed, cum (when) are on FA (8 examples: Quod si, Si Deus, Sed et nunc, cum vidísset); the program has them as words without accent. supra is on RE (1 example, p. 431): prepositions of two syllables have no accent.
 - Before a last monosyllable the accent goes further back: fá(h)ctus(g) sum(g) vir(h), cón(h)tra(g) vos(g) est(h), Já(h)cob(g) est(h) (pp. 414, 425). Jerúsalem: Je(f)rú(h)sa(g)lem(h), and at the end of a verse Je(h)rú(hi)sa(f)lem(g).
 - Questions: "in quo saliétur?", "Hic autem quid?" wholly on MI (pp. 427, 430); a relative word must not start the question (27 Dec: site on MI from "quem diligébat").
 - The end of the piece: short pause at the last colon or comma with 5 or 7 words after it (Et scimus : | quia verum est testimónium ejus, p. 428; pp. 421, 435); the program goes only to 4.
 - Gospel of St John, 27 Dec: no question tone at "qui tradet te" and "quid ad te", no ending before "Non móritur" (p. 411, 7°; pp. 427-428).
 - Ár-gu-e has three syllables (p. 420): js/psalm.js makes two, also in the psalms (árguas, árguam, árguet).

**11. Prayers of Mass, Lauds and Vespers after a flexio:** book tristíti(g)a(g) ; et(g) æ(g)tér(h)na: MI until the next accent, by the rule's words "inter ultimum et sequentem accentum" (p. 405-406) and again in P30 p. 418; the site returns to FA at once.
It would change 631 of 868 prayers of the Missal, so Joseph should see it first; one sign against: "Patre ; in(h)... etc." (p. 406). Not in tone III.

**12. Smaller.** Fidélium ánimæ ... ℟. Amen: the site sings A(h)men(f); at Compline the book says it "sine nota" (C11 p. 27). After Fidélium at Lauds and Vespers the three prayers (Prótege, Concéde, Ecclésiæ) get the tone of Mass; they are not "de corpore Officii" (p. 407), and the
Breviary says "recitari solitis" (1909, pdf 71). 1954 greater Sundays: 7986 for 7985.

## B. RIGHT
289 of 339 rows note for note: Deus in adjutórium, Dómine lábia, Convérte nos, Allelúia, Laus tibi, both Dóminus vobíscum and Orémus, Flectámus génua, Humiliáte, Jube domne, Amen, Tu autem, Benedicámus at the end of the Hours, the announcement of the Gospel, the lesson and
Adjutórium of Compline; both tones of prayers with all conclusions (11 of 11 apart from no. 11); the lessons' cadences (43 of 45); Epistle endings 46 of 47; Gospel endings 50 of 50; two chapters of five. The three Epistles and four Gospels "secundum notationem Humberti" (pp. 419-435) were compared whole.

## C. OPEN (two readings, or no proof)
Ecce vénio cito with "Ecce" on MI (P13 p. 409, P30 p. 422): no rule. Noctem quiétam: C11 bends at "perféctum", the site at "tríbuat"; Kýrie of the Preces: C11 g g g g(gh) h, the site h h h h h i: both said to be from the Completorium of 1949, which is not here; for the 1909 Office
C11 is the book. Slips of P13, corrected in P30: éritis (last note), Dissipatárum, Ut fáciam (a note wanting). Rule 8° (ending after a quotation in a homily) cannot be done from the texts.

## D. NOT CHECKED
Glória Patri of the responsories and introits (pp. 390-394), short responsories (396-398), Amen after hymns, Passion tones (435 ff.); Dómine exáudi (Regulae 1965, not here); the middle of the blessings of Matins except p. 409; English tones (they share the code of no. 5 and 10); booklets; Martyrology; the 1960 Mass.
In the browser only 7 Hours were looked at; the counts come from running the site's code over all days of 2027.
