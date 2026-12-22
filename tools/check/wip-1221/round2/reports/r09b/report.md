# r09b: the TEXTS of the 1909 Office, first delivery (22 Dec 2026)
Worktree /tmp/wt-r09b (base v615), uncommitted. No .py file changed. Every correction below was read on the page image unless its line says otherwise. "pdf" = page of the pdf; vol. 1 pdf = page + 86. Dates: the days whose live text changed.

## 1. Summary
- Live data (data/office1909): 1725 Latin lines changed on 344 days (1310 places where only accents or capitals change, 1046 where letters or stops change, most of these "allelúja" -> "allelúia"), the 23 marks "in præparatione" up to 28 February filled, 145 English lines. common.json and psalter/ unchanged. No row, Hour or title changed.
- Sources: 35 changed files of tools/b09/fix and the new fix/tempora_hymni.json; also labels1909.json, lessons1909.json, propers_fix.json, psalter1909.json, read09/octave1909.json, read09/octfill.json, read09/pretiosa1909.json.
- Rebuild with the unchanged builder, all 426 days, old texts against new: 752 distinct Latin pairs, 1444 places, 335 days; psalter the same. 128 placeholders gone, 2 line breaks, the rest words. One thing besides: on 30 June the builder no longer adds its rubric "℟℟. de Communi ... cum duplici Allelúia" at Terce, Sext and None, now that the feast has its own responsories.
- tools/check/qc_office.py 1909: 8 kinds of fault (9 before); "in præparatione" 125 (148 before). tools/check/orank_rules54.js: 0 failures.

## 2. To merge
- r09a has rebuilt 14 Jan to 28 Feb. Take his day files, then run `python3 /tmp/qc/out/r09b/apply_pairs.py <data/office1909> --write`: it puts these words in line by line (line_pairs.json, 751 lines) and leaves everything else alone; a second run changes nothing. Tried on the old live data: gives the same Latin as this worktree, but for the filled gaps. On a dry run over r09a's data it changes 1667 Latin lines on 341 days, and no old reading of mine is left after it.
- The gaps of 14 Jan to 28 Feb are filled in both worktrees with the same words. Only mine: 11 Jan (Gospel at the Pretiosa).
- build.py: `NOTOK_C9` and `NOTOK_HY9` can be emptied: all their doubtful letters are settled (section 9). Line 888: "irascéris" -> "irásceris" (v1 pdf 239), corrected in the live data only.
- HYWORDS9 lacks "Et réserans Paradísum" (Ad cenam Agni, v1 pdf 215) and "Cujus" for "Cuius". The hymn of 14 and 21 March (Pange lingua, Lustris sex) still has the other edition's words in the live data of those two days: the right text is in fix/tempora_hymni.json, to come with your March delivery.
- Martyrology: the paragraphs "Sabbato ante Dominicam ..." (15 Aug, 8 Sept, 1 Oct, 6 Nov) belong to that Saturday only; the builder reads them on the fixed day.

## 3. The book's own errata (v1 pdf 1559, v2 pdf 1367, both read on the image)
| place | correction | state |
|---|---|---|
| v1 p. 9 | trepidavérunt | was right (Ps 13) |
| v1 p. 51 | sigillátim | was right (Ps 32:15) |
| v1 p. 196 | séquitur ut | was right |
| v1 p. 201 | Ex Patri -> Ex Patre | source and 25 Dec 2026, 1 Jan 2027 were right; 25 Dec 2027 Matins corrected in the data |
| v1 p. 242 | Ex hoc loco | was right |
| v1 p. 291, pdf 377 | propria -> prima | corrected in tempora_nat.json (rubric, not shown on the site) |
| v1 p. 295, pdf 381 | "et nisi in Officio Defunctorum" left out | corrected in tempora_nat.json (rubric, not shown). Its effect (Et ne nos before the lessons of the Dead, 2 Nov) is for the builder: part09d B1 |
| v1 p. 861, pdf 947 | Póntifem -> Póntifex | corrected, 3 March |
| v1 p. 1047, pdf 1133 | videdátur -> videbátur | corrected, 8 July |
| v2 p. 170, pdf 252 | firmát -> firmáti | corrected, 23 May None |
| v2 p. 185, pdf 267 | Jesu Christi -> Jesu Christe | corrected, 27 May to 3 June Prime |
| v2 p. 186 | Miséricors | was right |
| v2 p. 476 | S. Venantius: Simplex | calendar was right |
| v2 p. 486, pdf 568 | Vírginis -> Vírgines | corrected, 24 May Vespers (with "pueríque"); English made new |
| v2 p. 603, pdf 685 | María -> Maríam | corrected, 16 July, ℟. vij |

## 4. Gaps filled up to 28 February (v1; each page read twice)
| day, Hour, cell, line | text | page | pdf |
|---|---|---|---|
| 2027-01-11 Prima 12,8 | Secúndum Matthæum. Cap. 11. In illo témpore: Respóndens Jesus dixit: Confíteor tibi Pater, Dómine cæli et terræ, quia abscondísti hæc a sapiéntibus, et prudéntibus, et revelásti ea párvulis. Tu autem Dómine miserére nostri. ℟. Deo grátias. | 809 | 895 |
| 2027-01-15 Vespera 11,2 | Ant. Ista est Virgo sápiens, quam Dóminus vigilántem invénit: quæ accépta lámpade sumpsit secum óleum, et veniénte Dómino introívit cum eo ad núptias. | 87* | 1393 |
| 2027-01-26 Laudes 12,2 | Ant. O Virgo, o Doctor, o vigil reconciliatiónis miníster, preces nostras benígne súscipe, et indignatiónem Júdicis a nobis avérte. | 851 | 937 |
| 2027-01-26 Laudes 12,3 | ℣. Justus germinábit sicut lílium. ℟. Et florébit in ætérnum ante Dóminum. | 850 | 936 |
| 2027-01-26 Vespera 12,1 | Ant. Piis Raymúndi précibus, educ nos Dómine de domo servitútis peccáti, in libertátem glóriæ filiórum tuórum. | 851 | 937 |
| 2027-01-26 Vespera 12,2 | ℣. Ora pro nobis beáte Raymúnde. ℟. Ut digni efficiámur promissiónibus Christi. | 845, 851 | 931 |
| 2027-01-28 Vespera 14,1 | Ant. Iste Sanctus digne in memóriam vértitur hóminum, qui ad gáudium tránsiit angelórum. | 78* | 1384 |
| 2027-01-28 Vespera 14,2 | ℣. Justum dedúxit Dóminus per vias rectas. ℟. Et osténdit illi regnum Dei. | 78* | 1384 |
| 2027-01-29 Laudes 13,1 | Ant. Beátus ille servus, quem cum vénerit Dóminus, et pulsáverit jánuam, invénerit vigilántem. | 76*, 75* | 1382 |
| 2027-01-29 Laudes 13,2 | ℣. Justus ut palma florébit in domo Dómini. ℟. Sicut cedrus Líbani multiplicábitur. | 76* | 1382 |
| 2027-02-17 Vespera 14,1 | Ant. O supérni Sponsa amóris, Christi plagis decoráta, ante thronum Redemptóris esto supplex advocáta pro cœtu fidélium. | 911 | 997 |
| 2027-02-17 Vespera 14,2 | ℣. Ora pro nobis beáta Catharína. ℟. Ut digni efficiámur promissiónibus Christi. | 911 | 997 |
| 2027-02-18 Vespera 13,1 | Ant. O supérni Sponsa amóris, Christi plagis decoráta, ante thronum Redemptóris esto supplex advocáta pro cœtu fidélium. | 911 | 997 |
| 2027-02-18 Vespera 13,2 | ℣. Ora pro nobis beáta Catharína. ℟. Ut digni efficiámur promissiónibus Christi. | 911 | 997 |
| 2027-02-19 Laudes 13,1 | Ant. Visitávit ex alto Dóminus Sponsam suam in sanctitáte et justítia incedéntem coram ipso ómnibus diébus vitæ suæ. | 910 | 996 |
| 2027-02-19 Laudes 13,2 | ℣. Adducéntur regi vírgines post eam. ℟. Próximæ ejus afferéntur tibi. | 910 | 996 |
| 2027-02-19 Vespera 13,1 | Ant. Exsultávit ánima mea in Deo meo, quia índuit me vestiménto salútis et induménto justítiæ, quasi sponsam ornátam monílibus suis. | 906 | 992 |
| 2027-02-19 Vespera 13,2 | ℣. Ora pro nobis beáta Catharína. ℟. Ut digni efficiámur promissiónibus Christi. | 906, 911 | 992 |
| 2027-01-26 Vespera 1,ant. | Ant. Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit illis: Sedéte hic, donec vadam illuc et orem. | 592, 581 | 667 |
| 2027-01-26 Vespera 2,ant. | Ant. Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit illis: Sedéte hic, donec vadam illuc et orem. | 592, 581 | 667 |
| 2027-01-26 Vespera 3,ant. | Ant. Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit illis: Sedéte hic, donec vadam illuc et orem. | 592, 581 | 667 |
| 2027-01-26 Vespera 4,ant. | Ant. Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit illis: Sedéte hic, donec vadam illuc et orem. | 592, 581 | 667 |
| 2027-01-26 Vespera 5,ant. | Ant. Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit illis: Sedéte hic, donec vadam illuc et orem. | 592, 581 | 667 |
Filed in fix/gaps09_fill.json with the reason of each. English: the filed one (en24.json, Douay-Rheims for the Gospel), for S. Raymund's two and "Venit Jesus" that of r09a.
S. Paul the Hermit, 28 Jan V: the second Memoria of a Confessor in ij. Vespers is "Iste Sanctus", ℣. "Justum dedúxit" (p. 78*, pdf 1384, image); 29 Jan L "Beátus ille servus" (p. 76*).

In the sources only (the live data had them by hand): Epiphany, ante Laudes "Vídimus stellam ejus" (v1 p. 256, pdf 342); Purification, antiphons and ℣℣. of Nocturns II and III (v2 pdf 1118-1121, sent there by v1 pdf 965); short responsories of 30 feasts (90) brought to the form the builder reads; the damaged letters of the Commons (section 9).

Still marked up to 28 February: 4 Feb, the Anniversary (left alone, as told). After it 105 marks on 38 days, the first 23 March 2027; 19 more on 8 days already past (Nov, Dec 2026).

## 5. The ten machine-read Offices (fix/s_machine09.json): new finding
"Oratio in Monte Oliveti" (26 Jan), "Translatio S. Catharinæ" (4 Feb), "SS. Lanceæ" (19 Feb), "Commemoratio Passionis" (20 Feb in the live data), "SS. Sindonis" (26 Feb), "SS. Quinque Vulnerum" (5 March), "Pretiosissimi Sanguinis" (12 March), "Compassio B.M.V." (20 March), "SS. Cordis Jesu" (4 June), "SS. Rosarii" (3 Oct) were put on the site from a machine reading never compared with the page (about 115 pages).
Done now: compared with the second text layer of the same pages and with the vocabulary of both Offices; 34 wrong words and 406 accents corrected, on crops of the page. Where the crop cut or missed the word, the accent follows the same word elsewhere in the book. NOT done: a full reading of these pages line by line. Stops, and words wrong but real, may remain. Proposed as the first work of the next delivery, soonest feast first.

Words:
- SS. Lanceæ et Clavorum D. N. J. C.: super habitatóres Jerúalem -> super habitatóres Jerúsalem (v1 pdf 708/702) x1; 2027-02-19
- SS. Lanceæ et Clavorum D. N. J. C.: speciáliter foveánus -> speciáliter foveámus (v1 pdf 706) x1; 2027-02-19
- SS. Lanceæ et Clavorum D. N. J. C.: vúnere isto -> vúlnere isto (v1 pdf 708) x1; 2027-02-19
- SS. Lanceæ et Clavorum D. N. J. C.: mór tui -> mórtui (v1 pdf 709) x1; 2027-02-19
- SS. Sindonis D. N. J. C.: induménttum -> induméntum (v1 pdf 713) x1; 2027-02-26
- SS. Sindonis D. N. J. C.: considísti -> conscidísti (v1 pdf 716) x1; 2027-02-26
- SS. Sindonis D. N. J. C.: póssuit -> pósuit (v1 pdf 714) x1; 2027-02-26
- SS. Sindonis D. N. J. C.: magisteriúnque -> magisteriúmque (v1 pdf 717) x1; 2027-02-26
- SS. Sindonis D. N. J. C.: Crucíxi -> Crucifíxi (v1 pdf 720) x1; 2027-02-26
- SS. Quinque Vulnerum D. N. J. C.: subsanarétur -> subsannarétur (v1 pdf 724) x1; 2027-03-04
- SS. Quinque Vulnerum D. N. J. C.: inágo -> imágo (v1 pdf 732) x1; 2027-03-05
- SS. Quinque Vulnerum D. N. J. C.: flagélis -> flagéllis (v1 pdf 734) x1; 2027-03-05
- SS. Quinque Vulnerum D. N. J. C.: exciccáta -> exsiccáta (v1 pdf 731) x1; 2027-03-05
- Pretiosissimi Sanguinis D. N. J. C.: creaciónis -> creatiónis (v1 pdf 734) x1; 2027-03-11, 2027-03-12
- Pretiosissimi Sanguinis D. N. J. C.: prórium -> próprium (v1 pdf 734, 737) x2; 2027-03-11, 2027-03-12
- Pretiosissimi Sanguinis D. N. J. C.: súveni -> súbveni (v1 pdf 744) x1; 2027-03-12
- Pretiosissimi Sanguinis D. N. J. C.: impósiitum -> impósitum (v1 pdf 740) x1; 2027-03-12
- Pretiosissimi Sanguinis D. N. J. C.: Ságuine -> Sánguine (v1 pdf 747) x1; 2027-02-20, 2027-03-12
- Compassio B. Mariæ: V IDE Dómine -> Vide Dómine (v1 pdf 751) x1; 2027-03-20
- Compassio B. Mariæ: Joánes -> Joánnes (v1 pdf 754) x1; 2027-03-20
- Compassio B. Mariæ: Paułum -> Paulum (v1 pdf 755) x1; 2027-03-20
- Compassio B. Mariæ: dimítere -> dimíttere (v1 pdf 755) x1; 2027-03-20
- Oratio D. N. J. C. in Monte Oliveti: O rate -> Oráte (v1 pdf 669) x1; 2027-01-26
- Oratio D. N. J. C. in Monte Oliveti: Ságuinis -> Sánguinis (v1 pdf 667) x1; 2027-01-26
- Oratio D. N. J. C. in Monte Oliveti: Clympo -> Olympo (v1 pdf 667) x1; 2027-01-26
- Commemoratio Passionis D. N. J. C.: Phi1ipp -> Philipp (v1 pdf 678, 691) x2; 2027-02-20
- Commemoratio Passionis D. N. J. C.: Ságuine -> Sánguine (v1 pdf 679) x1; 2027-02-20, 2027-03-12
- Commemoratio Passionis D. N. J. C.: annuntiaciónis -> annuntiatiónis (v1 pdf 684) x1; 2027-02-20
- Commemoratio Passionis D. N. J. C.: perquem -> per quem (v1 pdf 682) x1; 2027-02-20
- Translatio S. Catharinæ Senensis V. O. P.: fuísent -> fuíssent (v1 pdf 697) x1; 2027-02-04
- Translatio S. Catharinæ Senensis V. O. P.: Pónifex -> Póntifex (v1 pdf 697) x1; -
- Translatio S. Catharinæ Senensis V. O. P.: córporer -> córpore (v1 pdf 698) x1; -
- Festum SS. Cordis Jesu: Psa1m -> Psalm (v2 pdf 466-470) x1; 2027-06-04
- Festivitas SS. Rosarii B. Mariæ Virg.: Ecc1i -> Eccli (v2 pdf 918) x4; 2027-10-03

