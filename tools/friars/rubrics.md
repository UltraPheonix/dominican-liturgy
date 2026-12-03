# The rubrics of the Mass for the friars in choir (Joseph, 3 Dec 2026: "For friars")

Every rubric of the Mass that the books address to the friars in choir (the community, "Fratres", "Chorus",
"Conventus"), as distinct from the priest and the ministers of the altar. Each has an id (F..) that data/friars.js uses.

## Sources (Dominican books only)
- **M39** Missale O.P. 1939, front matter, read on the text layer tools/orat39/m39lin.txt (scan /home/claude/dl/missal/M39.pdf):
  "De genuflexionibus" p. 37; "De Officio ministrorum altaris in Missa majori" pp. 40-45 (nn. 1-33); "De sacra Communione"
  pp. 45-46 (nn. 1-16). Printed page = 2 x @@PAGE - 2 (left column) or - 1 (right). The site's ids (rubrics.html,
  data/rubtext.js): ministri-*, communio-p-*.
- **Caer.** Caeremoniale juxta ritum S. Ordinis Praedicatorum (Jandel, 1869), /home/claude/dl/caer/caer1869.pdf (no text
  layer; OCR at 300 dpi, /tmp/caer/hi/p-NNN.txt; pdf page = printed page + 16 for pp. 195-388). Read: Pars II, Cap. II ("De caeremoniis quae
  communiter ab omnibus aut pluribus fiunt"), Art. II "De ordine et habitu servando in Choro in celebratione Missae
  Conventualis", nn. 683-707, pp. 195-202, and Art. IV "De inclinationibus aliisque hujusmodi actibus faciendis a Fratribus
  qui Altari non deserviunt", nn. 736-806, pp. 209-228; Pars III, Cap. II ("De Sacerdote"), Art. V "De sacra Communione"
  (the index of matters says Art. VI), nn. 1308-1315, pp. 379-382. nn. 705 and 787-789 checked on the scan image.
  Cited "Caer. O.P. 1869, n. X, p. Y" (coordinator). The Caeremoniale itself cites its sources: (Miss.) the Missal, (Ord.)
  the Ordinarium, (Const.) the Constitutions, (Collect.) the Collectarium, (Cerem.) older ceremonials.
- **M65** Missale O.P. 1965 (the 1960 calendar's Missal), /home/claude/dl/m65/M65.pdf, Ritus: "De officio ministrorum altaris
  in Missa maiori" pp. xlvi-l (pdf 24-26), "De sacra Communione" p. l (pdf 26); OCR /tmp/fr/x2[4-6]-*_[LR].txt (pdf page
  split into its two printed pages). Its Rubricae generales (tools/cal60/m65_rubricae_ocr.txt) say nothing of the choir's
  postures. **M65's Ritus is the 1965 text** (Ecce Agnus Dei and "Corpus Christi. Amen" at the Communion, the oratio
  fidelium, no Confiteor before Communion): see the questions.
- No other Caeremoniale O.P. in tools/ or /home/claude/dl (searched for caer*, cerem*, ordinari*). The English
  ceremonial of 1877 (/home/claude/dl/caer/ceremonial-1877.pdf) "does not touch upon those [ceremonies] which are purely
  conventual" (its preface): not used.

