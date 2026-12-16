# Coverage of the 1954 rubric checker (tools/check/check54.py + rubric_spec54.json)

Written 17 Dec 2026 (helper H3). The checker is **independent of the builders**: every new rule (marked `"h3": true` in
the spec) was written from the Breviarium S.O.P. 1924 (Theissling) only — the Rubricae generales (§ n, p. [n], pdf n+20),
the Psalter (p. n = pdf n+76 to p. 13, then pdf n+78: pdf 89-90 repeat pp. 12-13) and the model week of Dominica I post Oct.
Epiphaniae (pp. 385-401, pdf 463-479, where the book gives "Ritus et Ordo dicendi divinum Officium") — and each quoted
line was read on the page image before it was encoded. The builders (tools/office/b24/*), questions.json and xcheck.json
were not opened. The engine (tools/office/orank_dump.js) gives only the day's class, rank, season, key, grade, octave;
rules marked **engine** below also compare with its output (preces, Te Deum, Memoriae, Compline psalms, Athanasian).

Run: `python3 tools/check/check54.py DATE [DATE ...] [--file day.json]` (exit 1 if an `error` rule fails).
Severity: **error** = the rubric is certain; **warn** = a human must look; **question** = the older open-ruling rules.

Test: 27 live days (2026-12-17 .. 12-30, 2027-01-01, 06, 07, 08, 11, 14, 15, 16, 20, 27, 28, 29, 30); 14 mutated copies
(wrong weekday psalms, no Te Deum, Allelúia in Septuagesima, missing Jube domne / Tu autem / Deo grátias, Prime chapter and
prayer swapped, Rule of another weekday, Christmas doxology removed, versicle before Lauds removed) — each caught by its
rule; a Paschaltide copy for PASCH-ANT, DOXOLOGY (Paschal), BENEDICAMUS. Rules not yet met on a live day are marked *untested live*.

## 1. Covered (machine-checked)

| rubric (page) | rule(s) | sev. |
|---|---|---|
| p. 1, p. 389: Matins opens Dómine lábia + Deus in adjutórium | MAT-OPEN | error |
| p. 385 "Sicque per V. Deus in adjutórium inchoëntur omnes Horæ, et Laudes"; p. 1, p. 49, p. 385, p. 431: Allelúia / from Septuagesima "Laus tibi Dómine" (I Vespers of Septuagesima still Allelúia) | INCIPIT | error |
| p. 431 "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum" | NO-ALLELUIA-SEPT (lessons: -LESSONS warn) | error |
| § III (p. [18]): Allelúia at the end of every antiphon in Paschaltide | PASCH-ANT (*untested live*) | error |
| p. 595: Benedicámus with two / one / no Allelúia; p. 431 | BENEDICAMUS (Paschal part *untested live*) | error |
| p. 253, p. 347, p. 19: hymn strophe Qui natus es de Vírgine / Qui apparuísti / Qui surrexísti (on Jam lucis, Nunc sancte, Rector potens, Rerum Deus, Te lucis) | DOXOLOGY (Paschal part *untested live*) | error |
| p. 17, p. 385 "Sicque ad omnia Capitula respondetur semper. Deo grátias" | CHAPTER-DG | error |
| p. 389 Venite with every Invitatory; p. 389 hymn (omitted only where a rubric says so) | INVIT-VENITE, MAT-HYMN | error |
| § I.3, § III, § XII.1: 9 / 3 lessons; a responsory after each lesson (pp. 390-394, p. 9) | LESSON-COUNT, RESP-COUNT | error |
| § XII.1, § XII.7 Cauto, § III: 9 psalms (3 in Paschaltide), 3 / 1 nocturn versicles, 9 antiphons in 3-lesson Offices | MAT-PSALM-COUNT, NOCT-VERSICLES, MAT-ANTS-3L | error |
| p. 389: Pater noster secreto, Et ne nos ... Sed líbera before lessons j, iv, vij | ET-NE-NOS | error |
| p. 390: Jube domne before every blessing; number of blessings | JUBE, BLESS-COUNT | error |
| p. 390, p. 392, p. [56]: which blessings (order of the Nocturns by weekday; homily → Evangélica léctio; Our Lady's set; Saturday the last three; Christmas viij-ix proper) | BLESS-ORDER (titles naming Our Lady but not her feast are left to a human) | error |
| p. 390: every lesson ends Tu autem (or the marked Hæc dicit Dóminus) | TU-AUTEM (+ older LESSON-END) | error |
| pp. 392-393, p. 90*: a lesson that reads the Gospel continues with its homily | LESSON-HOMILY | error |
| p. 9, p. 394, p. 399, § XV.2, XVI.1, XVIII.1, XIX.2, XX.1, XXI.2, XXIV.1, XXV.1, XXVI.2, XXVII; pp. 250, 293, 346, 677 | TEDEUM-RANK (independent) + TEDEUM (engine) | error |
| § XVI.1, XXI.2, XXV.1, p. 293: ninth R. repeated when no Te Deum; p. 399 "nec ultimum R. resumitur" | RESP-REPEAT | error |
| model week pp. 390-394: Glória in the last R. of each Nocturn | NOCT-GLORIA | warn |
| Psalter (all Hours, all weekdays) with p. 13, p. 25, pp. 26-27, p. 45, p. 65, p. 67, p. 385, p. 401, § XII.3, XII.6, XIX.1 | MAT-PSALMS, LAUDS-PSALMS, PRIME-PSALMS, PSALMS-TER/SEX/NON, VESP-PSALMS (+ COMPL-PSALMS engine); a ferial set of another weekday is always an error | error |
| p. 115, p. 117: Ps. 50 once (Wednesday Matins III Nocturn I / II) | WED-PS50 | error |
| p. 75 &c.: the fourth psalm at Prime after Ps. 50 at Lauds | PRIME-PSALMS, PRIME-4TH-PSALM | error |
| psalms each once; divisions numbered | PSALM-DUP / PSALM-LABEL | error / warn |
| p. 10, p. 394: versicle before Lauds | ANTE-LAUDES | error |
| p. 394-395: chapter, hymn, Benedictus once, prayer at Lauds; p. 385-386 the same at Vespers, Magnificat once | LAUDS-CAP/HYMN/ORATIO, BENEDICTUS-ONCE, VESP-CAP/HYMN/ORATIO, MAGNIFICAT-ONCE | error |
| p. 20, p. 45, p. 395, p. 398: Sunday Memoria of Our Lady (Sub tuum / Regáli) | BVM-SUN-LAUDS, BVM-SUN-VESP (engine says when; *untested live*) | error |
| § XXXII-XXXIII, Tabella II: number of Memoriae at Lauds and Vespers | MEMORIAE, MEMORIAE-VESP (engine) | error |
| p. 396 Jam lucis; p. 30 R. Jesu Christe, V. Exsúrge; p. 396 Confíteor; p. 20 Pretiósa | PRIME-HYMN, PRIME-RBR, PRIME-EXSURGE, PRIME-CONFITEOR, PRETIOSA | error |
| p. 30-31: chapter Regi sæculórum / Pacem et veritátem, and the prayer that goes with it (p. 397) | PRIME-CAP, PRIME-ORATIO | error |
| p. 395, p. 400-401: Gospel or the Rule at Pretiosa, and the Rule of the weekday | PRETIOSA-READING | error |
| p. 395 vs p. 21: "In princípio" fallback where Matins has the feast's Gospel (Joseph's open question) | PRETIOSA-GOSPEL | warn |
| p. 28, p. 396, § XXXIX.1: Quicúmque | ATHANASIAN (engine) | error |
| § III, XIX.2, XX.1, XXIV.1, XXVI.2, p. 267: Responsoria Horarum with Allelúia (Prime to None) | RBR-ALLELUIA-PRI/TER/SEX/NON | error |
| p. 397: hymns of Terce, Sext, None; chapter and short responsory | HYMN-, CAP-, RBR-TER/SEX/NON | error |
| § VI.1-3, § XXXVI: the same collect at Lauds, Terce, Sext, None (and II Vespers) | SAME-COLLECT (ferias), SAME-COLLECT-FEAST-* | error |
| § XIX.1: one antiphon over the I Vespers psalms of a Totum Duplex (five on the Vigil of Christmas) | VESP-TD-I-ANT | error |
| § XVII, XVIII.1, p. 385: responsory after the chapter at I Vespers of a Semiduplex and higher | VESP-RESP-I (error), VESP-RESP-II (warn: none at II Vespers) | |
| p. 387-389: Compline opening, Tu in nobis, In manus / In pace, Te lucis, Nunc dimittis once, Vísita, the blessing, Salve Regína; p. 50: Salva nos not over the psalms | COMPL-OPEN/CAP/RBR/HYMN/VISITA/BENEDICTIO/SALVE, NUNC-DIMITTIS-ONCE, COMPL-PSALM-ANT | error |
| § XLII, p. 238 | PRECES-* (engine) | error |
| Advent pages 214-215, 238 | ADV-INVIT, ADV-LAUDS-2LOCO, ADV-PRIME-V, ADV-O-ANT, RESP-HISTORIA | error |
| sanity: every slot has Latin; no Latin in the English column (Joseph's ruling); no text twice; doubled words; cues "ut supra" not written out; 'in præparatione' | SLOT-TEXT, EN-LATIN, DUP-ROWS, DOUBLED-WORD (warn), UT-SUPRA (warn), NOT-READY (question) | |

## 2. Not checked by the program (a human must)

- **The words themselves**: that each antiphon, lesson, responsory, hymn, prayer is the right one and correctly read
  (machine reading); the program checks presence, order, endings, alleluias, psalm numbers, not the text.
- **Which proper/Common pieces a feast takes** (antiphons, chapter, hymn, versicles, Benedictus/Magnificat antiphon,
  lessons of the II Nocturn, the Common chosen): only the Advent invitatory, the O antiphons and the Sunday Memoria of Our
  Lady are checked by content.
- **Precedence, occurrence, translation, concurrence** (§ II, X, XI, XIII-XIV, XXII-XXXI, XXXIV-XXXV, Tabella I-II,
  Notanda): left to the engine and tools/check/orank_rules54.js; this checker only compares counts/flags with the engine.
- **Content and order of the Memoriae** (§ XXXII.6-7: which antiphon/versicle per Memoria; § XXXIII order) and the
  conclusions of the prayers (Modus terminandi, p. [53]-[54]: Per Dóminum long/short form for the first/middle/last).
- **Homilies and Historiae** (§ IV.2, V, VII, VIII, IX: resumed Sundays, transferred homilies, which Historia, responsories
  of the Sunday on ferias beyond lesson j: RESP-HISTORIA checks only R. j), vigils (§ XXXVII), § XXXVIII (Matins in the
  evening), § XXXIX.2 (Litanies), § XL, § XLI prostrations (not in the text), § XLII.6-8.
- **Seasonal pieces outside Advent**: Matins/Lauds/Vespers hymns and versicles by season, Prime's seasonal V. after Advent
  (Qui natus / Qui apparuísti / Qui surrexísti), Lent Compline (Christe qui lux es, Evígila, Média vita, O Rex gloriose),
  the Paschaltide Compline hymn and antiphons (pp. 52-54), Psalms of Matins in Paschaltide (§ XII.10), Ascension doxology.
- **Proper psalms** of feasts with their own antiphons (§ XII.3-4: the Common's Matins and Vespers psalms): the checker
  accepts them unless they are a ferial set of the wrong weekday; the I Vespers psalms of feasts of the Lord (Totum Duplex)
  and of TD I cl. are not checked ("nisi aliter notatum fuerit suis locis", p. 45).
- **The Martyrology** at Prime (p. 395 "Postea legatur Lectio de Martyrologio"): the site shows it on its own page; the
  day file has only the rubric.
- **Book misprints** (e.g. p. 51 "requiescámus in in pace", p. 388 "in pace") and missing scan pages: DOUBLED-WORD warns,
  Joseph decides.
- **Paschaltide, Lent, Holy Week, All Souls**: rules exist (Paschal alleluias, Benedicámus, Laus tibi, Triduum exceptions)
  but no live day yet; read the first such builds by eye before trusting them.

## 3. Sources of the psalm table

The headings "Psalmus N, part" of every Hour of every weekday in the Psalter (pdf 77-284, the page reading), checked against
the Divino afflatu distribution and the 1924 rubrics on pp. 13, 25, 26-27, 45, 50, 65, 67, 115, 117 (page images). If a
heading is misread in the Psalter, correct the table PSALTER in check54.py.