Accents:
- SS. Lanceæ et Clavorum D. N. J. C.: exivit -> exívit x4; vivificum -> vivíficum; figitis -> fígitis x2; Venite -> Veníte; ministra -> minístra; sacratis -> sacrátis; militum -> mílitum x6; continuo -> contínuo; illitæ -> íllitæ; Augustini -> Augustíni; Joannem -> Joánnem; spiritum -> spíritum x2; ablutionem -> ablutiónem x4; configent -> confígent; sacratíssíma -> sacratíssima; divinæ -> divínæ x3; illius -> illíus; affixus -> affíxus; quíque -> quique; igitur -> ígitur; prædicti -> prædícti; ipsius -> ipsíus; Evangelista -> Evangelísta; diceret -> díceret; sånguine -> sánguine; véterí -> véteri; peccatis -> peccátis
- SS. Sindonis D. N. J. C.: sindone -> síndone x2; vestigia -> vestígia; reliquisti -> reliquísti; resurrectionis -> resurrectiónis; Síndon -> Sindon; infixam -> infíxam; animam -> ánimam; corruptionem -> corruptiónem; introivit -> introívit x2; Dirís -> Diris; induit -> índuit x2; sabbatum -> sábbatum; novissimum -> novíssimum; impios -> ímpios; divitem -> dívitem; scientia -> sciéntia; dicerent -> dícerent x2; innocens -> ínnocens; propriæ -> própriæ; généra -> génera; fidei -> fídei x3; compárátur -> comparátur; dicitur -> dícitur; sabbati -> sábbati; Sabbati -> Sábbati; Sabbatum -> Sábbatum; crucifixus -> crucifíxus; accepisset -> accepísset; Sabbato -> Sábbato; Resurrectionis -> Resurrectiónis; événtum -> evéntum; divitum -> dívitum; significat -> signíficat; vidimus -> vídimus; filii -> fílii x2; relinquens -> relínquens; exemplum -> exémplum
- SS. Quinque Vulnerum D. N. J. C.: tribue -> tríbue; sæclí -> sæcli; militum -> mílitum x2; continuo -> contínuo; vidimus -> vídimus; unusquisque -> unusquísque; judicio -> judício; sanguinis -> sánguinis; configitur -> confígitur; caritatis -> caritátis; peccatis -> peccátis; filii -> fílii; impietas -> impíetas; inferos -> ínferos; existimant -> exístimant; mortuum -> mórtuum; omnibus -> ómnibus; début -> débuit; fieret -> fíeret; inimica -> inimíca; filios -> fílios; Salvatoris -> Salvatóris; ideo -> ídeo; tulít -> tulit; vulneratus -> vulnerátus; confixæ -> confíxæ; coronatus -> coronátus
- Pretiosissimi Sanguinis D. N. J. C.: assistens -> assístens x4; Sanguine -> Sánguine x7; lætitiam -> lætítiam; Venite -> Veníte x2; vindice -> víndice; scientiæ -> sciéntiæ; inclyte -> ínclyte; triginta -> trigínta; proficeret -> profíceret; militum -> mílitum; peccatis -> peccátis; introivit -> introívit; pignora -> pígnora; stringitur -> stríngitur; Spiritu -> Spíritu; sánguis -> sanguis x2; accepisset -> accepísset; Joannem -> Joánnem; vitulæ -> vítulæ; sanctificat -> sanctíficat; Spiritum -> Spíritum; confessionem -> confessiónem; invicem -> ínvicem; Dominici -> Domínici; viderit -> víderit; auditor -> audítor; significans -> signíficans; Evangélista -> Evangelísta; diceret -> díceret; corruptibilibus -> corruptibílibus; sanguine -> sánguine; nolite -> nolíte; fieri -> fíeri; igitur -> ígitur; ablutionem -> ablutiónem; Sánguis -> Sanguis x2
- Compassio B. Mariæ: supplicii -> supplícii; stimulus -> stímulus; Genitricis -> Genitrícis; crucifixum -> crucifíxum x2; benedictæ -> benedíctæ; pertransivit -> pertransívit; illius -> íllius; Matrisque -> Matrísque x2; miseris -> míseris; auditus -> audítus; innocens -> ínnocens; stipiti -> stípiti; Vírgo -> Virgo; pía -> pia; Maria -> María x2; Augustini -> Augustíni; Joannem -> Joánnem; filia -> fília x2; contritio -> contrítio; pupilla -> pupílla; ipsius -> ipsíus; nonnisi -> nonnísi; nequibat -> nequíbat; filius -> fílius x3; crimina -> crímina; fuissent -> fuíssent; prædixerat -> prædíxerat; divina -> divína; faciendum -> faciéndum; ministros -> minístros; filiis -> fíliis x3; filii -> fílii; filium -> fílium; quodammodo -> quodámmodo; indicat -> índicat; reliquimus -> relíquimus; officia -> offícia; itineris -> itíneris; occidere -> occídere; filií -> fílii; crucifixis -> crucifíxis; dimisit -> dimísit; resurrectionem -> resurrectiónem; filios -> fílios; vidisset -> vidísset; mulieres -> mulíeres; Filium -> Fílium; benedicta -> benedícta; benedicat -> benedícat
- Oratio D. N. J. C. in Monte Oliveti: dicitur -> dícitur; discipulos -> discípulos; vivifica -> vivífica; pusillum -> pusíllum; prolixius -> prolíxius; invenire -> inveníre; invicem -> ínvicem; errore -> erróre; Filius -> Fílius x3; síne -> sine; innocens -> ínnocens; delictis -> delíctis; agonia -> agonía; efficacissima -> efficacíssima; effudisse -> effudísse; quæsierat -> quæsíerat; militiam -> milítiam; religio -> relígio; Filii -> Fílii; expetivit -> expetívit; humíliántis -> humiliántis; fieri -> fíeri; infirma -> infírma
- Commemoratio Passionis D. N. J. C.: transitis -> transítis; imitandum -> imitándum; resurrectionis -> resurrectiónis; impetit -> ímpetit; improbo -> ímprobo; sanguine -> sánguine x3; impetum -> ímpetum; innocens -> ínnocens; Infigit -> Infígit; improbis -> ímprobis; assidue -> assídue; crucifixum -> crucifíxum; ísta -> ista; inimici -> inimíci; cogitationes -> cogitatiónes; quæsivi -> quæsívi; sentite -> sentíte; semetipsum -> semetípsum x2; affixus -> affíxus; victima -> víctima x2; militum -> mílitum; Joannis -> Joánnis; medium -> médium; Filii -> Fílii; ipsius -> ipsíus x2; delicto -> delícto; delictum -> delíctum x3; condemnationem -> condemnatiónem; justitiam -> justítiam; justificationem -> justificatiónem; baptismum -> baptísmum; crucífixus -> crucifíxus; carissimi -> caríssimi; dignitas -> dígnitas; diligit -> díligit; afficitur -> affícitur; misero -> mísero; sitire -> sitíre; concupiscit -> concupíscit; persecútí -> persecúti; sabbato -> sábbato; milites -> mílites; Prophetia -> Prophetía; quadraginta -> quadragínta; matutinis -> matutínis
- Translatio S. Catharinæ Senensis V. O. P.: spirituum -> spirítuum; nequitia -> nequítia; Sidera -> Sídera; rívis -> rivis; Crimina -> Crímina; Catharinæ -> Catharínæ; dubio -> dúbio; beneficia -> benefícia; orationibus -> oratiónibus; dedisti -> dedísti; Litteræ -> Lítteræ; Niteris -> Níteris x2; pótuít -> pótuit; filia -> fília; deliciis -> delíciis; vínum -> vinum; fieri -> fíeri x2; crucifixus -> crucifíxus; Antoninus -> Antonínus x2; principibus -> princípibus; fieret -> fíeret; transmiserat -> transmíserat; dixisse -> dixísse; itaque -> ítaque; rectores -> rectóres; fuisse -> fuísse; minimum -> mínimum; invenitur -> invenítur; supernis -> supérnis; suscipitur -> suscípitur; Ecclesiæ -> Ecclésiæ; Dominicæ -> Domínicæ; latère -> latére; vivido -> vívido; ancilla -> ancílla; Vígo -> Virgo; virginibus -> virgínibus; Virgini -> Vírgini; rationem -> ratiónem; servire -> servíre
- Festum SS. Cordis Jesu: filiæ -> fíliæ; lætitiæ -> lætítiæ; sanctissimi -> sanctíssimi; indui -> índui; bonitatis -> bonitátis; participes -> partícipes; innocens -> ínnocens x2; suavissimis -> suavíssimis x2; invocant -> ínvocant x2; caritatis -> caritátis x2; victimam -> víctimam; Domini -> Dómini x2; benedicite -> benedícite; parietem -> paríetem; reconciliet -> reconcíliet; semetipso -> semetípso; possitis -> possítis; intelligimus -> intellígimus; generationes -> generatiónes; frátris -> fratris; constringere -> constríngere; sítim -> sitim; diceret -> díceret; adímpleátur -> adimpleátur
- Festivitas SS. Rosarii B. Mariæ Virg.: OBAUDITE -> Obaudíte; adjutrici -> adjutríci x2; filiæ -> fíliæ; Mariæ -> Maríæ x2; Virginis -> Vírginis x3; promittunt -> promíttunt; sanguine -> sánguine; immolat -> ímmolat; spiritum -> spíritum; Jérícho -> Jéricho; incisus -> incísus; Transite -> Transíte; Spiritus -> Spíritus; sitient -> sítient; impie -> ímpie; vitia -> vítia; incredibili -> incredíbili; fuisse -> fuísse; litteris -> lítteris; insignem -> insígnem; Genitricis -> Genitrícis; fieri -> fíeri; instituit -> instítuit; annuam -> ánnuam; similem -> símilem; pestiferam -> pestíferam; potentissime -> potentíssime; salutiferam -> salutíferam; Maria -> María; cogitatione -> cogitatióne; imperans -> ímperans; maligno -> malígno; propitius -> propítius
- First words of pieces (the book prints them in capitals without accents; the site restores them, house rule; not from the image): Accípiens, Angústia, Attrítus, Audístis, Audíte, Audítis, Benedíctus, Caríssimi, Circumspéxi, Clamórem, Comméndat, Confíxus, Consummátum, Cæléstis, Debémus, Deínde, Diligéntibus, Disciplína, Divínis, Dénique, Díscite, Dómine, Egredímini, Expávit, Festívis, Floréte, Flébilem, Flúctuat, Fáciem, Generatiónem, Glória, Glóriam, Grátias, Habéntes, Homilía, Humáno, Hábuit, Inclína, Intervéniat, Isaíæ, Láudibus, Lætáre, Matérna, Miríficam, Morális, Mystérium, Mæréntes, Mílites, Nitóre, Obaudíte, Omnípotens, Oráte, Pacíficans, Perpénde, Quicúmque, Regína, Réspice, Salvéte, Solúta, Sáucium, Súppetent, Tenebántur, Trádidit, Vigilánti, Vigiláte, Víndicem, Vínea, Vírginis