## Which applies in which calendar
- **1939:** M39 wherever it speaks; the Caeremoniale for all the M39 does not say (the choir's postures, the
  prostrations). Where they differ, the Missal (coordinator's rule); no conflict was found for the choir: the Caeremoniale
  quotes the Missal of its day word for word in nn. 683-685, 701, 704, 1308-1315, and M39 repeats the same text.
- **1960:** M65 wherever it speaks (it changes the Gospel, the Credo, the Flectamus genua, the incensing of the community,
  the Pax and the friars' Communion: see "Differences"); the Caeremoniale (never replaced in the books we have) for the rest.

## The day's kind of prostration (Caer. nn. 787-789, pp. 223-224) — used by F28-F33
- **A, full** (n. 787): "In Missa Solemni fiunt prostrationes ut sequitur: Ad primam Collectam post Dominus vobiscum, et ad
  primam Postcommunionem, et ad Orationem pro Ecclesia, et post cantatum Sanctus usque ad Agnus exclusive, videlicet: in
  omnibus Missis Feriarum Quadragesimae, a Feria IV. Cinerum usque ad Feriam IV. Hebdomadae sanctae, etiamsi non fiat
  Officium de Feria, sed de Octava aut de Sancto; item in Missis propriis de Feria, aut de Vigilia (exceptis Vigiliis
  Nativitatis et Epiphaniae D.), aut pro Defunctis, extra Tempus Paschale, si tamen fiat Officium de Feria."
- **B, as A but not at the prayers** (n. 788): "Item ut supra, praeterquam ad Orationes, quando in Profestis diebus extra
  Tempus Paschale celebratur Missa Dominicalis quae in Dominica non fuit celebrata vel Missa de Cruce, vel de Spiritu
  Sancto, vel de B. V., vel de aliquo Sancto, nisi sint solemnes Votivae."
- **C, at the elevation only** (n. 789): "Item, post elevationem Calicis usque ad Pater noster tantum, scilicet: in omnibus
  aliis Missis quantumvis solemnibus quovis tempore; necnon in Missis de quibus in n. praecedenti, celebratis Tempore
  Paschali, vel Feriarum et Vigiliarum extra Quadragesimam quando non fit Officium de Feria."
- When there are no prostrations at the prayers: a profound bow at the first Collect, the first Postcommunion and the
  prayer for the Church (n. 767, p. 218: "nisi fiant prostrationes").
- Implemented (js/app.js friarsProstr): A = a Mass of a Lenten feria (Ash Wednesday to Wednesday of Holy Week, not a
  Sunday); or, outside Paschaltide, a Mass of a feria, a vigil (not 24 Dec., 5 Jan.) or for the Dead on a day whose Office is
  of the feria (the engine's office.kind 'temporal' on a ferial day, or 'vigil'). B = on a weekday outside Paschaltide, a
  Sunday's Mass said on a weekday, or a votive Mass that is not solemn. C = all else. Both calendars (question Q2).
- Prostration "super formas" (n. 781, p. 222): "quando flexis genibus cum cubitis et corpore procumbimus et prosternimur
  super formas, vel super genua, quando non habemus formas" — kneeling, the elbows and body bent down on the forms (the
  long kneeling benches of the stalls), or on the knees where there are none. The venia (n. 791, p. 224): "extensio
  totius corporis in terram, non super ventrem, sed super latus dextrum, tibiam unam super aliam tenendo".

## The rubrics, in the order of the Mass
Form: **id** · point of the Mass · Latin · source · English (ours, AI) · calendars · forms (s sung, m solemn, c conventual,
l low).

### Asperges (Sundays; the strip "rAs")
- **F01** · sprinkling · "postmodum Fratres, incipiens a dextris … Post Fratres Clericos, aspergantur Conversi; postmodum
  saeculares tantum in choro existentes" · M39 p. 40 n. 2 (ministri-ii-2/3) = Caer. n. 683-684, pp. 195-196 · The priest
  sprinkles the friars after the ministers (the Master of the Order, if present, and on Doubles the cantors first), beginning
  with the right choir (a Prelate in the left choir first, as the rubric details); then the lay brothers. · 1939.
  M65 p. xlvi n. 2: "postea Cantores, si stant in medio; postmodum Priorem provincialem in propria provincia; demum fratres,
  incipiens a choro dextro. Post fratres clericos asperguntur fratres cooperatores, postmodum fideles." · 1960. · smc
- **F02** · while sprinkled · "Dum autem Fratres asperguntur stent erecti versi ad invicem … solentque caput discoopertum
  inclinare" · Caer. n. 686, p. 196 (and n. 752, p. 214) · They stand upright facing one another and bow the uncovered head
  as the water reaches them. · both · smc
- **F03** · Gloria Patri of the Asperges · "Gloria Patri … aut in Antiphonis ad aspersionem Aquae benedictae et ad Introitum
  Missae, post expletum Versum reverenter inclinent … usque ad genua versi ad invicem" · Caer. n. 758, p. 215; n. 687 p. 196 ·
  At the Gloria Patri they bow to the knees, facing one another. · both · smc
  Passiontide (if nogp): "Dominica in Passione et in Ramis, in Antiphona Asperges me … loco Gloria Patri dicitur Versus Et
  secundum" · Caer. n. 1402, p. 410 · No Gloria Patri, so no bow: drawn as its own line (F03, if nogp). · both · smc
- **F04** · Ostende … Exaudi nos · "Fratribus interim stantibus versis vultibus ad Altare, et ad praedicta simul
  respondentibus" · Caer. n. 687, p. 197 · They stand turned to the altar and answer together. · both · smc

### At the foot of the altar and the Introit (sections "foot", "rIn")
- **F05** · the entrance · "Incoepto itaque a Choro post Introitum Gloria Patri … praedicti ministri procedant ad altare" ·
  M39 p. 40 n. 3 (ministri-iii-1); M65 p. xlvi n. 3 ("Incepto a choro post antiphonam ad Introitum Gloria Patri") · The choir
  sings the Introit; the ministers come out when it has begun the Gloria Patri (or the verse). The Books give the choir no
  part in the Confiteor at the foot of the altar, which the ministers say alone. · both · mc (s: the priest)
- **F06** · Introit · "Officium seu Introitus … cantatur a toto Choro usque ad Versum … Gloria Patri ab illo vel illis qui
  inchoaverunt cantatur, ceteris Fratribus inclinantibus usque ad genua (illi vero post cantatum Gloria Patri inclinent)" ·
  Caer. n. 689, p. 197 · The whole choir sings the Introit; at the Gloria Patri, sung by those who intoned, the others bow to
  the knees (the intoners bow after it). · both · smc
  Passiontide and Requiems (if nogp): "Item in Introitu Missæ, omisso Gloria Patri, post Versum immediate repetitur Introitus
  usque ad Versum exclusive. Quod observandum est in omnibus Missis usque ad Pascha, nisi in Missis Sanctorum" · Caer.
  n. 1402, p. 410 · Drawn as its own line (F06, if nogp): no Gloria Patri, no bow. · both · smc
- **F07** · the posture for the chants · "Dum autem Officium et omnia praedicta cantantur, stet Chorus contra Chorum, nisi
  aliqui ad librum stare voluerint, et similiter dum cantantur Sequentia, Offertorium et Communio" · Caer. n. 691,
  pp. 197-198 · While the Introit, Kyrie, Gloria, Sanctus and Agnus Dei are sung the choir stands, side facing side. · both · smc
- **F08** · Salve sancta parens · "In Missa de B. Maria Virgine, ad verba: Salve Sancta Parens, Chorus contra Chorum
  utrumque genu flectere debet" · Caer. n. 775, p. 220 (Const.) · At Salve sancta parens the choir kneels on both knees,
  side facing side. (M39 p. 40 n. 3: the ministers "nec flectant genua cum dicitur Salve sancta parens".) · both · smc; shown
  when the Introit is Salve sancta parens.
- **F09** · Low Mass · "In Missis planis, seu lectis … Fratres solent ad Evangelium surgere … Item prostrationes, tam feriales
  quam alias, praeterquam ad Orationes, debent facere. De caetero, manent genuflexi, corpore erecto, a principio Missae
  usque ad ultimum Evangelium, interim pie orantes et Missam audientes" · Caer. n. 707, p. 202 · At a Low Mass the friars
  kneel upright from the beginning to the last Gospel, praying and hearing the Mass; they rise for the Gospel; they make the
  prostrations, ferial and others, except at the prayers. · both · l

### Kyrie and Gloria (rKy, rGl)
- **F10** · Kyrie · "Kyrie alternatim a Choro dextro et sinistro, vel a toto Choro et Organo cantentur … Item Sanctus et
  Agnus Dei" · Caer. n. 690, p. 197 · The Kyrie is sung by the two sides of the choir in turn (likewise the Sanctus and
  Agnus Dei), standing side facing side (F07). · both · smc
- **F11** · intonation of the Gloria · "Dum autem inchoatur Gloria in excelsis, stent Fratres versi ad Altare et discooperto
  capite" · Caer. n. 691, p. 198 (n. 741 p. 211) · At the intonation they stand turned to the altar, uncovered. · both · smc
- **F12** · Gloria · "Ad verba Hymni Gloria in excelsis, nempe: Gratias agimus tibi propter magnam gloriam tuam; Jesu
  Christe; Suscipe deprecationem nostram, et iterum Jesu Christe" · Caer. n. 759, p. 216 ("Quae intelliguntur fieri a
  Fratribus in Choro tantum") · They bow to the knees, side facing side, at Gratias agimus … gloriam tuam, Jesu Christe,
  Suscipe deprecationem nostram, and Jesu Christe again. · both · smc (l: kneeling, n. 707)

### The Collects (collect)
- **F13** · Dominus vobiscum and the prayers · "similiter ad Dominus vobiscum, et ad omnes Orationes (non secretas) ad quas
  non inclinatur … stent Fratres versi ad Altare et discooperto capite" · Caer. n. 691, p. 198 · At Dominus vobiscum and the
  prayers they stand turned to the altar, uncovered. · both · smc
- **F14** · first Collect · n. 767 p. 218 (bow) / n. 787 p. 223 (prostration, A days) · At the first Collect they bow
  profoundly; on the A days they prostrate on the forms instead. · both · smc (A at l too? no: n. 707 "praeterquam ad
  Orationes")
- **F15** · Flectamus genua · "Item, dum cantantur verba: Flectamus genua" · Caer. n. 775, p. 220; M39 p. 37 n. 2 ("Diaconus
  vero, et omnes alii genua flectunt") · At Flectamus genua all kneel; they rise at Levate. · 1939 · smc.
  M65 p. xlvii n. 6: "post Flectamus genua, omnes, una cum celebrante, flexis genibus, per aliquod temporis spatium in
  silentio orant; dicto Levate, omnes surgunt" · 1960.

### Lessons, Epistle and the chants after it (collectEnd, rGr)
- **F16** · lessons and Epistle · "Dum autem dicuntur Lectiones, seu Prophetiae, et Epistola, sedeant" · Caer. n. 691,
  p. 198 · They sit for the lessons and the Epistle. · both · smc
- **F17** · In nomine Jesu · "dum cantantur in Epistola haec verba: In nomine Jesu omne genu flectatur" · Caer. n. 775,
  p. 220; M39 p. 37 n. 1 · They kneel at these words (Palm Sunday, the Masses of the Cross). · both · smc (the readings
  already carry "Hic genuflectitur" where printed).
- **F18** · Responsory (Gradual) · "Quando Responsorium de Missa cantatur, sedeat Chorus, nisi aliqui ad librum stare
  voluerint" · Caer. n. 692, p. 198 · The choir sits for the Gradual. · both · smc
- **F19** · Alleluia · "Ad inceptionem de Alleluia surgat Chorus, et si Versus cantandus fuerit a duobus vel quatuor, sedeat
  Chorus dum Versus cantatur, et finito Versu, quando resumendum fuerit Alleluia, surgat" · Caer. n. 695, p. 199; n. 696
  ("Quando vero Versus de Alleluia cantatur a toto Conventu, stet Chorus"); n. 697 Paschaltide · The choir rises at the
  Alleluia, sits while the verse is sung by two or four, rises when the Alleluia is resumed; if the whole convent sings the
  verse it stands. · both · smc
- **F20** · Tract · "Dum autem Tractus cantatur, sive a quatuor sive a toto Choro, semper sedeat Chorus" · Caer. n. 699, p. 200
  · The choir always sits for the Tract. · both · smc
- **F21** · Adjuva nos · "quando in Quadragesima a Choro cantatur Versus Responsorii vel Tractus: Adjuva nos Deus salutaris
  noster etc. usque ad finem totius Versus" · Caer. n. 775, p. 220 · They kneel for the whole verse Adjuva nos. · both · smc
- **F22** · Veni Sancte Spiritus · "quoties in Versu de Alleluia, vel Tractus, cantantur illa verba: Veni Sancte Spiritus,
  usque ad Reple" · Caer. n. 775, pp. 220-221; M39 p. 42 n. 10 ("deinde, Choro surgente, sedeant ministri") · They kneel
  from Veni Sancte Spiritus to Reple. · both · smc
- **F23** · Sequence · "Sequentia a Cantoribus et toto Choro alternatim semper cantatur … et dum cantatur, stet Chorus contra
  Chorum" · Caer. n. 700, p. 200 · The Sequence is sung in turn by the cantors and the whole choir, standing side facing side. ·
  both · smc
  Helper A (3 Dec): + "Sequentiæ numquam in Organis pulsentur" (Caer. n. 588, p. 165): "It is never played on the organ."

### The Gospel (gospel, afterGospel)
- **F24** · before the Gospel · "si tempus suppetat, antequam dicatur Evangelium, interim sedeat Chorus. Ad Dominus vobiscum
  Evangelii surgant Fratres, et stent erecti, capite discooperto, versa facie ad Evangelium" · Caer. n. 701, p. 200 · They
  sit until the Gospel; at its Dominus vobiscum they rise and stand upright, uncovered, facing the Gospel. · both · smc
- **F25** · Gloria tibi Domine and the Gospel · "Cum autem Fratres dicunt Gloria tibi Domine, debent se vertere ad altare, et
  munire se signo crucis … similiter omnes Fratres vertere debent faciem ad Evangelium, ubicumque legatur; et ipso finito,
  munire debent se signo crucis, a capite usque ad pectus et humeros" · M39 p. 42 n. 11 (ministri-viii-4) = Caer. n. 701,
  pp. 200-201 (which adds "primo cum pollice super frontem, super os, et super pectus, deinde cum tota manu") · At Gloria tibi
  Domine they turn to the altar and sign themselves; they face the Gospel wherever it is read; at its end they sign
  themselves. · 1939 · smcl. M65 p. xlvii n. 10: "Cum autem fratres dicunt Gloria tibi, Domine, debent se munire signis
  crucis, ut supra de diacono dictum est. … similiter omnes fratres vertere debent faciem ad Evangelium, ubicumque legatur;
  et ipso finito, munire debent se signo crucis, a fronte ad pectus et humeros" (no turning to the altar) · 1960.
- **F26** · Low Mass · Caer. n. 707, p. 202 · They rise for the Gospel and keep it as at the Solemn Mass. · both · l

### The Credo (rCr)
- **F27** · Credo · "Dum Credo inchoatur a Sacerdote, Fratres stent versi ad Altare discooperto capite, et dum cantatur, stet
  Chorus contra Chorum operto capite, nisi cum genuflectendum fuerit aut inclinandum caput" · Caer. n. 702, p. 201;
  "simul adoratur et conglorificatur, omnes caput inclinent capite discooperto" n. 749, p. 213 (M39 p. 42 n. 13: "Cum autem
  in Credo dicuntur illa verba, simul adoratur, etc. debent inclinare omnes"); "Ad verba Symboli: Et incarnatus est … et
  Homo factus est, dum cantantur, omnes tam in Choro quam in Altari genua flectant" n. 777, p. 221 (M39 p. 42 n. 13) · At the
  intonation they face the altar uncovered; then stand side facing side, covered; all kneel at Et incarnatus est … homo
  factus est, and bow the uncovered head at simul adoratur. · 1939 · smc.
  M65 p. xlviii n. 13: "Ad verba Et incarnatus est, usque ad et homo factus est inclusive, omnes caput inclinant" · 1960
  (bow, not kneel: question Q4).

### Offertory, incensing, Preface (offerDial, offertory, rPf)
- **F28** · Offertory · "Ad Dominus vobiscum et Oremus, stent Fratres versi ad Altare … et postquam cantatum fuerit
  [Offertorium], omnes sedeant usque ad Praefationem. Dum autem pulsatur in Organis, dicto Oremus, pariter sedeant" · Caer.
  n. 703, p. 201 · They stand facing the altar for Dominus vobiscum and Oremus; after the Offertory chant all sit until the
  Preface. · both · smc
- **F29** · incensing of the community · "His incensatis, Thuriferarius vadat in chorum, et thurificet Magistrum Ordinis, si
  adest; postea alios (secundum quod de aqua benedicta est dictum) … incipiat ab antiquioribus in sedibus superioribus, et a
  junioribus in sedibus inferioribus se gyrando … deinde Fratres laicos" · M39 pp. 43-44 n. 19 (ministri-xiii-1/2), at
  "Gratias agamus Domino Deo nostro"; Caer. n. 686 ("similiter stent, et caput paululum inclinent dum thurificantur"), n. 704
  · At Gratias agamus the thurifer incenses the community in the order of the sprinkling; each friar stands and bows the
  head a little. · 1939 · mc, on days with incense.
  M65 p. xlviii n. 21: after "Cantatis orationibus super oblata … tum omnes reliquos fratres per modum unius, ita ut ante
  utramque chori partem (prius ante dexteram partem, deinde ante sinistram) se sistat … unico ductu thus deferat;
  postmodum fideles" · 1960 (after the Secret, the friars together).
- **F30** · Preface · "Ad Praefationem se erigant, et communiter respondeant, versi ad Altare. Ad Gratias agamus, et ad SS.
  Nomina Jesu et Mariae, inclinet ad genua Chorus contra Chorum" · Caer. n. 704, p. 201; n. 759, p. 216 · They rise and
  answer together facing the altar; at Gratias agamus and at the names of Jesus and Mary they bow to the knees, side facing
  side. · both · smc

### Sanctus and the Canon (rSa, canon)
- **F31** · Benedictus · "Quod etiam faciendum est a Fratribus in choro, cum ipsi dicent Benedictus, nec debent se tunc
  vertere ad altare" · M39 p. 44 n. 20 (ministri-xiv-1) = Caer. n. 704, p. 201 · At Benedictus qui venit the friars sign
  themselves, without turning to the altar. · both (M65 has no contrary rubric) · smc
- **F63** · Sanctus · "In omni autem tempore sic Chorus cavere debet a nimia prolixitate cantus cum dicit Sanctus, etc. et
  Sacerdos sic morose debet perficere ea quæ dicuntur ante elevationem Hostiæ, quod numquam fiat elevatio, quousque prædictus
  cantus non sit terminatus" · Caer. n. 732, p. 208 (Pars II c.2 a.3, quoting the Missal) = M39 p. 44 n. 23 (ministri-xv-2) ·
  The choir does not draw out the Sanctus; the elevation waits for the end of the chant. · 1939 cites M39 + Caer.; 1960 Caer.
  only (Joseph 09:59; M65 p. xlix n. 22 also has the Sanctus sung through before the elevation: "Cantu expleto acolythi cereos
  accendunt pro elevatione", OCR) · smc
- **F32** · after the Sanctus, A days · "Post cantatum Sanctus fiant prostrationes pro tempore usque ad Agnus Dei exclusive"
  · Caer. n. 705, p. 201; n. 787, p. 223 · They prostrate on the forms from the end of the Sanctus until the Agnus Dei. · both ·
  smc; at l the same (n. 707), from the Sanctus.
- **F33** · after the Sanctus, other days · "alioquin Fratres maneant genuflexi, capite discooperto, et post elevationem
  Calicis usque ad Pater prostrationes faciant super formas" · Caer. n. 705, p. 201; n. 778 ("Fratres in Choro genua
  flectunt post cantatum Sanctus ad elevationem"), n. 741 (uncovered at the elevation), n. 789 · They kneel, uncovered; after
  the elevation of the chalice they prostrate on the forms until the Pater noster. · both · smcl
- **F34** · the elevation · n. 741 p. 211: "Dum fit elevatio SS. Corporis et Sanguinis Christi" the head uncovered · placed
  with F33 at the elevation of the chalice: "Now the friars prostrate on the forms." · both

### Pater noster, Agnus Dei, Pax (pater, rAg)
- **F35** · Pater noster · "ad Pater noster surgant, versi ad Altare, donec cantandum sit Agnus Dei" · Caer. n. 705, p. 201 ·
  At the Pater noster they rise, turned to the altar, until the Agnus Dei (on A days they remain prostrate until the Agnus
  Dei, F32). · both · smc
- **F36** · Agnus Dei · Caer. n. 690 (sung in turn), n. 705 · They sing the Agnus Dei standing side facing side. · both · smc
- **F37** · the Pax · "In Dominicis autem diebus, et festis Duplicibus, et supra, postquam Acolythi pacem a Subdiacono
  acceperint, alter eorum Cantoribus (nisi Magister Ordinis adsit) dabit; Cantor vero ordine, quo ut supra de aqua benedicta
  dictum fuit, Fratribus dabit, postquam terminatus erit totus cantus Agnus Dei. In ceteris autem diebus numquam detur pax
  in Missa Conventuali, nisi ministris Missae. Porro in magnis solemnitatibus … Subdiaconus … deferat eam Cantoribus in
  choro … deinde reliquis Fratribus" · M39 p. 44 n. 25 (ministri-xvii-2/3); not on the Triduum or in Requiems (same n.);
  Caer. n. 686 ("eodemque modo se habeant in recipienda pace, et sibi porrectum instrumentum pacis reverenter osculentur"),
  n. 705 ("quo dicto, recipiant pacem") · On Sundays and Doubles and above, when the Agnus Dei is finished, the friars
  receive the Pax from the cantor (on the great solemnities the subdeacon brings it), standing, bowing a little, and kissing
  the instrument of peace; on other days only the ministers receive it. · 1939 · mc.
  M65 p. xlix n. 26: "In Missis autem de feria numquam datur pax in Missa conventuali, nisi ministris Missae. Porro in
  festis I classis et in Missis votivis I classis, subdiaconus … defert eam Cantoribus, si stant in medio chori … deinde
  reliquis fratribus"; not on Maundy Thursday, the Easter Vigil, Requiems · 1960 (every Mass not of a feria).
- **F38** · after the Pax · "deinde se vertant ad Altare usque ad Communionem, quae cantetur eodem modo ac Offertorium; et
  postquam cantata fuerit, iterum se vertant ad Altare. Si vero Communio pulsetur in Organis, sedere poterunt" · Caer.
  nn. 705, p. 202 · They turn to the altar until the Communion chant, which they sing side facing side; then they turn to the
  altar again (they may sit if the organ plays it). · both · smc

### The Communion (communion; ORDO.commConv already gives the friars' Communion of M39 pp. 45-46)
- **F39** · the venia · n. 791 p. 224 (definition, above); "Fratres communicandi (exceptis Ministris Altaris) veniam faciant
  dum dicunt Confiteor usque post peractam Absolutionem" n. 796, p. 225; M39 p. 45 n. 5 ("alii vero ad modum, quo fit
  venia, in longum extensi, dicant omnes simul Confiteor") · The venia: lying stretched out on the right side, one shin over
  the other. · both, with the friars' Communion as the site draws it (M65 p. l has no Confiteor: Q5).
- **F40** · those not communicating · "Qui vero non communicant, et sunt in choro, interim jaceant super formas prostrati" ·
  M39 p. 46 n. 10 (communio-p-12); Caer. n. 1314, p. 381 ("Dum autem in Chorum sunt reversi, jaceant (sicut ceteri non
  communicantes) supra formas prostrati quousque finiatur communio") · Those who communicate, back in their stalls, and
  those who do not, lie prostrate on the forms until the Communion is over. · both, with the friars' Communion (M65 p. l omits it: Q5)
- **F41** · Communion of others in sight of the choir · "Similiter dum fit communio e conspectu Chori, Fratres in Choro
  existentes prostrationes super formas faciant, a tempore quo extrahitur S. Pyxis e Tabernaculo, quousque ibidem
  reponatur" · Caer. n. 806, p. 228 (Miss.); M39 p. 46 n. 11 ("Fratribus prostratis modo supradicto", when the hosts are
  carried to their place) · When Communion is given in sight of the choir, the friars prostrate on the forms from the taking
  out of the pyx until it is put back. · both · smcl (with the Communion of the faithful)
- **F42** · days of Communion · M39 p. 46 n. 15 (communio-p-17) = Caer. n. 1309 · Listed in the rubric (Sundays of Advent and
  Lent, Christmas, …; twice a month): informative only, not drawn.

### Postcommunion to the end (post, postEnd, end)
- **F43** · Dominus vobiscum and the Postcommunion · "Ad Dominus vobiscum et Orationes eodem modo se habeant ac in principio
  Missae" · Caer. n. 706, p. 202; first Postcommunion: n. 767 (bow) / n. 787 (prostration, A days) · As at the Collects (F13,
  F14). · both · smc
- **F44** · Humiliate capita · "postquam Diaconus dixerit Humiliate capita vestra Deo, Chorus caput inclinet usque ad finem
  Orationis" · Caer. n. 749, p. 213 · The choir bows the head until the end of the prayer over the people. · both · smc
- **F45** · to the end · "quibus dictis, stent versi ad Altare usque ad finem Missae. Ad Ite Missa est vel Benedicamus
  respondeant: Deo gratias" · Caer. n. 706, p. 202; M39 p. 44 n. 30 (the priest and deacon turn "ad Conventum") · They
  stand turned to the altar until the end and answer Deo gratias. · both · smc
- **F46** · the blessing · "Ad Benedictionem Sacerdotis in fine Missae" · Caer. n. 759, p. 216 · They bow to the knees at the
  blessing. · both · smc (l: kneeling)
- **F47** · last Gospel · "ad verba Evangelii S. Joannis: Et Verbum caro factum est" · Caer. n. 776, p. 221 (Const.); n. 741
  (uncovered whenever the Gospel is read) · They genuflect at Et Verbum caro factum est. · both · smcl
- **F57** · last Gospel, Low Mass · Joseph's ruling, 3 Dec 2026 (question Q3): the friars rise and stand for the last Gospel (n. 707
  has them kneel "a principio Missae usque ad ultimum Evangelium") · both · l. (Was a second id F48 in data/friars.js; renumbered
  F57 by helper 5 on 3 Dec, as the Pentecost line is F48. The id is documentation only: js/app.js does not read it.)

### Certain days of Paschaltide (Caer. Pars IV c. 1 a. 6, tools/caer/text/p4c1a6.txt; x 'key:<Mass keys>', js/app.js friarsX)
- **F48** Pent0 · Alleluia · "Post primum Versum Alleluia, quatuor Fratres incipiant secundum Alleluia, Choro neuma prosequente.
  Deinde iidem quatuor Fratres flectendo genua incipiant Versum Veni sancte Spiritus. Chorus similiter genua flectens usque ad
  Reple post inchoationem residuum prosequatur" · Caer. n. 1584, p. 464 · both · smc
- **F49** Pent0s (Ember Saturday of Pentecost) · "Quatuor priora Alleluia a toto Choro cantentur, nec iteretur Alleluia post
  Versum. Alleluia autem ℣. Benedictus es a duobus cantetur et sequens similiter" · Caer. n. 1589, p. 465 · both · smc
- **F50** Pasc6s (Vigil of Pentecost) · "Lectiones autem in eadem Missa legantur eo modo, loco et ordine qui in Vigilia Paschæ
  notatus est … Finita quinta Oratione dicantur Litaniæ sicut in Sabbato Sancto" · Caer. n. 1579, pp. 462-463, with nn. 1529,
  1532 (FH14, FH15) · 1939 · smc
- **F51** Litaniis (Rogation Mass) · "Cantor autem incipiat Antiph. Exurge … Postea duo Fratres in Superpelliceis cantent Litanias
  eo modo quo in Vigilia Paschæ notatum est … Interim (ubi Processio non fit) Sacerdos et Ministri sedeant in Presbyterio …
  Et cum dictum fuerit a Choro Peccatores, Sacerdos cum Ministris revertatur in Sacristiam et Casulam assumat" · Caer.
  nn. 1566-1567, pp. 458-459; n. 1532 · both · smc
- Not drawn (not at the Mass): the Easter-morning procession of the Sacrament (n. 1547), the Vespers procession of Easter
  week (nn. 1551-1554), Terce of Pentecost after Mass with the community kneeling at Veni Creator (n. 1585), the Corpus
  Christi processions (nn. 1593, 1595). n. 1544 (no ferial prostrations in Paschaltide, only as n. 789) is already in
  friarsProstr (C in Paschaltide).

### Lent and Candlemas (Caer. Pars IV c. 1 a. 2 §§ 1-2, tools/caer/text/p4c1a2.txt; a. 7 § 3, p4c1a7.txt; x 'key:<Mass keys>')
- F15, F21, F44 now also cite the Ash Wednesday paragraphs that give the same rule for all Lent: n. 1388 ("Diaconus flectendo
  genua dicat: Flectamus genua et tunc Ministri et Conventus flectant genua"), n. 1389 ("Ad Versum Adjuva nos, Fratres genua
  flectant usque ad finem Versus"), n. 1390 ("et Chorus inclinet caput usque ad finem Orationis"), p. 407.
- **F52** Quad1w · "Fer. IV. Quatuor Temporum. In Missa, ad I.am Orationem, postquam Diaconus dixerit: Levate, stent Fratres
  versis vultibus ad Altare" · Caer. n. 1394, p. 409 · both · smc
- **F53** Quad1s · "Sabbato Quatuor Temporum, in Missa de Feria ad quinque primas Orationes, dicto Levate, postquam Fratres se
  erexerint, stent versis vultibus ad Altare" · Caer. n. 1394, p. 409 · both · smc
- **F54** Quad2 · "Ad Missam primus Tractus ab utroque Choro alternatim cantatur (V. 699.), Tractus secundus a quatuor
  Fratribus, binis et binis" · Caer. n. 1395, p. 409 · both · smc
- **F55** S0202 · "Fratres vero in Choro etiam teneant candelas accensas in manibus, quousque fuerint offerendæ" · Caer.
  n. 1623, p. 477 · both · smc
- **F56** S0202 · "Post Offertorium Prior candelam suam reddit Sacristæ, postmodum Diaconus et Ministri alii. Deinde cæteri
  Fratres, incipientes a majoribus suas candelas offerant … manum Prioris osculantur. Finita oblatione, Prior ad Altare se
  vertens, thurificet illud" · Caer. n. 1624 and its note (one by one; the Prior in the middle of the altar), p. 477 · both · smc
- Before Mass (Joseph, 3 Dec 09:59: "give them a place before the Mass (an anchor in the rite)"); js/app.js friarsHw lets the
  Ash Wednesday rite of data/ashes.js through in both calendars (lines hw ['5aw'], at.re on the Latin of its blocks, each
  checked to match exactly one block per form; cal where the forms differ); Candlemas: k 'pre', a strip before the rite
  (massSequence item 'frpre').
- **FA1** 5aw, 1939 · "Tunc incipiente Priore Antiphonam Ne reminiscaris sine cantu, prosternant se Fratres, qui in Choro sunt,
  super formas ... alternatim dicendo Versus" (n. 1377); "Existentes vero extra Chorum ad hos Psalmos recitandos non tenentur" (n. 1378)
  · Caer. nn. 1377-1378, p. 404 · 1939. **FA1** 1960 · M65 p. 39, n. 1: "genuflectunt omnes ... fratres genuflexi, capite
  detecto, ipsum et reliquos pænitentiales psalmos prosequuntur" (the forms differ: prostrate on the forms / kneeling) + n. 1378.
- **FA2** 5aw · "surgant omnes, et Prior descendat infra gradus, et qui in Choro sunt, stent versis vultibus ad Altare. usque ad finem
  Benedictionis Cinerum"
  · Caer. n. 1379, p. 405 · both
- **FA3** 5aw · "cantetur a toto Choro, incipiente Cantore Hebdomadæ. Antiphona Exaudi nos ... Cantore inchoante singulos Versus
  et post eos prædictam Antiphonam" · Caer. n. 1381, p. 405 · both
- **FA4** 5aw · "Venientibus Fratribus eo ordine quo itur ad communionem » (absque inclinationibus profundis), « incipiendo a
  majoribus, et genua flectentibus" · Caer. n. 1383, p. 406 · both
- **FC1** S0202 · "Hac die, finita Tertia, Prior cum Cappa serica ... ad Altare veniant" (n. 1620) and "et qui in Choro sunt, stent versis
  vultibus ad Altare. usque ad finem Benedictionis Cinerum. (Et hoc idem observetur in Benedictione Ramorum et Candelarum.)" (n. 1379)
  · Caer. nn. 1620, 1379, pp. 476, 405 · both (M65 p. 382 is silent on the choir)
- **FC2** S0202 · Lumen ad revelationem and Nunc dimittis, the cantor beginning each verse; the candles given out · Caer.
  n. 1621 (1621b), p. 476 · both
- **FC3** S0202 · the procession "ordine et ritu infra n.° 1722 notatis": the stations, "alii Fratres stent semper versis
  vultibus ad invicem" (n. 1726), the return, Post partum and Erudi · Caer. nn. 1622, 1725-1729, pp. 476, 510-511 · both
- Found, not implemented (not this helper's files): M65 p. 382 "In Missa quæ sequitur benedictionem et processionem
  candelarum, omittitur confessio cum absolutione, una cum sequenti versiculo et oratione Aufer a nobis" (1960 form of
  Candlemas, like data/ashes.js foot60 for Ash Wednesday).

### Processions (Caer. Pars IV c. 2 a. 1, tools/caer/text/p4c2a1.txt; x 'sun3' = a Sunday dated 15-21, js/app.js friarsX)
- **F58** end of Mass, third Sunday of the month · "Cum in Ecclesiis nostris in tertia Dominica mensis soleat sacratissima
  Eucharistia processionaliter etiam extra Ecclesiam circumferri ... ideo Missa hora competenti celebrabitur, in qua duæ Hostiæ
  consecrantur" (n. 1739, p. 514); "Cantoribus inchoantibus Hymnum, Acolythi cum Cruciferario surgant cum cereis accensis
  inchoantes Processionem; post quos sequuntur Fratres egredientes e Choro, bini et bini, cereos accensos manu gestantes"
  (n. 1742, p. 515); "Interim cantetur a Choro: Tantum ergo" (n. 1748, p. 516); at the blessing "Cantores et musici nihil
  quoque canere interim debent" (n. 1749, note, p. 517) · Caer. nn. 1739-1742, 1748-1749, pp. 514-517 · both · smc.
  Shown wherever the procession is made ("soleat"): the page cannot know whether a church makes it.
- Not drawn: the Rosary and Holy Name processions after Vespers (§§ III-IV, nn. 1731-1738), the Salve procession after
  Compline and the Saturday and fourth-Sunday processions (§§ VI-VIII, nn. 1754-1767) are not at the Mass. § II, the
  procession in the cloister before Mass after Terce (nn. 1722-1730), is the order of the Candlemas procession (n. 1723b):
  its friars' lines go with the anchor before Mass (task of 3 Dec, see the Candlemas lines below). § IX (feasts of saints of
  the Order, "in aliquibus locis") and § X (extraordinary processions) are local customs: not drawn.

### Masses for the dead (Caer. Pars IV c. 2 a. 7, tools/caer/text/p4c2a7.txt; x 'key:<Mass keys>')
- **F59** C114o (day of death) · "Quando in die Obitus, vel alia de causa solemniter pro Defunctis celebratur, Cantores omnia
  peragant ut in Festo Duplici. (V. n.° 1688.)" · Caer. n. 1998, p. 610 · both · smc
- **F60** S1113 (the four anniversaries of the Order all use this Mass, data/kalendar39.js, kalendar60.js) · "In quatuor
  Anniversariis Ordinis, Responsorium a duobus, Tractus a quatuor binis et binis cantetur, ut in Festo Simplici. Sequentia
  alternatim a Cantoribus et Choro cantetur." · Caer. n. 1998 (1998b), p. 611 · both · smc
- **F61** S1113 · "In Offertorio Cantor incipiat ℣. Hostias, quem totus Chorus prosequitur." · Caer. n. 1998 (1998b), p. 611 ·
  both · smc
- **F62** C114s (the weekly conventual Requiem, n. 1980) · "quando in Conventu celebrantur Vigiliæ pro Defunctis, post Missam
  fiat Processio per Claustrum mortuorum, aut saltem per Ecclesiam ... debet Sacrista pulsare campanulam ante finem Missæ"
  (n. 1999); the four stations and their responsories (n. 2001); one responsory only, in the church (n. 2002); De profundis or
  Miserere (n. 2003) · pp. 611-612 · both · smc
- Not drawn: the Office of the dead (§§ I-II, nn. 1972-1979); when the Requiem is impeded the procession still follows the
  Mass of the day (nn. 1981, 2000: the page cannot know the convent's week); the obsequies over a grave after the conventual
  Mass (§ VII, nn. 2004-2008), which concern a particular grave. nn. 1994-1997 (what is left out in Masses for the dead) are
  the Missal's own rubrics, already followed by the Order of Mass for the dead.

## Holy Week, 1939 (holyweek.html; data/friars.js FH.., key hw = the Mass keys; js/app.js friarsHw)
Source: Caer. Pars IV c. 1 a. 2 §§ 3-4, a. 3, a. 4, a. 5 (tools/caer/text/p4c1a2.txt ... p4c1a5.txt) and n. 790. Each line goes
after the HW_TEXT 1939 block whose Latin matches at.re (each checked: exactly one block). Only what the 1939 page does not
already print (its own rubrics already give e.g. the Penitential Psalms prostrate, the Communion of the friars, the
prostration after Mortem autem crucis, the kneeling at the repository).
- **FH1** Quad6 · Epistle In nomine Jesu · "fiat tum ab ipso, tum a cæteris Fratribus genuflexio" · nn. 1417, 775
- **FH2** Quad6, Quad6t, Quad6w, Quad6f · Emisit spiritum / Exspiravit / Tradidit spiritum · "Fratres vero in Choro prosternant se
  simul super formas, Chorus contra Chorum" · nn. 790, 1420 (1423, 1424, 1485)
- **FH3** Quad6f · the solemn prayers · stand turned to the altar, kneel at Flectamus genua (not for the Jews), bow at the name
  of Jesus · nn. 1486-1487
- **FH4** Quad6f · Ecce lignum · kneel and bow down on the forms until Crucis, in quo · nn. 790, 1497
- **FH5** Quad6f · the adoration of the cross: barefoot, three reverences, in order of rank · nn. 1499-1500
- **FH6**, **FH7** Quad6f · Super omnia; the prayer Respice prostrate · nn. 790, 1502
- **FH8** Quad6f · back at the altar with the Sacrament: kneel on either side, bow profoundly, candles lit to the end of the
  Communion · n. 1510
- **FH9** Quad6h · Prime: "dicatur Oratio Respice, ad quam Fratres inclinent" · n. 1435
- **FH10** Quad6h · Mandatum: "quæ dum cantantur, Fratres debent sedere in locis suis" · n. 1466
- **FH11** Quad6h · the Subprior's washing: "Interim Conventus stet cantando versis vultibus ad invicem" · n. 1470
- **FH12** Quad6h · after the repository: the watch "ante Sepulchrum" (Const. D. 1 C. 1 e) · n. 1453
- **FH13** Quad6s · Exsultet: "Chorus stet verso vultu ad Altare ... respondeat sicut in Missa" · n. 1526
- **FH14** Quad6s · the lessons "a quatuor Fratribus senioribus ex his qui sunt in Choro"; the Tracts alternately · nn. 1529, 1531
- **FH15** Quad6s · the Litany: two friars in surplices; "Fratribus stantibus versis vultibus ad Altare" · n. 1532
- **FH16** Quad6s · Gloria: "Fratres vero Cappas deponant" · n. 1533
- **FH17** Quad6s · Alleluia: the community rises at its beginning; the Tract by four friars · n. 1534

### Advent and Christmas (Caer. Pars IV c.1 a.1, nn. 1334-1374; helper 7, 3 Dec)
- **F64** Adv3w · collect (end) · "In Missa. « Ad primam Orationem non inclinent, nec prosternant se Fratres, sed stent versis
  vultibus ad Altare. » (Ord.)" · Caer. n. 1342, p. 393 · At the first prayer they stand facing the altar. · both · smc
- **F65** Adv3s · collect (end) · "Ad quinque primas Orationes stent Fratres versis vultibus ad Altare. (V. n.° 760.) Quinque
  Lectiones cum propriis titulis legantur ab iis quibus Cantor injunxerit, et in Superpelliceis." · Caer. n. 1343, p. 394 · both · smc
- **F66** Adv3s, Quad1s, EmbSatSept (the Masses whose parts include the hymn Benedictus es, chant 6986; not Pent0s, whose
  Benedictus es is an Alleluia verse, nor EmbSatSeptS) · rGr (start) · "« Hymnus Benedictus es, a duobus quibus Cantor
  injunxerit, in medio Chori cantatur sine Superpelliceis; cumque dixerint Patrum nostrorum, Chorus respondeat: Et laudabilis;
  similiter per singulos Versus. Interim dum cantatur Hymnus, stet Chorus contra Chorum, (et ad Gloria Patri inclinet);
  reinceptoque primo Versu Hymni a Fratribus qui cantaverunt, Chorus prosequatur incipiendo: Domine Deus. Prædicto modo fiat,
  quotiescumque prædictus Hymnus cantatur. Ad Orationem sequentem prosternant se Fratres, vel inclinent, si Festum fuerit. »
  (Ord.)" · Caer. n. 1343, p. 394 · both · smc
- **F67** Dec25_1 (Midnight Mass) · post (start) · 1939: M39 p. 20 "Hac nocte, dicta Communione, si fuerit Missa conventualis,
  dicuntur Laudes" + Caer. nn. 1360-1361, p. 399 (Lauds after the Communion: Quem vidistis without versicle or Deus in
  adjutorium; no chapter, hymn or versicle; the prior sits at the Epistle corner; he begins the antiphon Gloria at the Benedictus;
  incensing of the altar, ministers and choir; then Dominus vobiscum and the Postcommunion Da nobis). 1960: M65 p. 15 "Hac
  nocte, dicta antiphona ad Communionem, si Missa fuerit conventualis, absque versiculo et absque Deus, in adiutorium dicuntur
  Laudes. Dum Laudes a conventu dicuntur, celebrans cum ministris in presbyterio sedet, usquequo inchoanda fuerit antiphona ad
  Benedictus, quam celebrans stans ad altare in latere epistolæ, Cantore ei deferente, incipiat. … Deinde cantatur canticum
  Benedictus et fit incensatio altaris, ut alias in Laudibus" (read on the scan, pdf 38). The Lauds themselves are not drawn on
  the Mass page (only this rubric). · c only ("si fuerit Missa conventualis")

### Feasts of saints (Caer. Pars IV c.1 a.7, nn. 1605-1711; helper 7, 3 Dec)
- **F68** S0804 (St Dominic) · pre (before Mass) · "Ubi consuevit, finita Tertia, fiat solemnis Processio per Claustrum
  prout notatur n.° 1722. et cantentur sequentia: 1.° ℟. Mundum; 2.° ℟. Verbum; 3.° O spem miram; 4.° ad introitum Ecclesiæ
  Antiphona O lumen, Versiculus Ora pro nobis, etc... et Oratio diei. (Cærem. et Process.)" · Caer. n. 1664, p. 492 (n. 1722,
  p. 509) · both (Caer. only) · smc
- **F69** S0815 (Assumption) · pre · "Finita Tertia, fiat Processio prout notatur infra n.° 1722. et seq., et cantentur
  sequentia: 1.° ℟. Felix; 2.° ℟. Sicut cedrus; 3.° ℟. Quæ est ista; 4.° ad introitum Ecclesiæ Antiphona Ibo mihi; deinde
  Versiculus Exaltata et Oratio diei. (Ex Miss. et Process.)" · Caer. n. 1667, p. 493 · both · smc. NB the Caer. cites the
  Missal of its day; M39 has no such rubric (searched the text layer for "Sicut cedrus", "Finita Tertia").
- **F70-F72** S1102, S1102_2, S1102_3 (All Souls) · rIn / rGr / offerDial (end) · "Ad Missam, inchoationes fiunt a
  Cantoribus ut in Duplicibus. In Responsorio ℣. In memoria a duobus cantetur; Tractus Absolve a quatuor binis et binis. In
  Offertorio Versum Hostias et preces Cantores incipiant." · Caer. n. 1688, p. 499 · both · smc
- Not added (already drawn): n. 1647 (24 May, "Ad verba Salve, sancta Parens, Fratres in Choro utrumque genu flectunt")
  = F08 (x 'salve', n. 775); n. 1675 (Holy Cross, the genuflexion at In nomine Jesu in the Epistle) = F16 (n. 775).
- The All Souls procession (nn. 1689-1693): drawn after the Mass since Joseph's ruling of 3 Dec 14:12 (Q-C4): F79 below. The Rosary procession on Rosary Sunday (n. 1680b) is after Vespers (n. 1731).

### The altar, the vestments, the organ, the bells (Caer. Pars II c.1 a.2-a.5, nn. 488-631; helper A, 3 Dec)
All cal-neutral (Joseph 17:07/17:10: the 1939 rules in both calendars; no Codex Rubricarum number changes them).
- **F73** rKy (start) · x 'key:(?!(Adv[124]|7a|6a|5a|Quad[12356])$).*' + if 'sd,!req' (a Sunday or Double, not Requiem, not a
  violet Sunday; Gaudete and Laetare kept) · nn. 575-577 (when), 582, 587 (alternatim, the choir sings the first verse), 586
  (Responsory, Offertory, Communion, the repeat of the Introit), 591 (the cantor says the organ's verse aloud; all bow
  together, e.g. in the Gloria) · smc. Not drawn: n. 579 (the organ at Mass on Simples and simple octave days outside Advent
  and Lent; the site has no "Simple" condition) and n. 586 (never at the Offertory Recordare).
- **F74** rCr (start) · n. 589 "Symbolum ... non ab Organo, sed alternatim a Choro dextro et sinistro, vel a Cantoribus et
  toto Choro, silentibus omnibus Organis" · smc.
- **F76** rIn (start) · if 'req' · nn. 581 ("in quibuscumque Officiis et Missis Defunctorum non pulsentur Organa"), 594 (nor
  other instruments) · smc.
- **F77** canon (start) · as F73 · n. 593 "dum elevatur SS. Sacramentum in Missa, pulsentur graviori et dulciori sono" · smc.
- **F78** foot (start) · x 'cappa' (js/app.js friarsX: 1 Nov to Holy Saturday, and a Double, a Sunday of Advent or of
  Septuagesima-Lent, All Souls or Ash Wednesday) · nn. 568, 573 · smc.
- Bells (nn. 615-619): the Mass page already rings the small bell at the Sanctus and at each elevation (data/ordo.js rSa,
  canon; M39 varia-vi-7, ministri-xiv-1), as n. 615 has it: no line added. Colours (nn. 553-565): see the state file
  (votive Masses whose colour on the Mass page differs from M39 p. 56 and Caer. n. 559/562).

### All Souls' procession (Caer. nn. 1689-1693; Processionarium O.P. 1913, pp. 292-300; Joseph 3 Dec 14:12, ruling 1)
- **F79** S1102 · end (end) · x 'key:S1102' · the procession after the (first, sung) Mass, summarized · smc. Not on S1102_2 /
  S1102_3: M39 p. 609 "eamdem [primam] adhibeat, qui Missam cum cantu celebrat". The Mass page also links the Processions
  page (processions.html#defuncti) at the head and after the end of the Mass (js/app.js procOf, .after).

## Other friars' rubrics found, not drawn on the Mass page
- The Passion and Good Friday prostrations (n. 790): now drawn on holyweek.html (FH2, FH4, FH6, FH7, below).
- Good Friday: the Sanctus particles of the Improperia (n. 779): not drawn (the 1939 page prints the Improperia).
- The Seven Penitential Psalms before Mass (n. 784) and the Litany "ante Missam" (n. 741): not on the Mass page.
- The SS. Sacramentum exposed during Mass (nn. 799-806): the site's "Sacrament: exposed" option already covers the priest;
  for the choir n. 801-802 (genuflect on both knees when coming or going; stand uncovered): not added (rare).
- The venia for faults (nn. 793-797) and the server's venia after a private Mass (M39 p. 39, varia-vi-11): not for the choir.

## Differences between 1939 and 1960 (as drawn)
| Point | 1939 (M39 / Caer.) | 1960 (M65 1965 Ritus) |
|---|---|---|
| Asperges order | Master, cantors on Doubles, friars, lay brothers, seculars in choir | Master, cantors if in the middle, the Prior Provincial in his province, friars, cooperator brothers, the faithful |
| Flectamus genua | all kneel while it is sung | all kneel with the celebrant and pray in silence until Levate |
| Gloria tibi Domine | turn to the altar and sign themselves | sign themselves (no turning) |
| Et incarnatus est | all kneel | "omnes caput inclinant" (Q4) |
| Incensing of the community | at Gratias agamus, each friar in order | after the Secret, "per modum unius" before each side |
| Pax to the friars | Sundays, Doubles and above (subdeacon on the great solemnities) | every Mass not of a feria (subdeacon on I class feasts and votives) |
| Friars' Communion | Confiteor in the venia, Misereatur, Absolutionem; "Corpus Domini nostri … in vitam aeternam"; non-communicants prostrate | Ecce Agnus Dei, Domine non sum dignus x3; "Corpus Christi. ℟. Amen"; no Confiteor, venia or prostration printed (Q5) |

## Questions for Joseph
- **Q1** (n. 787) "in Missis propriis de Feria": does a feria per annum that repeats the Sunday's Mass (no proper Mass)
  count as a Mass "de Feria" (full prostrations, A), or as "Missa Dominicalis" (n. 788, B)? Built: A when the Office is of
  the feria (n. 788 read as the Sunday Mass "quae in Dominica non fuit celebrata", i.e. a resumed Sunday).
- **Q2** 1960: the Caeremoniale's day classes (nn. 787-789) are in 1939 terms. Built: the same tests on the 1960 engine
  (Lenten ferias; ferias, vigils and Requiems on a day whose Office is of the feria, outside Paschaltide; votive Masses on
  weekdays). Is that right, or did the Order change the prostrations after 1960 (no book here says)?
- **Q3** n. 707 (Low Mass): the friars kneel "a principio Missae usque ad ultimum Evangelium"; built: kneel throughout,
  rise for the Gospel, prostrations by the day (not at the prayers), genuflect at Et Verbum caro factum est. Should they
  stand for the last Gospel (the Caeremoniale does not say)?
- **Q4** 1960, Credo: M65 p. xlviii n. 13 has "omnes caput inclinant" at Et incarnatus est (in the 1965 text, where the
  celebrant may sing the Credo at the sedile with the choir). Built: as M65 prints (bow). Keep, or kneel as in 1939?
- **Q5** 1960, the friars' Communion: M65 p. l (1965) has no Confiteor, venia or prostration of the non-communicants, and
  gives "Ecce Agnus Dei … Corpus Christi. Amen". The site's 1960 Order of Mass still shows the 1939 Communion of the friars
  (ORDO.commConv). Should the 1960 calendar follow M65's 1965 Communion rite? (Not changed: the coordinator owns ordo.js.)
  Built for "For friars" in 1960: F39 (venia) and F40 (prostration) are shown with that 1939 Communion, as long as the
  site shows it in 1960; they go if the 1960 Communion follows M65.
- **Q6** M65 is the 1965 Missal: for the 1960 calendar, should any rubric of the 1965 Ritus (F15, F25, F27, F29, F37) be
  replaced by the 1939 one, if Joseph wants the rubrics as of 1960-1964 rather than 1965? We have no 1960-62 Ritus.