## 6. Wrong words elsewhere
| old | new | place | days |
|---|---|---|---|
| rebus símilc dícitur | rebus símile dícitur | v1 pdf 813 | 2026-11-27, 2026-12-22, 2027-03-09, 2027-06-17 and 6 more |
| inaráta ager | inarátus ager | v1 pdf 798 | 2026-12-08, 2027-12-08 |
| In Palestinam proféctus | In Palæstínam proféctus | v1 pdf 785 | 2026-12-09, 2027-12-06 |
| Pacíhcans | Pacíficans | v1 pdf 726 | 2027-03-05 |
| desderávimus | desiderávimus | v1 pdf 714 | 2027-03-05 |
| hacque tuo dignos | facque tuo dignos | v1 pdf 96 | 2027-06-20, 2027-06-27, 2027-09-12, 2027-10-17 and 1 more |
| non sústinet natúræ expectáre | non sústinet natúræ exspectáre | v2 pdf 650 | 2027-07-02 |
| méntibus exequámur | méntibus exsequámur | v2 pdf 826 | 2027-08-30, 2027-08-31 |
| duriória pœniténtiæ | durióris pœniténtiæ | v2 pdf 959 | 2027-10-10 |
| repélleret flagitávit | repéllerent flagitávit | v2 pdf 964 | 2027-10-12 |
| ad Sépram | ad Séparam | v1 pdf 1261 | 2027-05-22, 2027-10-25 |
| rerum seculárium | rerum sæculárium | v2 pdf 442 | 2027-10-31 |
| Dómimine, nonne | Dómine, nonne | v1 pdf 408 | 2027-11-07 |
| luce nos spirituális Grátiæ | luce nos spiritális Grátiæ | v2 pdf 1055 | 2026-11-11, 2027-11-11 |
| tot inter dévios | tot inter déviis | v1 pdf 790 | 2026-12-08, 2026-12-11, 2026-12-12, 2026-12-15 and 2 more |
| virtus virginitátis, sed magis | virtus virgínitas, sed magis | v1 pdf 808 | 2026-12-10, 2027-12-10 |
| Vidísti Dómine agónem meum | Vidísti Dómine, et spectásti agónem meum | v1 pdf 972 | 2027-02-05 |
| millésimo trecentésimo septuagésimo tértio | millésimo tercentésimo septuagésimo tértio | v1 pdf 971 | 2027-03-15 |
| stúdio mirabíliter ársit | stúdio mirabíliter árserat | v1 pdf 1291 | 2027-06-09 |
| Utróque modo crucem túlerat | Utróque modo crucem suam túlerat | v2 pdf 502 | 2027-06-15 |
| consummáta última diéi mérita | consummáta últimi diéi mérita | v2 pdf 621 | 2027-06-24 |
| ipso summo anguláre lápide | ipso summo angulári lápide | v1 pdf 1332 | 2027-06-29 |
| in quam fúerat a Domitiáno | in qua fúerat a Domitiáno | v1 pdf 1227 | 2027-07-10 |
| esset béstia, et perísset corpus | esset béstia, et periísset corpus | v2 pdf 897 | 2027-05-08, 2027-09-29 |
| Evangelístæ, tanquam cum hómine | Evangelístæ, tamquam cum hómine | v1 pdf 882 | 2027-07-10 |
| tantæ sessiónis indígnum | tantæ sessiónis prorsus indígnum | v1 pdf 1193 | 2027-04-25 |
| ut zelótes Vírginis Sponsus | ut zelótes Vírginum Sponsus | v1 pdf 1275 | 2027-11-10 |
| vírginum píssima | vírginum piíssima | v2 pdf 653 | 2027-07-03, 2027-07-04, 2027-07-05, 2027-07-06 and 2 more |
| Pius Séptimus Póntifem Máximus | Pius Séptimus Póntifex Máximus | v1 p. 861, pdf 947; ERRATA v1 pdf 1559 | 2027-03-03 |
| áera extólli videdátur | áera extólli videbátur | v1 p. 1047, pdf 1133; ERRATA | 2027-07-08 |
| cæli firmát sunt | cæli firmáti sunt | v2 p. 170, pdf 252; ERRATA v2 pdf 1367 | 2027-05-23 |
| Jesu Christi Fili Dei vivi | Jesu Christe Fili Dei vivi | v2 p. 185, pdf 267; ERRATA | 2027-05-27, 2027-05-28, 2027-05-29, 2027-05-30 and 4 more |
| Virginis castæ puerique | Vírgines castæ pueríque | v2 p. 486, pdf 568; ERRATA | 2027-05-24 |
| rosam génuit Judæa María | rosam génuit Judæa Maríam | v2 p. 603, pdf 685; ERRATA | 2027-07-16 |
| Ex Patri Patris Unice | Ex Patre Patris Unice | v1 p. 201, pdf 287; ERRATA | 2027-12-25 |
| <r>Eccli. 45.</r> Dilectus Deo, et homínibus, cujus memória in benedictióne est: símilem illum fecit in glória | <r>Eccli. 45.</r> Dilectus Deo, et homínibus, cujus memória in benedictióne est: símilem illum fecit in glória sanctórum. <r>℟.</r> Deo grát | v1 pdf 864, 868; v2 pdf 449, 450, 455, 1052, 1056, 1070 (read on the image) [fix/gaps09_fill.json] | - |
| Stolam glóriæ induit eum. | Stolam glóriæ índuit eum. | v1 pdf 864, 868; v2 pdf 449, 450, 455, 1052, 1056, 1070 (read on the image) [fix/s_decfeb.json] | 2026-11-11, 2026-11-12, 2026-11-13, 2026-11-14 and 15 more |
| Magister dicit., pag. 15. | Magíster dicit: Tempus meum prope est: apud te fácio Pascha cum discípulis meis. | v1 pdf 490 and 501 give the cue, v1 p. 15 (pdf 101) the antiphon in full (read on the image) [fix/tempora_quad.json] | 2027-03-14, 2027-03-21 |
| Magíster dicit., pag. 15. | Magíster dicit: Tempus meum prope est: apud te fácio Pascha cum discípulis meis. | v1 pdf 490 and 501 give the cue, v1 p. 15 (pdf 101) the antiphon in full (read on the image) [fix/tempora_t1.json] | 2027-03-14, 2027-03-21 |
| (field "al" missing) | Vídimus stellam ejus in Oriénte. / Et vénimus adoráre eum. | v1 p. 256, pdf 342 (read on the image) [fix/tempora_nat.json] | - |
| in sua propria Dominica | in sua prima Dominica | ERRATA v1 pdf 1559: p. 291 (pdf 377), "propria" lege "prima" [fix/tempora_nat.json] | - |
| nisi in triduo ante Pascha, et nisi in Officio Defunctorum. | nisi in triduo ante Pascha. | ERRATA v1 pdf 1559: p. 295 (pdf 381), "et nisi in Officio Defunctorum" to be left out [fix/tempora_nat.json] | - |
| Ora pro nobis beáta N. | Ora pro nobis beáta Angela. | the Common (v1 p. 86*) with her name [fix/s_mayjun.json] | 2027-06-08 |
| allelúja | allelúia | the book prints "allelúia" (e.g. v1 pdf 215, 239, 240); psalter1909.json, propers_fix.json, tempora_nat.json, 42 texts | Compline and Vespers of Paschal time |
| Judæis,atque; imminére,sed; À quo; spíritũ | Judæis, atque; imminére, sed; A quo; spíritum | typing of the source (no image) | 23 Nov, 3 Feb, 11 Jan, 12 June |

## 7. Hymns as printed (new file fix/tempora_hymni.json, each read on the image)
Jam Christe sol, Summi largítor (v1 pdf 107), Lustris sex, Vexílla Regis (108), Cónditor alme (213), Sermóne blando, Ad cenam Agni (214-215), Jesu nostra redémptio, Pange lingua (v1 p. 3).

## 8. Accents (rules by context; all confirmed on the image)
| old | new | vol. pdf | line |
|---|---|---|---|
| sanguinis | sánguinis | 1.672 | Factus in agonía prolixius orábat. Et factus est sudor ejus sicut guttæ sanguinis decurrén |
| sanguinis | sánguinis | 1.672 | Sicut guttæ sanguinis. |
| sanguinis | sánguinis | 1.672 | Factus in agonía, prolíxius orábat: et factus est sudor ejus sicut guttæ sanguinis decurré |
| feminéo | femíneo | 1.803 | Ora pro pópulo, intérveni pro clero, intercéde pro devóto feminéo sexu: séntiant omnes tuu |
| commendo | comméndo | 1.239 | In manus tuas Dómine commendo spíritum meum, * Allelúia, allelúia. |
| Expressa | Expréssa | 1.307 | Expressa signo sanctitátis. |
| Comedi | Comédi | 1.1106 | Comedi favum cum melle meo, bibi vinum meum cum lacte meo. |
| Exsultet | Exsúltet | 1.772 | Exsultet cælum láudibus, |
| concupivit | concupívit | 1.811 | Veni elécta mea, et ponam in te thronum meum: * Quia concupivit rex spéciem tuam. |
| concupivit | concupívit | 1.811 | Quia concupivit rex spéciem tuam. |
| mínistrat | minístrat | 1.860 | Qui mihi mínistrat me sequátur: et ubi sum ego, illic erit et miníster meus. |
| irascéris | irásceris | 1.238 | Média vita in morte sumus: quem quærimus adjutórem, nisi te, Dómine? qui pro peccátis nost |
| sanguine | sánguine | 1.596 | Et lavit nos a peccatis nostris in sanguine suo. |
| sanguine | sánguine | 1.596 | Et lavit nos a peccátis nostris in sanguine suo. |
| alíisque | aliísque | 1.1209 | O Virgo máxima glória præstans, cujus sacra stata orbis univérsus hodiérna die célebrat, q |
| alíisque | aliísque | 1.700 | O Virgo máxima glória præstans, cujus sacra stata orbis univérsus hodiérna die célebrat, q |
| justificationes | justificatiónes | 1.127 | Et justificationes tuas doce me. |
| Priusquam | Priúsquam | 1.488 | Priusquam te formárem in útero, novi te: et ántequam exíres de vulva, sanctificávi te, et  |
| eádem | éadem | 2.625 | Quæsumus, omnípotens Deus, ut nos gemináta lætítia hodiérnæ festivitátis excípiat: quæ de  |
| eádem | éadem | 2.560 | Deridetur justi simplícitas. Hujus mundi sapiéntia est, cor machinatiónibus tégere, sensum |
| Stephanus | Stéphanus | 1.835 | Stephanus autem plenus grátia et fortitúdine, faciébat prodígia et signa magna in pópulo. |
| Genitricis | Genitrícis | 1.790 | Corde et ánimo Christo canámus glóriam, in hac sacra solemnitáte præcélsæ Genitricis Dei M |
| superérunt | supérerunt | 2.1023 | Quæ cum ita sint, non existimémus ad mórtuos, pro quibus curam gérimus, perveníre, nisi qu |
| effícaces | efficáces | 2.1036 | Tu es Deus omnípotens, quem trinum in persónis, et unum in substántia Deitátis cólimus et  |
| Dominicus | Domínicus | 2.1043 | Beátus Dominicus, pastor et dux inclytus in pópulo Dei factus, Prædicatórum Ordinem instít |
| paréntesque | parentésque | 2.1053 | Nec multo post admónitus per sopórem, ut pátriam paréntesque, quos adhuc gentílitas detiné |
| perniciose | pernicióse | 2.1065 | Gregorius, Neocæsáreæ Ponti Epíscopus, sanctitáte doctrináque illústris, signis vero ac mi |
| mulierem | mulíerem | 2.1071 | Nec mystice tamen despéxeris hanc mulierem in gazophylácium duo æra mitténtem. Magna plane |
| dicuntur | dicúntur | 1.924 | Ecce enim Redemptóris voce decem vírgines, et omnes dicuntur vírgines, et tamen intra beat |
| déseruit | deséruit | 1.776 | Sed fortásse áliquis tácitis sibi cogitatiónibus dicat: Ad vocem Domínicam utérque iste pi |
| quousque | quoúsque | 2.960 | SIGNA autem eos, qui creditúri sunt, hæc sequéntur : In nómine meo dæmónia ejícient : ling |
| coaluisse | coaluísse | 2.960 | SIGNA autem eos, qui creditúri sunt, hæc sequéntur : In nómine meo dæmónia ejícient : ling |
| custódito | custodíto | 1.798 | Sacerdótes justítia, et probátæ, immaculátæ ac sincéræ fídei exsultatióne splendidíssime i |
| exhíbe | éxhibe | 1.798 | Sacerdótes justítia, et probátæ, immaculátæ ac sincéræ fídei exsultatióne splendidíssime i |
| medíocriter | mediócriter | 1.807 | Quæ est hæc Virgo tam venerábilis, ut salutétur ab Angelo? tam húmilis, ut desponsáta sit  |
| imméríti | immériti | 1.815 | Ab antíquis tempóribus sacrórum Antístites, ecclesiástici viri, reguláres Ordines, ac vel  |
| péregit | perégit | 1.817 | Virgo est lílium immaculátum, quæ rosam immarcescíbilem génuit Christum. O sancta Deípara, |
| munitus | munítus | 1.869 | Invíctæ in Stéphano virtútis insigne enítuit, quæ nec freméntium sævítiam formidávit, nec  |
| Altissime | Altíssime | 1.92 | Lætábor et exsultábo in te: psallam nómini tuo Altissime. |
| Filium | Fílium | 1.85 | Beáta víscera Maríæ Vírginis, quæ portavérunt ætérni Patris Filium. |
| recondere | recóndere | 2.989 | Bona est orátio cum jejúnio, et eleemósyna magis quam thesáuros auri recondere: quóniam el |
| potuistis | potuístis | 1.667 | Venit Jesus ad discípulos suos, et invénit eos dormiéntes, et dicit Petro: Sic non potuist |
| cypressína | cypréssina | 1.985 | Murenulas áureas faciémus tibi, vermiculátas argénto. Dum esset rex in accúbitu suo, nardu |
| Sosténeus | Sostenéus | 1.1004 | Sæculo tértio décimo, cum Frideríci Secúndi diro schísmate cruentísque factiónibus cultiór |
| accídit | áccidit | 1.1004 | Hoc vitæ institútum quam sibi foret accéptum Deus miráculo osténdit. Nam cum paulo deíncep |
| responde | respónde | 1.678 | Pópule meus, quid feci tibi, aut in quo contristávi te? responde mihi. |
| corpore | córpore | 1.712 | Accépto Dómini corpore, Joseph invólvit illud in síndone munda, et pósuit illud in monumén |
| aperire | aperíre | 1.596 | Dignus es Dómine accípere librum, et aperire signácula ejus: quóniam occísus es, et redemí |
| pertransibit | pertransíbit | 1.758 | Tuam ipsíus ánimam dolóris gládius pertransibit. |
| crediderunt | credidérunt | 1.552 | Mélius fuit occísis gládio, quam interféctis fame: quóniam isti extabuérunt consúmpti a st |
| Défecit | Defécit | 1.558 | Sine intervallo sequitur Orátio Jeremíæ Prophétæ. Recordáre Dómine quid accíderit nobis: i |
| consurrexistis | consurrexístis | 1.581 | Si consurrexistis cum Christo: quæ sursum sunt quærite, ubi Christus est in déxtera Dei se |
| iúbilat | júbilat | 1.89 | Mundus exsúltans iúbilat, |
| etiam | étiam | 1.1084 | Dei quippe Virtútem Christum quem mélius nuntiáre decébat quam hunc, quem simile nomen hon |
| inclyta | ínclyta | 1.1089 | Mentes cathólicas inclyta Trínitas |
| Æterno | Ætérno | 1.1188 | Æterno Regi glóriæ |
| perdítos | pérditos | 1.698 | Dedit enim semper óperam revocáre perdítos. |
| offendisset | offendísset | 2.543 | Stanislaus Polónus, apud Cracóviam nóbili génere natus, ac paréntibus, qui per triginta an |
| opinio | opínio | 2.545 | Quod oratióni supérerat tempus, áliis pietátis impendébat offíciis: et animárum zelo flagr |
| dilectissimi | dilectíssimi | 1.1263 | Vehementer quidem nobis, dilectissimi, vir unus et múlier una nocuére: sed grátias Deo, pe |
| alleluia | allelúia | 2.266 | Comédi favum cum melle meo, alleluia. |
| Improperium | Impropérium | 1.513 | Improperium exspectávit cor meum, et misériam. Et sustinui qui simul contristarétur, et no |
| Humilitate | Humilitáte | 1.1287 | Humilitate ádeo excélluit, ut Romam véniens, in páuperum hospítio recéptus se lepróso soci |
| Brixiam | Bríxiam | 1.1290 | Brixiam ítaque, ubi domum ad sanctæ Aphræ templum condúxit, revérsa, novam ibi vírginum so |
| adamantínos | adamántinos | 2.607 | Cum Dóminus omnem sollicitúdinem a discipulórum córdibus ejécerit, et ostensióne signórum  |
| persecutiones | persecutiónes | 1.1283 | Tu autem assecútus es meam doctrinam, institutiónem, propósitum, fidem, longanimitátem, di |
| reluctans | relúctans | 1.1030 | Villana sub inítium sæculi décimi quarti ex honésta família de Bottis Floréntiæ orta, ab u |
| imbuit | ímbuit | 2.614 | Tanto divíni Sponsi amóre flagrábat, ut non raro post sumptam Eucharístiam, vel cum de ill |
| eáque | éaque | 1.1077 | Cum multi ad eum quotídie discípuli convenírent, duódecim monastéria ædificávit, eáque san |
| Ostende | Osténde | 2.649 | Ostende mihi fáciem tuam, sonet vox tua in áuribus meis: vox enim tua dulcis, et fácies tu |
| obtínuerat | obtinúerat | 2.654 | Post imménsos labóres pro Dei glória, Ecclésiæ proximorúmque salúte exháustos, sénio tande |
| inviseret | invíseret | 2.672 | Sæculum décimum sextum, Calviniánæ pravitátis tumúltibus memorábile, insígne christiánæ fo |
| bibere | bíbere | 2.534 | Mater póstulat, et Dóminus discípulis lóquitur: intélligens preces ejus ex filiórum descén |
| aúdiat | áudiat | 2.425 | Non potéstis Deo servíre, et mammónæ. Mammóna, sermóne Syríaco, divítiæ nuncupántur. Aúdia |
| colueritis | coluéritis | 2.765 | Cum autem vidéret suprémum sibi vitæ diem jam adésse, accérsiit ad se novítios, et vivis a |
| credidisti | credidísti | 2.770 | Beáta es Virgo Maria Dei Génitrix, quæ credidisti Dómino: perfécta sunt in te quæ dicta su |
| spiritus | spíritus | 1.232 | Magníficat ánima mea Dóminum: et exsultávit spiritus meus in Deo salutári meo. |
| exspectamus | exspectámus | 2.783 | Unde étiam Salvatórem exspectamus Dóminum nostrum Jesum Christum, qui reformábit corpus hu |
| bonáque | bónaque | 2.790 | Beatus Rochus Montepessuláno, Narbonénsis Gálliæ civitáte non ignóbili, olim Agatha seu Ag |
| indéque | índeque | 2.806 | Philippus, ex nóbili Benitiórum família Floréntiæ natus, futúræ sanctitátis jam inde ab in |
| hominibus | homínibus | 2.735 | Ergo ad níhilum valet sal infatuátum, nisi ut mittátur foras, et conculcétur ab homínibus. |
| apposíta | appósita | 2.827 | Inter cétera Mártyrum sepúlcra, quæ in cœmetério Priscíllæ ad viam Saláriam reperíri solen |
| cetérique | ceteríque | 2.833 | Augustini cum omnis de religióne, tum de grátia imprímis et prædestinatióne doctrína a Con |
| exercítibus | exércitibus | 2.860 | Chosroas Persárum rex, extrémis Phocæ impérii tempóribus, Ægypto et Africa occupáta, ac Je |
| Venerunt | Venérunt | 2.969 | Venerunt autem mihi ómnia bona páriter cum illa, et innumerábilis honéstas per manus illíu |
| Constitues | Constítues | 1.152 | Constitues eos príncipes super omnem terram. |
| claruérit | clarúerit | 2.983 | Petrus, nóbili Caputiórum família Tiférni natus anno millésimo tercentésimo nonagésimo, cæ |
| oborítur | obóritur | 1.1273 | At strénuos mílites suos Christus ad potióra vocábat. Anno enim millésimo septingentésimo  |
| Confirmata | Confirmáta | 1.1274 | Confirmata ab imperatóre senténtia, Petrus Epíscopus, bráchiis post tergum vinctis, e cárc |
| immortalisque | immortalísque | 1.1277 | Quo témpore Tolosána diœcésis letífera labe Albigénsium inficiebátur, immortális memóriæ P |
| devotissimus | devotíssimus | 1.1282 | His pie ímmorans Vir beátus, ab immaníssimis Tártaris fídei ódio pércitis trucidátur cum S |
| Maria | María | 2.1019 | Salvátor mundi salva nos omnes: sancta Dei Génitrix Virgo semper Maria ora pro nobis: préc |
| Maria | María | 1.340 | Et intrántes domum invenérunt Púerum cum Maria matre ejus, et procidéntes adoravérunt eum. |
| Maria | María | 1.86 | Stella Maria maris succúrrat piíssima nobis. |
| Maria | María | 1.1227 | Joannes Apóstolus, unus ex discípulis Dómini, qui mínimus natu tráditur fuísse inter Apóst |
| Maria | María | 2.770 | Beáta es Virgo Maria Dei Génitrix, quæ credidisti Dómino: perfécta sunt in te quæ dicta su |
| Cæsaréæ | Cæsáreæ | 1.1023 | In illo témpore: Venit Jesus in partes Cæsaréæ Philíppi: et interrogábat discípulos suos d |
| Cæsaréæ | Cæsáreæ | 2.611 | Basilius, nóbilis Cáppadox, Athénis una cum Gregório Nazianzéno, ejus amicíssimo, sæculári |
| Cæsaréæ | Cæsáreæ | 1.1019 | In illo témpore: Venit Jesus in partes Cæsaréæ Philíppi: et interrogábat discípulos suos,  |
| Angelus | ángelus | 1.247 | Missus est Gábriel Angelus ad Maríam Vírginem desponsátam Joseph. |
| convéniret | conveníret | 2.1010 | Legimus in ecclesiásticis históriis quod sanctus Bonifácius Papa Quartus a Phoca Cæsare im |
| contendérit | conténderit | 2.1030 | Martinus, Limæ in América meridionáli ex nobílibus paréntibus Joánne de Porres et Anna Vel |
| rétinuit | retínuit | 2.1034 | Petrus, cœpto jam sæculo décimo quarto, ex nobilíssima Savilianénsi Cambianórum família or |
| rétinuit | retínuit | 1.776 | Sed fortásse áliquis tácitis sibi cogitatiónibus dicat: Ad vocem Domínicam utérque iste pi |
| reliquimus | relíquimus | 1.943 | In illo témpore: Dixit Petrus ad Jesum: Ecce nos reliquimus ómnia, et secúti sumus te: qui |
| reliquimus | relíquimus | 1.1010 | In illo témpore: Dixit Petrus ad Jesum: Ecce nos reliquimus ómnia, et secúti sumus te: qui |
| discipulis | discípulis | 2.1054 | In illo témpore: Dixit Jesus discipulis suis: Nemo lucérnam accéndit, et in abscóndito pon |
| discipulis | discípulis | 1.923 | In illo témpore: Dixit Jesus discipulis suis parábolam hanc: Símile erit regnum cælórum de |
| discipulis | discípulis | 1.1245 | In illo témpore: Dixit Jesus discipulis suis parábolam hanc: Símile erit regnum cælórum de |
| compellor | compéllor | 1.923 | Sæpe vos, fratres caríssimi, admóneo prava ópera fúgere, mundi hujus inquinaménta devitáre |
| Basílii | Basilíi | 2.1065 | Gregorius, Neocæsáreæ Ponti Epíscopus, sanctitáte doctrináque illústris, signis vero ac mi |
| Basílii | Basilíi | 1.447 | Cæsareæ in Cappadócia : ordinátio sancti Basílii Epíscopi. Qui témpore Valéntis imperatóri |
| multáque | múltaque | 2.1065 | Sæpissime dæmones ex idolórum simulácris atque ex hóminum corpóribus ejécit, multáque ália |
| multáque | múltaque | 1.1055 | Nec mora, in Hibérniam enávigans, divíno óperi tanto fervóre tantáque grátia incúbuit, ut  |
| multáque | múltaque | 2.767 | Ipsa Virgo paulo post jejúniis, oratiónibus vigiliísque confécta, cum duos et quadragínta  |
| Beatus | Beátus | 1.614 | Beatus vir, qui suffert tentatiónem: quóniam, cum probátus fúerit, accípiet corónam vitæ,  |
| Beatus | Beátus | 1.614 | Beatus vir, qui suffert tentatiónem: quóniam cum probátus fúerit, accípiet corónam vitæ, q |
| carissimi | caríssimi | 2.1106 | Audistis fratres carissimi quia ad uníus jussiónis vocem Petrus et Andréas, relíctis rétib |
| carissimi | caríssimi | 1.776 | In cælo jam sedet qui de conversióne nos ádmonet: jam jugo fídei colla géntium súbdidit, j |
| carissimi | caríssimi | 1.923 | Sæpe vos, fratres carissimi, admóneo prava ópera fúgere, mundi hujus inquinaménta devitáre |
| magister | magíster | 1.778 | Joánnes, quem antíqui scriptóres álii de Vercéllis, álii de Moxo, aut étiam de gente Garbé |
| Lombárdiæ | Lombardíæ | 1.778 | Joánnes, quem antíqui scriptóres álii de Vercéllis, álii de Moxo, aut étiam de gente Garbé |
| cállidior | callídior | 1.792 | Serpens erat cállidior cunctis animántibus terræ quæ fécerat Dóminus Deus. Qui dixit ad mu |
| ínvenit | invénit | 1.812 | Hæc est Virgo sápiens, quam Dóminus vigilántem ínvenit: quæ accéptis lampádibus, sumpsit s |
| Egredietur | Egrediétur | 1.255 | Egredietur virga de radíce Jesse, et flos de radíce ejus ascéndet. Et requiéscet super eum |
| justitiæ | justítiæ | 1.845 | Qui timet Deum fáciet bona: et qui cóntinens est justitiæ apprehéndet illam, et obviábit i |
| figulus | fígulus | 1.883 | An non habet potestátem figulus luti ex eádem massa fácere áliud quidem vas in honórem, ál |
| Consíderáte | Consideráte | 1.911 | Dæmones ita contémpsit, ut illis exprobráret imbecillitátem. Discípulos ad pugnam cum eis  |
| províncíam | provínciam | 1.918 | Novum in Dominicána família perfectiorémque indútus hóminem, studiorúmque causa Floréntiam |
| honorifice | honorífice | 1.948 | Cum per Arméniam ducerétur, sanctus Basilíscus Martyr, in cujus templo oráverat, noctu sic |
| honorifice | honorífice | 2.923 | Illa in expeditióne, líberis simul cum uxóre insperáto recéptis, victor Urbem ingénti ómni |
| opéribus | óperibus | 1.967 | Sed qui vult dimítti, véniat in templum, véniat in Jerúsalem, exspéctet Christum Dómini, a |
| quæsivi | quæsívi | 1.692 | Hanc amávi, et exquisívi a juventúte mea, et quæsivi sponsam mihi eam assúmere, et amátor  |
| virgáque | vírgaque | 1.984 | Stirps Jesse virgam prodúxit, virgáque florem: * Et super hunc florem Requiéscit Spíritus  |
| quaténus | quátenus | 1.986 | Conveniens ergo erat, ut suáviter quoque ómnia, cæléstia scílicet et terréna dispóneret, q |
| instítuerent | institúerent | 1.1004 | Hoc vitæ institútum quam sibi foret accéptum Deus miráculo osténdit. Nam cum paulo deíncep |
| iisdem | iísdem | 1.1005 | Porro sancti illi Viri, cum plures sibi sócios adjunxíssent, Itáliæ civitátes atque óppida |
| ténebras | tenébras | 1.238 | Noctis ténebras détegis, |
| sagittæ | sagíttæ | 1.161 | Fílii hóminum dentes eórum arma et sagittæ: et lingua eórum gládius acútus. |
| sagittent | sagíttent | 1.164 | Intendérunt arcum rem amáram, ut sagittent in occúltis immaculátum. |
| judices | júdices | 1.1027 | Non cessant omnes ómnibus ubíque benefácere. Púlverem immortálem reliquérunt in sepúlcris: |
| cónditur | condítur | 1.1042 | Sal appellántur Apóstoli et Doctóres: quia per illos univérsum hóminum cónditur genus. Quo |
| accipere | accípere | 1.596 | Dignus es Dómine accipere librum, et aperíre signácula ejus: quóniam occísus es, et redemí |
| accipere | accípere | 1.763 | Angelus Dómini appáruit Joseph, dicens: Joseph fili David, noli timére accipere Maríam cón |
| civium | cívium | 1.86 | Ad societátem civium supernórum perdúcat nos Regina angelórum. |
| Regina | Regína | 1.86 | Ad societátem civium supernórum perdúcat nos Regina angelórum. |
| incorruptibilis | incorruptíbilis | 1.500 | Dóminus autem noster immortális et incorruptibilis est, et quemádmodum immortális et incor |
| adscripsit | adscrípsit | 1.1144 | Per ipsum divína Virtus, in confirmatiónem vitæ et prædicatiónis ejus, multa signa et mirá |
| audivi | audívi | 1.1081 | Factum est autem cum vidérem ego Dániel visiónem, et quærerem intelligéntiam: ecce stetit  |
| ipséque | ípseque | 1.1166 | Antonius Rívulis, diœcésis Taurinénsis óppido, honéstis paréntibus natus, adoléscens Floré |
| peccatis | peccátis | 1.764 | Ipse enim salvum fáciet pópulum suum a peccatis eórum. |
| agricola | agrícola | 1.1166 | In illo témpore: Dixit Jesus discípulis suis: Ego sum vitis vera: et Pater meus agricola e |
| sustinui | sustínui | 1.513 | Improperium exspectávit cor meum, et misériam. Et sustinui qui simul contristarétur, et no |
| sustinui | sustínui | 1.1283 | Tu autem assecútus es meam doctrinam, institutiónem, propósitum, fidem, longanimitátem, di |
| construére | constrúere | 2.602 | Diana, patre Andalo seu Andréolo, a quo inter pósteros nóbilis Carbonésiæ stirpis Andalóru |
| Basílio | Basilío | 2.611 | Ea autem nocte, quæ ad deliberándum Basílio data est, Valéntis uxor íntimis est cruciáta d |
| Basílium | Basilíum | 2.611 | Ea autem nocte, quæ ad deliberándum Basílio data est, Valéntis uxor íntimis est cruciáta d |
| Antiochíæ | Antióchiæ | 2.639 | Erant autem in ecclésia, quæ erat Antiochíæ, prophétæ, et doctóres, in quibus Bárnabas, et |
| principes | príncipes | 2.656 | Non sine causa factum putémus, fratres caríssimi, quod gloriosíssimi christiánæ fidei prin |
| afflictos | afflíctos | 2.659 | Antonius María Zaccaría, Cremónæ in Insúbria nóbili génere natus, jam a púero qua futúrus  |
| dictáque | díctaque | 1.459 | Verax ergo significátio nullo modo mendácium recte dici potest: ut autem in facto, ita et  |
| mulieres | mulíeres | 2.436 | Volo ergo viros oráre in omni loco, levántes puras manus sine ira, et disceptatióne. Simíl |
| diléctissimi | dilectíssimi | 2.727 | Ex odóris mira fragrántia sánitas ægrótis emanávit máxima: septuagínta namque et tres tunc |
| Indúimini | Induímini | 2.811 | Apéruit Augustínus códicem Apostólicum, et conjéctis óculis ad primum capítulum, legit: In |
| móneret | monéret | 1.1248 | Insinuávit ergo per lítteras sancto viro Ambrósio præsens votum suum, ut móneret quid sibi |
| undíque | úndique | 2.827 | Inter cétera Mártyrum sepúlcra, quæ in cœmetério Priscíllæ ad viam Saláriam reperíri solen |
| libertatéque | libertáteque | 2.833 | In Synodo Palæstína, cum de grátia libertatéque arbítrii agerétur, Joánni Jerosolymitáno m |
| prædestinationéque | prædestinatióneque | 2.834 | Cælestinus inde, quod intellexísset sanctíssimum Virum a nonnúllis imbútis hæresi Semipela |
| epistolis | epístolis | 2.907 | Elapsis áliquot annis, cum sanctis Epíscopis Paulíno et Epiphánio Romam venit, ubi Dámaso  |
| committeret | commítteret | 1.1234 | Factum est siléntium in cælo, dum draco committeret bellum: et Míchael pugnávit cum eo, et |
| nihilum | níhilum | 1.1302 | Benedíxit te Dóminus in virtúte sua, quia per te ad nihilum redégit inimícos nostros. |
| suavitatis | suavitátis | 2.908 | Obaudite me divíni fructus, et quasi rosa plantáta super rivos aquárum fructificáte. Quasi |
| cypressus | cypréssus | 1.1460 | Quasi cedrus exaltáta sum in Líbano, et quasi cypressus in monte Sion: quasi palma exaltát |
| régimini | regímini | 2.948 | Post Catharínæ tránsitum Raymúndus, prout ea vivens prædíxerat, Prædicatórum Ordinis Magís |
| spirituálique | spiritualíque | 2.971 | Angelicis ditáta virtútibus, non modo própriam, sed públicam étiam salútem sollícita carit |
| régimine | regímine | 2.971 | Angelicis ditáta virtútibus, non modo própriam, sed públicam étiam salútem sollícita carit |
| Achaia | Acháia | 2.976 | Evangelium prædicásse in Dalmátia, Gállia, Itália ac Macedónia sanctus Epiphánius prodit.  |
| involvens | invólvens | 2.975 | Et factum est in trigésimo anno, in quarto, in quinta mensis, cum essem in médio captivóru |
| inímicus | inimícus | 1.408 | Dómimine, nonne bonum semen seminásti in agro tuo? Unde ergo habet zizánia? Et ait illis:  |
| adhibítis | adhíbitis | 1.1275 | Diu expetíto Sorórum de Pœniténtia sancti Domínici hábitu trigésimo tértio ætátis anno don |
| Isaias | Isaías | 1.773 | Omnis enim, quicúmque invocáverit nomen Dómini, salvus erit. Quómodo ergo invocábunt, in q |
| magistris | magístris | 1.1279 | Incredibile dictu, quot difficultátes et ærúmnas in illa plantánda ac excolénda vínea pass |
| píissime | piíssime | 1.123 | Præsta Pater píissime, |
| invitat | invítat | 1.1326 | Et ecce vir nómine Zachæus, Zachæus in sycómoro, cæcus in via: quorum álterum Dóminus mise |
| instruit | ínstruit | 2.1071 | Vidua hæc ómnibus antefértur, de qua dictum est, Vídua hæc plus ómnibus misit. In quo morá |
| Quómodo | Quomódo | 1.249 | Quómodo fiet istud, quóniam virum non cognósco? Et respóndens Angelus dixit ei. |
| Catharina | Catharína | 1.1204 | Immortáli laude Catharina Virgo Senénsis est efferénda: quandóquidem suæ sanctitátis præst |
| Catharina | Catharína | 1.698 | Omnipoténti Virgo Catharina Dei Fílio solum óbsequi atque servire constítuit. |
| Catharina | Catharína | 1.693 | Ora pro nobis beáta Catharina. |
| requies | réquies | 1.238 | Sit nobis in te requies, |
| professor | proféssor | 1.949 | O Thoma laus et glória Prædicatórum Ordinis, nos transfer ad cæléstia, professor sacri Núm |
| aúrea | áurea | 1.1203 | Coróna aúrea super caput ejus, allelúia. |
| Accipite | Accípite | 2.263 | Cenántibus illis, accépit Jesus panem, et benedíxit ac fregit, dedítque discípulis suis, e |
| Accipite | Accípite | 2.263 | Accipite, et comédite: hoc est corpus meum. |
| amicis | amícis | 1.1339 | Majórem caritátem nemo habet, ut ánimam suam ponat quis pro amicis suis. |
| feminéa | femínea | 2.533 | Quia díxerat Dóminus, Et tértia die resúrget; putávit eum múlier post Resurrectiónem íllic |
| innixa | inníxa | 1.993 | Quæ est ista, quæ ascéndit de desérto, delíciis áffluens, innixa super diléctum suum? Sub  |
| auctoritatéque | auctoritáteque | 2.833 | In Synodo Palæstína, cum de grátia libertatéque arbítrii agerétur, Joánni Jerosolymitáno m |
| colendam | coléndam | 2.863 | Possidebat diábolus genus humánum, et reos suppliciórum tenébat chirógrapho peccatórum. Do |
| possessa | posséssa | 2.561 | At contra, sapiéntia justórum est, nil per ostensiónem fíngere, sensum verbis aperíre, ver |
| officium | offícium | 1.1279 | Incredibile dictu, quot difficultátes et ærúmnas in illa plantánda ac excolénda vínea pass |
| Lúcia | Lucía | 1.814 | Ora pro nobis beáta Lúcia. |
| Lúcia | Lucía | 1.811 | In tua patiéntia possedísti ánimam tuam Lúcia sponsa Christi: odísti quæ in mundo sunt, et |
| Lúcia | Lucía | 1.812 | Quam cum Paschásius interrogásset, Estne in te Spíritus sanctus? respóndit: Caste et pie v |
| Lúcia | Lucía | 1.814 | Oránte sancta Lúcia, appáruit ei beáta Agatha, et consolabátur ancíllam Christi. |
| Lúcia | Lucía | 1.814 | Lúcia Virgo, quid a me petis, quod ipsa póteris præstáre contínuo matri tuæ? |
| Lúcia | Lucía | 1.814 | Per te, Lúcia Virgo, cívitas Syracusána decorábitur a Dómino Jesu Christo. |
| Lúcia | Lucía | 1.814 | Soror mea Lúcia, Virgo Deo devóta, quid a me petis, quod ipsa póteris præstáre contínuo ma |
| Lúcia | Lucía | 1.815 | Colúmna es immóbilis Lúcia sponsa Christi: quia omnis plebs te exspéctat, ut accípias coró |
Applied in 286 places of the sources. Candidates of lat09 not proved on the image were left: creatúra, fílios, áliud, rábiem, multitúdine, Heróde, thesáurum, Anima, Etenim.

## 9. Doubtful letters settled (removed from not_ok)
- Commune unius vel plurium Apostolorum: 'Audíte', clear on v1 pdf 1332, 841, 846, 880.
- Commune unius vel plurium Apostolorum: 'exívit', as v1 pdf 100, 288, 315, 317.
- Commune plurimorum Martyrum — Aliud Evangelium (Luc. 12): a full stop.
- Commune unius Doctoris: a broken parenthesis: (Lib. 9. cap. 6.).
- Commune unius Doctoris: 'curæ' without accent, clear on v1 pdf 935 and 1387.
- Commune unius Virginis Martyris: 'cum eo', clear on v1 pdf 1398, 812.
- Commune unius nec Virginis nec Martyris: 'símile', clear in vol. 2, pdf 1225.
- Commune unius nec Virginis nec Martyris: 'víduam', the accent seen on v1 pdf 1415.
- Commune unius nec Virginis nec Martyris: kept 'fidei' as printed (the ligature has no accent, v2 pdf 1223 the same).
- Commune unius Evangelistæ Tempore Paschali: 'justítiæ' (vol. 2, pdf 1151).
- Octava SS. Petri et Pauli Apostolórum: 'frueréris', 'Magístri', clear on v2 pdf 663.
- BB. Alphónsi Navarréte O.P. et Sociórum MM.: 'exquisitíssima', clear on v2 pdf 589.
- B. Innocéntii Quinti Papæ et Conf. O.P.: 'trigínta', clear on v2 pdf 616.

## 10. Martyrology 1890 (key = day of the entry; the site reads it at Prime of the day before)
Read on the Internet Archive copy (m.pdf) and on Joseph's copy. Whole entries read again: 27 May, 20 June, 6 and 12 July, 6 Oct, 6 Nov, 2 Dec, end of 3 Dec. The elogia of the Order's printed supplement stand first ("primo loco"): 17 Feb, 17, 23, 27 May, 9, 22, 23 June, 5, 11 July, 5 Oct, 2 Dec.
- 02-17: "(nothing: the elogium was missing)" -> "Etrúriæ in monte Senário : sanctórum septem Fundatórum Ordinis Servórum Beátæ Maríæ Vírginis. Qui, post aspérrimum vitæ genus : méritis et prodígiis c..." (IA copy (m.pdf) pdf 440)
- 05-17: "(nothing: the elogium was missing)" -> "Aquis Séxtiis in Província, beáti Andréæ Abellónii Confessóris Ordinis Prædicatórum, divíni verbi præcónio et reguláris disciplínæ stúdio insígnis : q..." (IA copy (m.pdf) pdf 445 (slip also in the first copy, scan p. 102-103))
- 05-23: "(nothing: the elogium was missing)" -> "In pago sancti Lauréntii ad Séparam, diœcésis Lucionénsis : beáti Ludovíci Maríæ Grignon de Montfort, Confessóris Tértii Ordinis de Pœniténtia sancti ..." (IA copy (m.pdf) pdf 440-441)
- 05-27: "Natalis sancti Joánnis Papæ et mártyri rico Itáliæ rege Ariáno Ravénnam tissimum Dominum N" -> "Fo-cheu in urbe impérii Sinárum : Beatórum quinque Mártyrum Ordinis Prædicatórum, Petri Sanz, Epíscopi Mauricastrénsis et Provínciæ Fo-chiénsis Vicári..." (IA copy (m.pdf) pdf 124-125 and 441)
- 06-09: "(nothing: the elogium was missing)" -> "Bonóniæ in Æmília : Beátæ Diánæ de Andalò, Vírginis Ordinis Prædicatórum. Quæ adhuc in sæculo exsístens in mánibus sancti Patriárchæ Domínici virginit..." (IA copy (m.pdf) pdf 441-442)
- 06-09: " Tres Læctione." -> "" (IA copy (m.pdf) pdf 135; struck by hand in the first copy, p. 121)
- 06-22: "In monte Ararath : pássio sanctórum mártyrum decem míllium crucifixórum. Festum Duplex Apu" -> "Romæ : beáti Innocéntii Papæ Quinti, ántea Fratris Petri de Tarantásia Ordinis Prædicatórum : doctrína et sanctitáte præcelléntis. Qui Lugdúni Archiep..." (IA copy (m.pdf) pdf 442)
- 06-23: "(nothing: the elogium was missing)" -> "In monte Ararath : pássio sanctórum mártyrum decem míllium crucifixórum. Festum Duplex." (IA copy (m.pdf) pdf 442)
- 07-05: "(nothing: the elogium was missing)" -> "Cremónæ in Insúbria : sancti Antónii Maríæ Zaccária Confessóris ; Clericórum regulárium Sancti Pauli et Angelicárum vírginum institutóris : quem virtú..." (IA copy (m.pdf) pdf 442-443)
- 07-11: "(nothing: the elogium was missing)" -> "In Tunquíno orientáli : beatórum Mártyrum Ignátii Delgádo et Domínici Henáres Episcopórum Ordinis Prædicatórum. Qui persecutiónem movénte Minh-Manh ty..." (IA copy (m.pdf) pdf 443)
- 07-11: " Tres Lectiones." -> "" (IA copy (m.pdf) pdf 158; struck by hand in the first copy, p. 145)
- 07-12: "In monastério Passiniáno prope Floréntiam : sancti Joánnis Gualbérti Abbatis, institutóris" -> "In monastério Passiniáno prope Floréntiam : sancti Joánnis Gualbérti Abbátis, institutóris Ordinis Vallis umbrósæ. Duplex. Medioláni : sanctórum márty..." (IA copy (m.pdf) pdf 158)
- 10-05: "Messanæ in Sicília : natális sanctórum mártyrum" -> "Nurimbérgæ in Germánia : beáti Raymúndi a Cápua. Qui sanctæ Catharínæ Senénsi a confessiónibus fuit : mox vero Generális Ordinis Magíster factus, in i..." (IA copy (m.pdf) pdf 443-444)
- 10-05: "necáti sunt. Festum Simplex. Eódem die" -> "necáti sunt. Memoria. Eódem die" (IA copy (m.pdf) pdf 444)
- 10-05: "Benedícti Abbatis, et" -> "Benedícti Abbátis, et" (IA copy (m.pdf) pdf 230)
- 10-06: "In Calábria : sancti Brunónis confessóris, Ordinis Carthusianórum institutóris. Festum Dup" -> "In Calábria : sancti Brunónis confessóris, Ordinis Carthusianórum institutóris. Festum Duplex. Laodicéæ : beáti Ságaris Epíscopi et mártyris, qui fuit..." (IA copy (m.pdf) pdf 230-231; first copy p. 219 (scan 84))
- 10-15: "matris et magístræ. Festum Duplex." -> "matris et magístræ. Festum totum Duplex." (IA copy (m.pdf) pdf 444)
- 11-15: "cláruit miráculis. Festum Duplex, Eódem die" -> "cláruit miráculis. Festum totum Duplex. Eódem die" (IA copy (m.pdf) pdf 444)
- 11-06: "In Regno Tunquinénsi : Beatórum Mártyrum Hierónymi Hermosílla et Valentíni Bérrio-Ochóa, E" -> "In Regno Tunquinénsi : Beatórum Mártyrum Hierónymi Hermosílla et Valentíni Bérrio-Ochóa, Episcopórum, Petri Almató, Francísci Gil de Féderich, Matthæi..." (IA copy (m.pdf) pdf 253; slip of the first copy, p. 242 (scan 97))
- 12-02: "Romæ : pássio sancto imperatóre s bátis cæsa est : done In Africa : natális san Januárii, " -> "Apud Montem Pessulánum in Gállia Narbonénsi, natális beáti Joánnis Vercellénsis, sexti Magístri Ordinis Prædicatórum : doctrína et virtútibus insígnis..." (IA copy (m.pdf) pdf 274 and 446)
- 12-03: " Natalis fuit IV. Nonas Decembris In Judæa" -> " In Judæa" (IA copy (m.pdf) pdf 274 (a note of the margin))
- 12-03: "et confessóris. ELOGIUM MARTYROLOGIO INSERENDUM DIE SECUNDA DECEMBRIS." -> "et confessóris, cujus aliquándo sanctus Ambrósius méminit. In Anglia : sancti Biríni primi Epíscopi Dorcestriénsis. Cúriæ in Germánia : sancti Lúcii B..." (first copy p. 265 (scan 109))
- 12-03: "Apóstoli. * Festum Duplex" -> "Apóstoli. Festum Duplex" (IA copy (m.pdf) pdf 274)
- 06-20: "Romæ : sanctórum mártyrum Marci et Marcelliáni fratrum, quorum natális dies fuit quartodéc" -> "Romæ : sanctórum mártyrum Marci et Marcelliáni fratrum, quorum natális dies fuit quartodécimo Kaléndas Júlii. Tres Lectiones. Natális sancti Silvérii ..." (IA copy (m.pdf) pdf 142-143)
- 07-06: "Octava sanctórum Apostolórum Petri et Pauli. Solemnis. In Judæa : sancti Isaíæ Prophétæ. Q" -> "Octava sanctórum Apostolórum Petri et Pauli. Solemnis. In Judæa : sancti Isaíæ Prophétæ. Qui sub Manásse rege sectus in duas partes occúbuit : sepultú..." (IA copy (m.pdf) pdf 153-154)
- 04-03: "EpíscoAntea Kalend. Aprilis celebr. pi." -> "Epíscopi." (IA copy (m.pdf) pdf 83 (a note of the margin))
- 04-03: "T auroménii" -> "Tauroménii" (IA copy (m.pdf) pdf 83)
- 04-04: "celebrátu." -> "celebrátur." (IA copy (m.pdf) pdf 83)
- 04-11: "S alónæ" -> "Salónæ" (IA copy (m.pdf) pdf 88)
- 04-11: "A pud" -> "Apud" (IA copy (m.pdf) pdf 89)
- 04-12: "A pud" -> "Apud" (IA copy (m.pdf) pdf 89)
- 04-15: " Et calibi aliorum et" -> "" (IA copy (m.pdf) pdf 91 (the page ends at spíritum))
- 04-16: "Ti xvi Kalendas Maii antea celebr. búrtii" -> "Tibúrtii" (IA copy (m.pdf) pdf 92 (a note of the margin))
- 04-18: "M essánæ : * natális sanctórum mártyrum* Alias Eleuthérii" -> "Messánæ : * natális sanctórum mártyrum Eleuthérii" (IA copy (m.pdf) pdf 94 (a note of the margin))
- 04-18: "I bídem" -> "Ibídem" (IA copy (m.pdf) pdf 94)
- 04-18: "B ríxiæ" -> "Bríxiæ" (IA copy (m.pdf) pdf 94)
- 04-18: "M edioláni" -> "Medioláni" (IA copy (m.pdf) pdf 94)
- 04-19: "M elitínæ" -> "Melitínæ" (IA copy (m.pdf) pdf 94)
- 04-19: "R omæ" -> "Romæ" (IA copy (m.pdf) pdf 94)
- 04-22: "I bídem" -> "Ibídem" (IA copy (m.pdf) pdf 97)
- 04-22: "E ódem" -> "Eódem" (IA copy (m.pdf) pdf 97)
- 04-22: "A nastasiópoli" -> "Anastasiópoli" (IA copy (m.pdf) pdf 97)
- 04-27: "Ooctava" -> "Octava" (IA copy (m.pdf) pdf 100)
- 05-28: "cruciátibu tentáta" -> "cruciátibus tentáta" (IA copy (m.pdf) pdf 125)
- 05-29: "im* In vita S. Ambrosii. peratóris" -> "imperatóris" (IA copy (m.pdf) pdf 126 (a note of the margin))
- 05-31: "Vvenetiis" -> "Venetiis" (IA copy (m.pdf) pdf 127)
- 05-31: "emísit spíritum. Memoria. xxvn E" -> "emísit spíritum. Memoria." (IA copy (m.pdf) pdf 127-128 (letters of the next heading))
- 06-02: " XXIV. 25. G" -> "" (IA copy (m.pdf) pdf 130 (letters of the next heading))
- 06-03: "Lucillian, et" -> "Lucilliáni, et" (IA copy (m.pdf) pdf 130)
- 06-03: "gládio cæsi sunt, Constantinópoli" -> "gládio cæsi sunt. Constantinópoli" (IA copy (m.pdf) pdf 130)
- 06-03: "sancti Davíni. confessóris" -> "sancti Davíni confessóris" (IA copy (m.pdf) pdf 131)
- 06-10: "a b c d é f g h i k l m n p q r s t u B UDÆ" -> "Budæ" (IA copy (m.pdf) pdf 136 (the row of letters))
- 06-10: " XVI. A" -> "" (IA copy (m.pdf) pdf 136)
- 06-13: " XIII. D" -> "" (IA copy (m.pdf) pdf 138)
- 06-18: "Sconáu- :" -> "Sconáugiæ :" (IA copy (m.pdf) pdf 141)
- 07-04: "A ugústæ" -> "Augústæ" (IA copy (m.pdf) pdf 152)
- 07-07: "posset Cujus fuit non nus Magister Génera lis. commovére" -> "posset commovére" (IA copy (m.pdf) pdf 154-155 (a note of the margin))
- 07-07: "In Anglia. sanctæ" -> "In Anglia : sanctæ" (IA copy (m.pdf) pdf 155)
- 07-13: "viri. 24" -> "viri." (IA copy (m.pdf) pdf 159)
- 07-19: "A pud" -> "Apud" (IA copy (m.pdf) pdf 164)
- 07-20: "E ódem" -> "Eódem" (IA copy (m.pdf) pdf 165)
- 07-23: "*Memoria*" -> "Memoria." (IA copy (m.pdf) pdf 168)
- 07-23: "Fódem die" -> "Eódem die" (IA copy (m.pdf) pdf 168)
- 07-24: "*Memoria*" -> "Memoria." (IA copy (m.pdf) pdf 168)
- 07-30: "C æsaréæ" -> "Cæsaréæ" (IA copy (m.pdf) pdf 174)
- 08-01: "V i énnæ" -> "Viénnæ" (IA copy (m.pdf) pdf 176)
- 08-07: "Aurélio Cónmodo" -> "Aurélio Cómmodo" (IA copy (m.pdf) pdf 181)
- 08-11: "A pud" -> "Apud" (IA copy (m.pdf) pdf 185)
- 08-13: "Promæ" -> "Romæ" (IA copy (m.pdf) pdf 186)
- 08-15: "tándiu ab illis" -> "támdiu ab illis" (IA copy (m.pdf) pdf 188)
- 08-20: " translationis." -> "" (IA copy (m.pdf) pdf 192 (a note of the margin: Dies translationis))
- 08-20: "cárceem" -> "cárcerem" (IA copy (m.pdf) pdf 192)
- 08-28: "Móysis Ethíopis" -> "Móysis Æthíopis" (IA copy (m.pdf) pdf 200)
- 09-21: "Antonínno" -> "Antoníno" (IA copy (m.pdf) pdf 216)
- 09-23: "Piconii" -> "Iconii" (IA copy (m.pdf) pdf 220)
- 09-24: "Afestum" -> "Festum" (IA copy (m.pdf) pdf 221)
- 10-01: "conspíta en nu cuus" -> "conspícuus" (IA copy (m.pdf) pdf 226-227)
- 10-08: "sanctórumlocórum" -> "sanctórum locórum" (IA copy (m.pdf) pdf 231)
- 10-12: "M edioláni" -> "Medioláni" (IA copy (m.pdf) pdf 235)
- 10-15: "præ císis" -> "præcísis" (IA copy (m.pdf) pdf 237)
- 10-20: "præ cipitátus" -> "præcipitátus" (IA copy (m.pdf) pdf 239)
- 10-20: "suspensus, ac tortus" -> "suspénsus, ac tortus" (IA copy (m.pdf) pdf 239)
- 10-20: " Fuit Nonis Octobr. * Horum natalis fuit Nonis Octobris. mártyris" -> " mártyris" (IA copy (m.pdf) pdf 239 (two notes of the margin))
- 10-20: "Caprásii * mártyris" -> "Caprásii mártyris" (IA copy (m.pdf) pdf 239)
- 10-28: "dénitibus" -> "déntibus" (IA copy (m.pdf) pdf 246)
- 10-31: "Pvigilia" -> "Vigilia" (IA copy (m.pdf) pdf 248)
- 11-09: "comburéntráditur" -> "comburéndus tráditur" (IA copy (m.pdf) pdf 255)
- 11-15: "E déssæ" -> "Edéssæ" (IA copy (m.pdf) pdf 260)
- 11-27: " Rhegium in Gallia Narbonensi." -> "" (IA copy (m.pdf) pdf 270 (a note of the margin))
- 12-01: "perturbaióne" -> "perturbatióne" (IA copy (m.pdf) pdf 273)
- 12-04: "ália to ménta" -> "ália torménta" (first copy p. 265)
- 12-05: "Pmutale" -> "Mutale" (IA copy (m.pdf) pdf 275)
- 04-12: "P rídie idus" -> "Prídie Idus" (IA copy (m.pdf) pdf (date line))
- 04-19: "T ertiodécimo" -> "Tertiodécimo" (IA copy (m.pdf) pdf (date line))
- 10-06: "P rídie" -> "Prídie" (IA copy (m.pdf) pdf (date line))
- 01-04: " relegáta : deinde su" -> " relegáta : deínde su" (IA copy (m.pdf) pdf (word seen))
- 01-07: "ancti Cleri Diaconi. Q" -> "ancti Cleri Diáconi. Q" (IA copy (m.pdf) pdf (word seen))
- 01-09: "a martyrium consummavit. S" -> "a martyrium consummávit. S" (IA copy (m.pdf) pdf (word seen))
- 01-16: "ia pro fide Catholica pa" -> "ia pro fide Cathólica pa" (IA copy (m.pdf) pdf (word seen))
- 01-25: ": sanctórum martyrum Ju" -> ": sanctórum mártyrum Ju" (IA copy (m.pdf) pdf (word seen))
- 02-16: "rii corónam acceperunt." -> "rii corónam accepérunt." (IA copy (m.pdf) pdf (word seen))
- 02-19: ": sanctórum martyrum Pu" -> ": sanctórum mártyrum Pu" (IA copy (m.pdf) pdf (word seen))
- 03-02: "b Alexándro imperatore et" -> "b Alexándro imperatóre et" (IA copy (m.pdf) pdf (word seen))
- 03-17: " sepelívit. Alexandriæ : " -> " sepelívit. Alexandríæ : " (IA copy (m.pdf) pdf (word seen))
- 03-18: "erátæ fidei Synodus œc" -> "erátæ fidei Sýnodus œc" (IA copy (m.pdf) pdf (word seen))
- 04-06: "ti Guliélmi Abbatis, v" -> "ti Guliélmi Abbátis, v" (IA copy (m.pdf) pdf (word seen))
- 04-09: "áli sanctus Augustinus tr" -> "áli sanctus Augustínus tr" (IA copy (m.pdf) pdf (word seen))
- 04-10: "In Africa : sanctorum má" -> "In Africa : sanctórum má" (IA copy (m.pdf) pdf (word seen))
- 04-14: "i Frontónis Abbatis, c" -> "i Frontónis Abbátis, c" (IA copy (m.pdf) pdf (word seen))
- 04-17: "ti Stéphani Abbatis. Q" -> "ti Stéphani Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 04-18: "is. Qui sub Commodo pr" -> "is. Qui sub Cómmodo pr" (IA copy (m.pdf) pdf (word seen))
- 04-18: "et Perénnio præfecto, a" -> "et Perénnio præfécto, a" (IA copy (m.pdf) pdf (word seen))
- 04-18: "sub Adriáno gloriosum co" -> "sub Adriáno gloriósum co" (IA copy (m.pdf) pdf (word seen))
- 04-22: "ris Papæ et martyris. I" -> "ris Papæ et mártyris. I" (IA copy (m.pdf) pdf (word seen))
- 04-27: "cti Joánnis Abbatis, q" -> "cti Joánnis Abbátis, q" (IA copy (m.pdf) pdf (word seen))
- 04-29: "longum apud præfatam ur" -> "longum apud præfátam ur" (IA copy (m.pdf) pdf (word seen))
- 04-29: "cti Hugónis Abbatis. I" -> "cti Hugónis Abbátis. I" (IA copy (m.pdf) pdf (word seen))
- 04-29: "cti Robérti Abbatis Ci" -> "cti Robérti Abbátis Ci" (IA copy (m.pdf) pdf (word seen))
- 05-03: "um mártyrum Alexandri Pa" -> "um mártyrum Alexándri Pa" (IA copy (m.pdf) pdf (word seen))
- 05-04: ", et váriis afflicta cr" -> ", et váriis afflícta cr" (IA copy (m.pdf) pdf (word seen))
- 05-07: "eátæ Fláviæ Domitillæ ví" -> "eátæ Fláviæ Domitíllæ ví" (IA copy (m.pdf) pdf (word seen))
- 05-11: "ecátus est. Natalis es" -> "ecátus est. Natális es" (IA copy (m.pdf) pdf (word seen))
- 05-11: "ncti Maióli Abbatis Cl" -> "ncti Maióli Abbátis Cl" (IA copy (m.pdf) pdf (word seen))
- 05-14: "ti Pachómii Abbatis. Q" -> "ti Pachómii Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 05-30: "pe martyrio coronatus es" -> "pe martyrio coronátus es" (IA copy (m.pdf) pdf (word seen))
- 06-01: "ti Caprásii Abbatis. T" -> "ti Caprásii Abbátis. T" (IA copy (m.pdf) pdf (word seen))
- 06-02: "de fústibus graviter ma" -> "de fústibus gráviter ma" (IA copy (m.pdf) pdf (word seen))
- 06-03: ", post dira supplicia to" -> ", post dira supplícia to" (IA copy (m.pdf) pdf (word seen))
- 06-06: "tum Duplex, Cæsareæ in" -> "tum Duplex, Cæsaréæ in" (IA copy (m.pdf) pdf (word seen))
- 06-06: "n Cilícia : sanctorum má" -> "n Cilícia : sanctórum má" (IA copy (m.pdf) pdf (word seen))
- 06-07: "si Diáconi, Sabiniani, W" -> "si Diáconi, Sabiniáni, W" (IA copy (m.pdf) pdf (word seen))
- 06-07: "cti Robérti Abbatis Or" -> "cti Robérti Abbátis Or" (IA copy (m.pdf) pdf (word seen))
- 06-10: "æ Margarítæ reginæ, a" -> "æ Margarítæ regínæ, a" (IA copy (m.pdf) pdf (word seen))
- 06-14: "o ordinátus Episcopus : " -> "o ordinátus Epíscopus : " (IA copy (m.pdf) pdf (word seen))
- 06-15: "i Landelíni Abbatis. A" -> "i Landelíni Abbátis. A" (IA copy (m.pdf) pdf (word seen))
- 06-16: "coni. Qui a beato Ir" -> "coni. Qui a beáto Ir" (IA copy (m.pdf) pdf (word seen))
- 06-16: "emóvicis in Gallia : " -> "emóvicis in Gállia : " (IA copy (m.pdf) pdf (word seen))
- 06-17: "is : sancti Aviti Pr" -> "is : sancti Avíti Pr" (IA copy (m.pdf) pdf (word seen))
- 06-18: ": sanctórum martyrum Cy" -> ": sanctórum mártyrum Cy" (IA copy (m.pdf) pdf (word seen))
- 06-24: "Apostolórum discipuli, e" -> "Apostolórum discípuli, e" (IA copy (m.pdf) pdf (word seen))
- 06-25: "beáti Pauli Apostoli. R" -> "beáti Pauli Apóstoli. R" (IA copy (m.pdf) pdf (word seen))
- 07-03: "odam Paulo, martyres ex" -> "odam Paulo, mártyres ex" (IA copy (m.pdf) pdf (word seen))
- 07-11: "s sanctórum martyrum Ja" -> "s sanctórum mártyrum Ja" (IA copy (m.pdf) pdf (word seen))
- 07-11: "ti Procópii Abbatis, m" -> "ti Procópii Abbátis, m" (IA copy (m.pdf) pdf (word seen))
- 07-15: "Epíscopi et martyris. N" -> "Epíscopi et mártyris. N" (IA copy (m.pdf) pdf (word seen))
- 07-16: ": sanctórum martyrum At" -> ": sanctórum mártyrum At" (IA copy (m.pdf) pdf (word seen))
- 07-19: " inédia, et variis to" -> " inédia, et váriis to" (IA copy (m.pdf) pdf (word seen))
- 07-20: "vírginis et martyris. F" -> "vírginis et mártyris. F" (IA copy (m.pdf) pdf (word seen))
- 07-20: "cti Vulmári Abbatis, a" -> "cti Vulmári Abbátis, a" (IA copy (m.pdf) pdf (word seen))
- 07-25: " Cucuphátis martyris. Q" -> " Cucuphátis mártyris. Q" (IA copy (m.pdf) pdf (word seen))
- 07-26: "t. Romæ via Latina : " -> "t. Romæ via Latína : " (IA copy (m.pdf) pdf (word seen))
- 07-27: "in laude et osculo Dó" -> "in laude et ósculo Dó" (IA copy (m.pdf) pdf (word seen))
- 07-29: "sancti Lupi Episcopi et" -> "sancti Lupi Epíscopi et" (IA copy (m.pdf) pdf (word seen))
- 08-02: "ani Papæ et martyris. Q" -> "ani Papæ et mártyris. Q" (IA copy (m.pdf) pdf (word seen))
- 08-04: "Is ab eódem Apostolo Th" -> "Is ab eódem Apóstolo Th" (IA copy (m.pdf) pdf (word seen))
- 08-07: " renuísset, gladio pe" -> " renuísset, gládio pe" (IA copy (m.pdf) pdf (word seen))
- 08-09: "tiæ : beáti Joannis de" -> "tiæ : beáti Joánnis de" (IA copy (m.pdf) pdf (word seen))
- 08-11: "onfiterétur constantia : " -> "onfiterétur constántia : " (IA copy (m.pdf) pdf (word seen))
- 08-11: "rtyrio fuit illustris. A" -> "rtyrio fuit illústris. A" (IA copy (m.pdf) pdf (word seen))
- 08-12: "is célebrem Alexander Qu" -> "is célebrem Alexánder Qu" (IA copy (m.pdf) pdf (word seen))
- 08-13: " discípuli, aliique pl" -> " discípuli, aliíque pl" (IA copy (m.pdf) pdf (word seen))
- 08-14: "nis. Romæ : natalis be" -> "nis. Romæ : natális be" (IA copy (m.pdf) pdf (word seen))
- 08-16: "iónis beátæ Mariæ : " -> "iónis beátæ Maríæ : " (IA copy (m.pdf) pdf (word seen))
- 08-17: ": sanctórum martyrum Li" -> ": sanctórum mártyrum Li" (IA copy (m.pdf) pdf (word seen))
- 08-17: "um Liberáti Abbatis, B" -> "um Liberáti Abbátis, B" (IA copy (m.pdf) pdf (word seen))
- 08-18: " Hujus dies natalis fu" -> " Hujus dies natális fu" (IA copy (m.pdf) pdf (word seen))
- 08-18: "imo séptimo Kalendas Se" -> "imo séptimo Kaléndas Se" (IA copy (m.pdf) pdf (word seen))
- 08-23: ": sanctórum martyrum Cl" -> ": sanctórum mártyrum Cl" (IA copy (m.pdf) pdf (word seen))
- 09-03: "um Aigúlphi Abbatis Li" -> "um Aigúlphi Abbátis Li" (IA copy (m.pdf) pdf (word seen))
- 09-05: "cti Bertíni Abbatis. A" -> "cti Bertíni Abbátis. A" (IA copy (m.pdf) pdf (word seen))
- 09-06: " Eleuthérii Abbatis, s" -> " Eleuthérii Abbátis, s" (IA copy (m.pdf) pdf (word seen))
- 09-09: "cti Queráni Abbatis." -> "cti Queráni Abbátis." (IA copy (m.pdf) pdf (word seen))
- 09-12: "um plúrimos convertisset ad" -> "um plúrimos convertísset ad" (IA copy (m.pdf) pdf (word seen))
- 09-15: " in Christi confessione vi" -> " in Christi confessióne vi" (IA copy (m.pdf) pdf (word seen))
- 09-16: "nis Ordinis Prædicatorum. Q" -> "nis Ordinis Prædicatórum. Q" (IA copy (m.pdf) pdf (word seen))
- 09-26: " et Justínæ virginis. Q" -> " et Justínæ vírginis. Q" (IA copy (m.pdf) pdf (word seen))
- 09-26: " beáti Nili Abbatis, f" -> " beáti Nili Abbátis, f" (IA copy (m.pdf) pdf (word seen))
- 09-30: " probatórum Monachorum im" -> " probatórum Monachórum im" (IA copy (m.pdf) pdf (word seen))
- 10-03: "cti Gerárdi Abbatis." -> "cti Gerárdi Abbátis." (IA copy (m.pdf) pdf (word seen))
- 10-16: "i Berchárii Abbatis et" -> "i Berchárii Abbátis et" (IA copy (m.pdf) pdf (word seen))
- 10-16: "ancti Galli Abbatis, d" -> "ancti Galli Abbátis, d" (IA copy (m.pdf) pdf (word seen))
- 10-17: "áltero pede reddidit sp" -> "áltero pede réddidit sp" (IA copy (m.pdf) pdf (word seen))
- 10-19: "cti Ethbíni Abbatis. O" -> "cti Ethbíni Abbátis. O" (IA copy (m.pdf) pdf (word seen))
- 10-22: " Hilariónis Abbatis, c" -> " Hilariónis Abbátis, c" (IA copy (m.pdf) pdf (word seen))
- 10-24: "cti Martíni Abbatis. I" -> "cti Martíni Abbátis. I" (IA copy (m.pdf) pdf (word seen))
- 10-26: "idi : beáti Damiani Fu" -> "idi : beáti Damiáni Fu" (IA copy (m.pdf) pdf (word seen))
- 11-03: "umerabílium Martyrum, q" -> "umerabílium Mártyrum, q" (IA copy (m.pdf) pdf (word seen))
- 11-04: "i Joannícii Abbatis. I" -> "i Joannícii Abbátis. I" (IA copy (m.pdf) pdf (word seen))
- 11-05: "atris beáti Joannis Ba" -> "atris beáti Joánnis Ba" (IA copy (m.pdf) pdf (word seen))
- 11-12: "sancti Nili Abbatis. Q" -> "sancti Nili Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 11-14: " plurimárum sanctarum mu" -> " plurimárum sanctárum mu" (IA copy (m.pdf) pdf (word seen))
- 11-16: "cti Othmári Abbatis." -> "cti Othmári Abbátis." (IA copy (m.pdf) pdf (word seen))
- 11-21: "i Columbáni Abbatis. Q" -> "i Columbáni Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 11-23: "letiáni sub Daciano pr" -> "letiáni sub Daciáno pr" (IA copy (m.pdf) pdf (word seen))
- 12-05: "sancti Sabæ Abbatis. Q" -> "sancti Sabæ Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 12-07: "universális Ecclesia de" -> "universális Ecclésia de" (IA copy (m.pdf) pdf (word seen))
- 12-08: "ti Romaríci Abbatis. Q" -> "ti Romaríci Abbátis. Q" (IA copy (m.pdf) pdf (word seen))
- 12-09: "ti Cypriáni Abbatis, m" -> "ti Cypriáni Abbátis, m" (IA copy (m.pdf) pdf (word seen))
- 12-14: "cti Agnélli Abbatis, g" -> "cti Agnélli Abbátis, g" (IA copy (m.pdf) pdf (word seen))
- 12-20: "ac de causa totius pó" -> "ac de causa totíus pó" (IA copy (m.pdf) pdf (word seen))
- 08-18: "Kaléndas Septembris" -> "Kaléndas Septémbris" (IA copy (m.pdf) pdf (word seen))
- 01-02: "Tres Lectiones, Romæ" -> "Tres Lectiones. Romæ" (IA copy (m.pdf) pdf 17)
- 01-16: "defúnctus est. Memoria Maróchii" -> "defúnctus est. Memoria. Maróchii" (IA copy (m.pdf) pdf 25, 27)
Hand fills in the live data brought to the same text: 2026/11-26, 2027/01-01, 2027/01-15, 2027/02-15, 2027/02-25, 2027/04-14, 2027/05-30, 2027/06-01, 2027/06-09, 2027/06-12, 2027/07-12, 2027/07-22, 2027/07-31, 2027/08-19, 2027/10-14, 2027/11-26.

## 11. Constitutions 1890 (Pretiosa): words cut at the edge of the scan (xmas09 item 10)
Read on the Internet Archive copy, whose pages are whole. Next days: 2 and 4 January 2027.
- portion 0: "ConstituPrologus. tionibus" -> "Constitutionibus" (IA pdf 349-350)
- portion 2: "corrigere, IN Quod agenda dum, quidqu defluam Ad habeat quae impedi saluter hoc de utiles Ut ig mus, t culpam Poenis gra" -> "corrigere, communitatem involvant. Nulla" (IA pdf 350-351)
- portion 2: "Ordine nost communi" -> "Ordine nostro in communi" (IA pdf 351)
- portion 2: "cum poena , quod" -> "cum hac poena, quod" (IA pdf 351)
- portion 2: "tamen po aliquos" -> "tamen possunt aliquos" (IA pdf 351)
- portion 2: "ut vio expedire" -> "ut viderint expedire" (IA pdf 351)
- portion 2: "conscripsimus : in duas" -> "conscripsimus : in quo duas" (IA pdf 351)
- portion 3: "dicant Officiu beata" -> "dicant Officium de beata" (IA pdf 351)
- portion 3: "et o alias Horas" -> "et omnes alias Horas" (IA pdf 351)
- portion 3: "cum aliq Praelatus" -> "cum aliquibus Praelatus" (IA pdf 351)
- portion 3: "quam n in Ecclesia" -> "quam noctis, in Ecclesia" (IA pdf 351)
- portion 3: "ne Fratres devoti amittant" -> "ne Fratres devotionem amittant" (IA pdf 351)
- portion 3: "ita dicimus faciendum" -> "ita dicimus esse faciendum" (IA pdf 351)
- portion 3: "servetur ; protrahendo" -> "servetur ; non protrahendo" (IA pdf 351)
- portion 3: "sicut di est," -> "sicut dictum est," (IA pdf 351)
- portion 3: "et minus tempore" -> "et minus : pro tempore" (IA pdf 351)
- portion 3: "Completoriu Ecclesia" -> "Completorium in Ecclesia" (IA pdf 351)
- portion 3: "dicto Co torio" -> "dicto Completorio" (IA pdf 351)
- portion 3: "Aquam as benedictam" -> "Aquam aspergat benedictam" (IA pdf 351)
- portion 3: "in Deum : quod fieri" -> "in Deum : quod etiam fieri" (IA pdf 351)
- portion 3: "secundum correcti et" -> "secundum correctionem et" (IA pdf 351)
- portion 3: "Magistri Or nostri" -> "Magistri Ordinis nostri" (IA pdf 351)
- portion 3: "observari quod nulli" -> "observari : ita quod nulli" (IA pdf 351)
- portion 3: "non ha in domibus" -> "non habeant in domibus" (IA pdf 351)
- portion 3: "Solus H madarius" -> "Solus Hebdomadarius" (IA pdf 351)
- portion 3: "serica utat" -> "serica utatur." (IA pdf 351)
- portion 4: "chorum ven inclinent" -> "chorum venerint, inclinent" (IA pdf 351)
- portion 4: "venerint : signo" -> "venerint : facto signo" (IA pdf 351)
- portion 4: "vel inc profunde" -> "vel inclinati profunde" (IA pdf 351)
- portion 4: "in Deum. It facto" -> "in Deum. Iterum facto" (IA pdf 351)
- portion 4: "signo Cr et ad" -> "signo Crucis ; et ad" (IA pdf 351)
- portion 4: "vel pro nant se" -> "vel prosternant se" (IA pdf 351)
- portion 4: "faciendum est, qu Pater" -> "faciendum est, quoties Pater" (IA pdf 351)
- portion 4: "ante Lecti et in" -> "ante Lectiones, et in" (IA pdf 351)
- portion 4: "ad utrumque A noster" -> "ad utrumque Pater noster" (IA pdf 351)
- portion 15: "Minorum : contigerit" -> "Minorum : cum contigerit" (IA pdf 356-357)
- portion 15: "absente gistro" -> "absente Magistro" (IA pdf 356-357)
- portion 15: "dumtaxat Provi potest" -> "dumtaxat Provincia, potest" (IA pdf 356-357)
- portion 15: "Provincia tantum unquis silentium" -> "Provincia tantum uni. Si quis silentium" (IA pdf 356-357)
- portion 15: "dederit : in prandio" -> "dederit : in uno prandio" (IA pdf 356-357)
- portion 15: "unam disciplin recipiat" -> "unam disciplinam recipiat" (IA pdf 356-357)
- portion 15: "non dispensa nisi" -> "non dispensetur, nisi" (IA pdf 356-357)
- portion 15: "hoc raro, rationabili" -> "hoc raro, et ex rationabili" (IA pdf 356-357)
- portion 15: "Vesperas silent teneant" -> "Vesperas silentium teneant" (IA pdf 356-357)
- portion 15: "A mi vero" -> "A minutis vero" (IA pdf 356-357)
- portion 15: "Fratre Capitulo" -> "Fratres in Capitulo" (IA pdf 356-357)
- portion 15: "Priorum arbe puniantur" -> "Priorum arbitrio puniantur" (IA pdf 356-357)
- portion 15: "silentium freg in uno" -> "silentium fregerit : in uno" (IA pdf 356-357)
- portion 16: "communi co Capituli" -> "communi consilio Capituli" (IA pdf 357)
- portion 16: "diligenter examin et examinationem" -> "diligenter examinent ; et examinationem" (IA pdf 357)
- portion 16: "judicio an debeant" -> "judicio an recipi debeant" (IA pdf 357)
- portion 16: "Capitulum : pr nant se" -> "Capitulum : prosternant se" (IA pdf 357)
- portion 16: "quaerant : respon Misericordiam" -> "quaerant : respondeant, Misericordiam" (IA pdf 357)
- portion 16: "erectis, ex eis" -> "erectis, exponat eis" (IA pdf 357)
- portion 16: "Qui si respon se velle" -> "Qui si respondeant se velle" (IA pdf 357)
- portion 16: "qui incoepi perficiat" -> "qui incoepit, ipse perficiat" (IA pdf 357)
- portion 16: "depositis saecul vestibus" -> "depositis saecularibus vestibus" (IA pdf 357)
- portion 16: "in Capitulo recipi Verumtamen" -> "in Capitulo recipiantur. Verumtamen" (IA pdf 357)
- portion 16: "vitam prom et obedientiam" -> "vitam promittant ; et obedientiam" (IA pdf 357)
- portion 16: "tempus prob eis" -> "tempus probationis eis" (IA pdf 357)
- portion 16: "mores expe eorum" -> "mores experiantur eorum" (IA pdf 357)
- portion 16: "an s an ratiociniis" -> "an servus ; an ratiociniis" (IA pdf 357)
- portion 16: "professionis : vel occultam infirmitatem" -> "professionis : vel occultam habeat infirmitatem" (IA pdf 357)
- portion 16: "vel pro nem, nisi" -> "vel professionem, nisi" (IA pdf 357)
- portion 16: "dederit lic specialem" -> "dederit licentiam specialem" (IA pdf 357)
- portion 16: "vel majoris Capituli" -> "vel majoris partis Capituli" (IA pdf 357)
- portion 16: "nec alic ejus" -> "nec aliquis de ejus" (IA pdf 357)
- portion 16: "partium Fratru sunt" -> "partium Fratrum, qui sunt" (IA pdf 357)
- portion 16: "annos : nec fiat" -> "annos : nec receptus fiat" (IA pdf 357)
- portion 16: "Nullus Re professus" -> "Nullus Religiosus professus" (IA pdf 357)
- portion 16: "ad Ordin strum" -> "ad Ordinem nostrum" (IA pdf 357)
- portion 16: "Conذات" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 16: "Conذات" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 28: "Conذنus" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 28: "Conذنus" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 33: "Conذنتus" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 34: "Conذنتus" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 34: "Conذنتus" -> "Conventus" (IA pdf 357, 365, 369 (Conventus))
- portion 16: "Nec Conventus recipiat" -> "Nec Conventus aliquis recipiat" (IA pdf 357)
- portion 56: "qualibet Pro- provincia" -> "qualibet Provincia" (IA pdf 385)
- portion 24: "procura- verit" -> "procuraverit" (word divided at the end of a line)
- portion 24: "per- petrando" -> "perpetrando" (word divided at the end of a line)
- portion 24: "trans- euntibus" -> "transeuntibus" (word divided at the end of a line)
- portion 24: "satis- actionem" -> "satisactionem" (word divided at the end of a line)
- portion 24: "oscu- lum" -> "osculum" (word divided at the end of a line)
- portion 25: "obedien- tia" -> "obedientia" (word divided at the end of a line)
- portion 25: "satis- actionem" -> "satisactionem" (word divided at the end of a line)
- portion 25: "Gene- ralis" -> "Generalis" (word divided at the end of a line)
- portion 25: "falsifica- verit" -> "falsificaverit" (word divided at the end of a line)
- portion 25: "atro- citer" -> "atrociter" (word divided at the end of a line)
- portion 25: "por- tare" -> "portare" (word divided at the end of a line)
- portion 56: "ze- lum" -> "zelum" (word divided at the end of a line)
- portion 56: "praedi- candum" -> "praedicandum" (word divided at the end of a line)
- portion 56: "Fra- trum" -> "Fratrum" (word divided at the end of a line)
- portion 56: "praedica- tionem" -> "praedicationem" (word divided at the end of a line)
- portion 56: "benedi- ctione" -> "benedictione" (word divided at the end of a line)
- portion 56: "Evange- lici" -> "Evangelici" (word divided at the end of a line)
- portion 56: "familia- ritatem" -> "familiaritatem" (word divided at the end of a line)
- portion 56: "Prae- dicare" -> "Praedicare" (word divided at the end of a line)
- portion 56: "prae- dicet" -> "praedicet" (word divided at the end of a line)
- portion 56: "cae- lum" -> "caelum" (word divided at the end of a line)
- portion 57: "Nul- lus" -> "Nullus" (word divided at the end of a line)
- portion 57: "communita- ti" -> "communitati" (word divided at the end of a line)
- portion 24: "satis- actionem" -> "satisfactionem" (IA pdf 363)
- portion 25: "satis- actionem" -> "satisfactionem" (IA pdf 363)

## 12. English (fix/en_lines09.json, 44 lines added; the filed English kept wherever only a spelling changed)
New, my own: the five elogia of 17 Feb, 23 May, 5 July, 11 July, 5 Oct; "Vírgines castæ pueríque" (24 May); "Magíster dicit" (14, 21 March; after Matt. 26:18); "In primogénito" (5 March, after Col. 1:19-20); "facque tuo dignos"; "Pray for us, blessed Angela". "Sub tuum præsídium" on 4 April stood in Latin in the English column: the filed English put in. "Allelúia, allelúia" added to the English of "In manus tuas" in Paschal time (112 lines).

## 13. For Joseph
- 20 March, B. Isnard: his handwritten slip. Joseph's ruling of 12 Dec (read before the printed entry) is not applied: the rank on the slip is unclear and the feast is not in the calendar of 1909.
- B. Martin de Porres, year of birth: printed "sexagésimo nono", corrected by hand to "septuagésimo". Printed text kept.
- 19 Feb, hymn Quænam lingua, last strophe (v1 p. 614, pdf 700, image): "Qui Clavórum áditus sígnaque / que Lánceæ", the "que" twice at the turn of the line; the verse has a syllable too many. No other page prints it, so it is kept as printed: may the second "que" go?
Settled by the coordinator: B. Isnard left out; B. Martin 1569 as printed, the handwriting told in the note of the entry (s_octnov.json); "dextrúxit" corrected (section 15).

## 14. Not checked
The pages in a browser; chant ties for the changed words (tools/chant); the ten machine-read Offices line by line (section 5); the first words of section 5 against the image.

## 15. Second delivery, part 1: the machine-read Offices of January and February, line by line on the page
Read whole on the page image (260 to 290 dpi, doubtful letters at 600): v1 pdf 667-678 In Monte Oliveti (26 Jan), 678-692 Commemoratio Passionis (20 Feb in v615; 15 March in r09a), 692-700 Translatio S. Catharinæ (4 Feb), 700-711 SS. Lanceæ et Clavorum (19 Feb), 711-723 SS. Sindonis (26 Feb). Psalms were not compared (they come from the Psalter).
| Office, place | old | new | page | why |
|---|---|---|---|---|
| Oratio, lessons 6 | E T óbtulit | Et óbtulit | v1 pdf 672 | large initial cut |
| Oratio, lesson_heads 7 | Lectio sancti | Léctio sancti | v1 pdf 674 |  |
| Commemoratio Passionis, lesson_heads 7 | Lectio sancti | Léctio sancti | v1 pdf 687 |  |
| Commemoratio Passionis, lesson_heads 4 | Augustini | Augustíni | v1 pdf 684 |  |
| Commemoratio Passionis, homily7 | cap. 19. Joánnis, ante médium. | cap. 19. Joannis, ante medium. | v1 pdf 687 | references are printed without accents (my own slip of the first delivery) |
| Commemoratio Passionis, hymn_dox 0 | Paráclito, / | Paráclito / | v1 pdf 679, 689 | no comma, both times |
| Translatio S. Catharinæ Senensis V. O. P., laud.ant 2 | óperam dabit | óperam dabat | v1 pdf 699 |  |
| Translatio S. Catharinæ Senensis V. O. P., mat.nants 1 1 | in córporo suo | in córpore suo | v1 pdf 695 |  |
| Translatio S. Catharinæ Senensis V. O. P., lessons 3 | in córporo meo | in córpore meo | v1 pdf 695 |  |
| Translatio S. Catharinæ Senensis V. O. P., lessons 5 | Interea vero | Intérea vero | v1 pdf 696 | opening in capitals, house rule |
| Translatio S. Catharinæ Senensis V. O. P., lesson_heads 7 | Lectio sancti | Léctio sancti | v1 pdf 697 |  |
| SS. Lanceæ et Clavorum, lesson_heads 7 | Lectio sancti | Léctio sancti | v1 pdf 707 |  |
| SS. Lanceæ et Clavorum, v1.hymn 2 | O clavi | O Clavi | v1 pdf 700 | capital C, as elsewhere in this Office |
| SS. Lanceæ et Clavorum, homily7 | in Joánnem | in Joannem | v1 pdf 707 | references are printed without accents (my own slip of the first delivery) |
| Commemoratio Passionis, v1.hymn 1 | Accincta heu | Accíncta heu | v1 pdf 678 | opening in capitals, house rule |
| SS. Sindonis, lesson_heads 7 | Lectio sancti | Léctio sancti | v1 pdf 719 |  |
| SS. Sindonis, lessons 5 | Bonum linteum | Bonum línteum | v1 pdf 717 |  |
| SS. Sindonis, lessons 7 | Parasceve græce | Parascéve græce | v1 pdf 719 | opening in capitals, house rule; "parascéve" printed in the Gospel above |
| SS. Sindonis, mat.invit | *Veníte | * Veníte | v1 pdf 712 | space |
| SS. Quinque Vulnerum, resp 4 | dextrúxit | destrúxit | v1 pdf 729 | misprint of the book: "dextrúxit"; the right form in the same Office, v1 p. 646, pdf 732, chapter of Terce or None and elsewhere ("qui destrúxit mortem") |
| SS. Lanceæ et Clavorum, homily7 | Episcopi. | Epíscopi. | v1 pdf 707 |  |
| Pretiosissimi Sanguinis, homily7 | Episcopi. | Epíscopi. | v1 pdf 743 |  |
| Pretiosissimi Sanguinis, homily7 | in Joánnem | in Joannem | v1 pdf 743 | references are printed without accents |
| Compassio B. Mariæ, homily7 | in Joánnem | in Joannem | v1 pdf 758 | references are printed without accents |
- Because of the missing space after the star, the invitatory of 26 Feb was said whole seven times; now whole and half in turn. apply_pairs.py does this too.
- With "dabat" and "in córpore" the English already filed for those lines is found (4 Feb).
- On the letter i this scan does not tell a dot from an accent: some unaccented i have the same mark (fuit, scriptum). So "rivis", "Diris", "sine", "ista", "quique", "véteri", where the mark could be either, stand without accent, as this book prints every word of two syllables; and the accents on i that I set in the first delivery rest on the image only as far as the image can show it.
- Correction of my first delivery: accents wrongly put in the references of four homilies (Joannem, Joannis, medium).
- Also seen: 17, 19, 20, 21 May 2027 the heading "Lectio sancti Evangélii" without accent, from another source; not looked up yet.
