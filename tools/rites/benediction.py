# Exposition and Benediction of the Blessed Sacrament (rites.html#benediction), asked for by Joseph on 24 Dec 2026: "add traditonal benediction". Read by tools/rites/build.py.
# The rubrics: Processionarium 1913, pp. 320-322, and 1930, pp. 322-323 (the end of the procession of the Blessed Sacrament, which rules every blessing with it), and the Cæremoniale of 1869, nn. 1749-1753, pp. 516-518
# (n. 1751: "In Expositione, Benedictione et Repositione SS. Sacramenti, quæ fit sine Processione"). Latin and English as they stand on processions.html (tools/proc/proc_monthly.py), where they were read on the page images.
# The chants: Cantus pro Benedictionibus SS. Sacramenti in Ordine Fratrum Prædicatorum, ed. fr. M. Barge O.P. (Desclée, 1909), pp. 1-15 (tools/chant/ben09): gabc/op-b09-*. The versicle and the prayers, which that book prints without notes
# or not at all, have the notes of the procession (the Processionary's own tones). Five chants and the Te Deum of the book stood on the site already and keep the notes of the book named with them.
# The English of the Tantum ergo, of its versicle and prayer is that of the Saint Dominic Missal (1959), of the psalm and of the verses of Scripture the Douay-Rheims; the rest was made for the site.
import html, os, re
import habit, receptions
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CB = 'Cantus pro Benedictionibus SS. Sacramenti O.P. 1909'
CH = {}
def body(f): return open(os.path.join(W, f), encoding='utf-8').read().split('%%')[-1].strip()
def b09(k): return body('gabc/op-b09-%s.gabc' % k).split('\n')
def add(k, mode, src, v, **o): CH['ben' + k] = dict(dict(mode=mode, src=src, v=v), **o)
def proc(start):   # a piece of the procession (processions.html), by the first letters of its words -> its divisions at the double bars
    s = open(os.path.join(W, 'processions.html'), encoding='utf-8').read(); say = lambda g: re.sub(r'\W', '', re.sub(r'<[^>]*>|\([^)]*\)', '', g))
    hit = {html.unescape(g) for g in re.findall(r'<script type="text/gabc">(.*?)</script>', s, re.S) if say(html.unescape(g)).startswith(re.sub(r'\W', '', start))}; assert len(hit) == 1, (start, len(hit))
    return ['(f3) ' + x.strip() + ' (::)' for x in hit.pop().replace('(f3)', '', 1).split('(::)') if x.strip()]

NOTES1 = b09('adoro')[0]                                     # the first strophe has the notes, the other six are sung to them; each line falls 6 + 5
def strophe(words):
    """a strophe of the Adóro te on the notes of the first (syllables parted by -)"""
    n = re.findall(r'[^\s()]+\(([^)]*)\)', re.sub(r'^\(c3\) ', '', NOTES1)); n = [x for x in n if not re.fullmatch(r'[;:,]+\d?', x)]; assert len(n) == 44, len(n)
    bars = re.findall(r' \(([;:]+\d?)\)', NOTES1); assert len(bars) == 8, bars; out, k = '(c3)', 0
    for w in words.split():
        for i, x in enumerate(w.split('-')): out += (' ' if not i else '') + '%s(%s)' % (x, n[k]); k += 1
        if k % 11 in (0, 6): out += ' (%s)' % bars[k // 11 * 2 - 1 if k % 11 == 0 else k // 11 * 2]
    assert k == 44, (k, words); return out
ADORO = [NOTES1] + [strophe(x) for x in (
    'Vi-sus, gu-stus, ta-ctus in te fál-li-tur, Sed au-dí-tu so-lo tu-to cré-di-tur, Cre-do quid-quid di-xit De-i Fí-li-us: Nil hoc Ve-ri-tá-tis ver-bo vé-ri-us.',
    'In cru-ce la-té-bat so-la Dé-i-tas, At hic la-tet si-mul et hu-má-ni-tas: Am-bo ta-men cre-dens, at-que cón-fi-tens, Pe-to quod pe-tí-vit la-tro pœ́-ni-tens.',
    'Pla-gas, sic-ut Tho-mas, non in-tú-e-or, De-um ta-men me-um te con-fí-te-or; Fac me ti-bi sem-per ma-gis cré-de-re, In te spem ha-bé-re, te di-lí-ge-re.',
    'O me-mo-ri-á-le mor-tis Dó-mi-ni, Pa-nis vi-vus vi-tam præ-stans hó-mi-ni, Præ-sta me-æ men-ti de te ví-ve-re, Et te il-li sem-per dul-ce sá-pe-re.',
    'Pi-e Pel-li-cá-ne, Je-su Dó-mi-ne, Me im-mún-dum mun-da tu-o sán-gui-ne, Cu-jus u-na stil-la sal-vum fá-ce-re To-tum mun-dum quit ab o-mni scé-le-re.',
    'Je-su, quem ve-lá-tum nunc a-spí-ci-o, O-ro fi-at il-lud quod tam sí-ti-o: Ut te re-ve-lá-ta cer-nens fá-ci-e, Vi-su sim be-á-tus tu-æ gló-ri-æ.')]
ADORO[-1] += ' A(ded)men.(cd) (::)'                          # the Amen of the fifth tone in this book (p. 12, with the third Tantum ergo)
P = lambda p: '%s, p%s' % (CB, p)
add('salut', '8', P('. 7'), b09('osalutaris')); add('adoro', '5', P('p. 6–7') + '; the strophes after the first are sung to its notes', ADORO); add('ave', '6', P('. 8'), b09('aveverum'))
add('panisa', '7', P('p. 8–9'), b09('panis-1')); add('panisb', '4', P('. 9'), b09('panis-2')); add('venite', '1', P('p. 2–3'), [' '.join(b09('venite'))]); add('papa', '', P('. 10'), b09('pontifice'), plain=1)
add('petrus', '7', P('p. 10–11'), [' '.join(b09('tuespetrus'))]); add('cor', '1', P('. 15'), [' '.join(b09('corjesu'))]); add('parce', '1', P('. 15'), [' '.join(b09('parce'))])
for i, (m, p) in enumerate((('3', '. 11'), ('6', 'p. 11–12'), ('5', '. 12'), ('1', 'p. 12–13'), ('2', '. 13'), ('4', '. 14')), 1): add('tan%d' % i, m, P(p), b09('tantum-%d' % i))
for i, k, p in (('5', 'laudate-5', '. 14'), ('6', 'laudate-6', '. 15')): add('laud' + i, i, P(p), [' '.join(b09(k)).split('(::)')[0] + '(::)'])
GB = 'GregoBase, the Dominican version of this chant'
def op(k): return ' '.join(body('data/chant/op/%s.gabc' % k).split()).replace("<sp>'ae</sp>", 'æ')
add('sacrum', '5', GB, [op('7187')]); add('suavis', '6', GB, [op('5027')]); add('homo', '6', GB, [op('6314').split(' Gló(')[0]]); add('elias', '3', 'Antiphonarium O.P. 1862, vol. 2 (pdf 209)', [op('J2-209-9')]); add('unus', '1', 'Antiphonarium O.P. 1862, vol. 2 (pdf 218)', [op('J2-218-5')])
VT = 'Processionarium 1913, p. 321: the tone for versicles, pp. 395–396'; PT = 'The tone for prayers in the Processionarium of 1913, pp. 407–408, set to these words'
add('panem', '', VT, proc('VPanem de cælo præstitísti eis ROmne'), plain=1); add('panemal', '', VT, proc('VPanem de cælo præstitísti eis allelúia'), plain=1)
OR = proc('Orémus Deus qui nobis'); PO = proc('VOrémus pro Dómino Papa')
assert [len(x) for x in (CH['benpanem']['v'], CH['benpanemal']['v'], OR, PO)] == [2, 2, 3, 4], (len(OR), len(PO))
add('fiat', '', VT.replace('p. 321: t', '').replace('Processionarium 1913, he', 'Processionarium 1913: the') + ', set to these words', ['(f3) <sp>V/</sp>. Fi(h)at(h) ma(h)nus(h) tu(h)a(h) su(h)per(h) vi(h)rum(h) déx(h)te(h)ræ(h) tu(h)æ.(f) (::)', '(f3) <sp>R/</sp>. Et(h) su(h)per(h) fí(h)li(h)um(h) hó(h)mi(h)nis(h) quem(h) con(h)fir(h)má(h)sti(h) ti(h)bi.(f) (::)'], plain=1)
add('or', '', PT, [OR[0]], plain=1); add('amen', '', PT, [OR[2]], plain=1); add('qui', '', PT, [OR[1]], plain=1); add('pro', '', PT, [PO[2].replace(' N.(h)', ' <i>N.</i>(h),(h)') if 0 else PO[2]], plain=1)

ENP = 'The English is that of the Saint Dominic Missal (1959), p. 350'
def rite(a):
    L, am, caer0 = receptions.tools(a)
    def caer(n, p, la, en, sh, **o): return dict(caer0(n, p, la, en, sh, **o), sh=sh)   # (nearly every rubric of the exposition is the Cæremoniale's: its name stands in "About this text", not after each)
    def C(k, la, en, p, g=None, **o):   # a line of the book of 1909
        d = dict(k=k, la=la, en=en, src='%s, %s' % (CB, p), ref=1, **o)
        if g: d['g'] = 'ben' + g
        return d
    # ---- the exposition
    exp = [
     caer('1751', '517', 'In Expositione, Benedictione et Repositione SS. Sacramenti, quæ fit sine Processione, serventur etiam ritus prædicti, cum aliquibus differentiis, ut infra.',
          'In the exposition, blessing and reposition of the Most Blessed Sacrament that is made without a procession, the same rites are also kept as in the procession, with some differences, as below.', ''),
     caer('1751', '518', 'Ad exponendum vel reponendum SS. Sacramentum, Diaconus assistens, vel alius Sacerdos Superpelliceo, et etiam Stola dum SS. Sacramentum tractat, indutus, vel (si neuter adfuerit) ipsemet Celebrans sacram Hostiam extrahat e Tabernaculo cum debitis reverentiis (V. n.° 858.) et in Ostensorio includat, Ostensoriumque in throno, in loco eminentiori, collocet (V. n.° 352.) si fuerit ibi collocandum, ex quo postea ante Benedictionem illud deponat.',
          'To expose or repose the Most Blessed Sacrament, the assisting deacon, or another priest vested in a surplice, and also in a stole while he handles the Most Blessed Sacrament, or (if neither is present) the celebrant himself takes the sacred Host out of the tabernacle with the due reverences (see n. 858), encloses it in the monstrance, and sets the monstrance on the throne, in a higher place (see n. 352), if it is to be placed there; from there he afterwards takes it down before the blessing.',
          'The deacon, or another priest in surplice and stole, or, if there is neither, the celebrant himself, takes the Host from the tabernacle, puts it in the monstrance, and sets this on the throne, if it is to stand there. Before the blessing he takes it down again.'),
     caer('1751', '518', 'Si vero pro dicta Expositione, SS. Sacramentum ex alio Altari sit afferendum, tunc ab aliquo Sacerdote, vel Diacono, Superpelliceo et Stola induto, prius deferatur, comitantibus Ceroferariis, eo modo quo dicitur infra n.° 1916, eodemque modo, absoluta Benedictione, reportetur ubi erat prius. (V. n.° 858.)',
          'But if for this exposition the Most Blessed Sacrament is to be brought from another altar, it is first carried by a priest or deacon vested in surplice and stole, with the candle-bearers accompanying, in the way described below at n. 1916; and in the same way, when the blessing is over, it is carried back where it was before (see n. 858).',
          'If the Blessed Sacrament is brought from another altar, a priest or deacon in surplice and stole carries it, with the candle-bearers, and carries it back in the same way afterwards.', fold='From another altar'),
     caer('1752', '518', 'Facta Expositione, thurificetur SS. Sacramentum, ut supra.', 'When the exposition has been made, the Most Blessed Sacrament is incensed, as above (that is, by the celebrant, kneeling, three times: Processionarium 1913, p. 320).',
          'The celebrant, kneeling, incenses the Blessed Sacrament three times.'),
     caer('1753', '518', 'Si vero de Expositione cum S. Pyxide, conformius est praxi Ecclesiæ quod incensatio non fiat, si S. Pyxis non extrahitur e Tabernaculo. Cum autem extrahitur, more solito thurificetur, et non collocetur in throno, et in benedicendo populum cum illa Sacerdos debet « illam totam cooperire extremitatibus veli oblongi humeralis. » (S. R. C. 23 Febr. 1839.)',
          'In an exposition with the holy ciborium, it is more in keeping with the practice of the Church that there be no incensing, if the holy ciborium is not taken out of the tabernacle. When it is taken out, it is incensed in the usual way, and it is not placed on the throne; and in blessing the people with it the priest must « cover it entirely with the ends of the long humeral veil. » (S.R.C., 23 Feb. 1839.)',
          'With the ciborium: it is incensed only when it is taken out of the tabernacle; it is not set on the throne; and to bless the people the priest covers it wholly with the ends of the long veil.', fold='With the ciborium'),
     caer('1753', '518', 'Si agatur de Expositione 40. Horarum vid. Instructio Clementina.', 'For the Forty Hours’ exposition, see the Clementine Instruction.', '')]
    # ---- before the blessing: the chants of the book of 1909
    f = lambda t, ls: [dict(l, fold=t) for l in ls]
    VI = ['Visus, gustus, tactus in te fállitur, Sed audítu solo tuto créditur, Credo quidquid dixit Dei Fílius: Nil hoc Veritátis verbo vérius.',
          'In cruce latébat sola Déitas, At hic latet simul et humánitas: Ambo tamen credens, atque cónfitens, Peto quod petívit latro pœ́nitens.',
          'Plagas, sicut Thomas, non intúeor, Deum tamen meum te confíteor; Fac me tibi semper magis crédere, In te spem habére, te dilígere.',
          'O memoriále mortis Dómini, Panis vivus vitam præstans hómini, Præsta meæ menti de te vívere, Et te illi semper dulce sápere.',
          'Pie Pellicáne, Jesu Dómine, Me immúndum munda tuo sánguine, Cujus una stilla salvum fácere Totum mundum quit ab omni scélere.',
          'Jesu, quem velátum nunc aspício, Oro fiat illud quod tam sítio: Ut te reveláta cernens fácie, Visu sim beátus tuæ glóriæ. Amen.']
    VE = ['Sight, taste, touch are deceived in thee, but by hearing alone we safely believe: I believe whatever the Son of God has said; nothing is truer than this word of the Truth.',
          'On the cross the Godhead alone lay hid, but here the manhood too is hidden; yet, believing and confessing both, I ask what the penitent thief asked.',
          'The wounds, as Thomas did, I do not see, yet I confess thee to be my God: make me ever believe in thee more and more, have hope in thee, love thee.',
          'O memorial of the Lord’s death, living Bread, that givest life to man, grant to my mind to live by thee, and that thou mayst ever taste sweet to it.',
          'Loving pelican, Lord Jesus, cleanse me, unclean, in thy blood, one drop of which can save the whole world from all wickedness.',
          'Jesus, whom now I look upon veiled, I pray that what I so thirst for may come to pass: that, seeing thee with face unveiled, I may be blessed in the sight of thy glory. Amen.']
    PAN = [('Panis angélicus fit panis hóminum; Dat panis cælicus figúris términum: O res mirábilis! mandúcat Dóminum Pauper, servus et húmilis.', 'The bread of Angels becomes the bread of men; the bread of heaven puts an end to the figures: O wondrous thing! the poor man, the servant and the lowly eats his Lord.'),
           ('Te, trina Déitas, unáque, póscimus: Sic nos tu vísita, sicut te cólimus; Per tuas sémitas duc nos quo téndimus, Ad lucem quam inhábitas. Amen.', 'Thee, God three and one, we implore: so visit us as we worship thee; by thy ways lead us whither we tend, to the light wherein thou dwellest. Amen.')]
    ant = [
     caer('1752', '518', 'Interim cantari poterunt a Choro Hymni, vel Psalmi, vel Antiphonæ, vel Responsoria, vel Litaniæ, vel Cantica, secundum quod Ordinarius vel Prælatus disposuerit, cum Versiculis et Orationibus opportunis sub breviori conclusione; postea Tantum ergo, Genitori, et cætera, ut supra.',
          'Meanwhile the choir may sing hymns, or psalms, or antiphons, or responsories, or litanies, or canticles, as the Ordinary or the Prelate has arranged, with suitable versicles and prayers with the shorter ending; afterwards *Tantum ergo*, *Genitóri*, and the rest, as above.',
          'Meanwhile the choir may sing hymns, psalms, antiphons, responsories, litanies or canticles, as the Ordinary or the Prelate has arranged, with their versicles and prayers. The chants below are those of the Order’s book for Benediction.'),
     C('T', 'O salutáris hóstia, Quæ cæli pandis óstium! Bella premunt hostília: Da robur fer auxílium.', 'O saving Victim, who openest the gate of heaven: hostile wars press on us; give strength, bring aid.', 'p. 7', 'salut.0'),
     C('T', 'Uni, trinóque Dómino, Sit sempitérna glória: Qui vitam sine término Nobis donet in pátria! Amen.', 'To the Lord, one and three, be everlasting glory: may he give us life without end in our fatherland. Amen.', 'p. 7', 'salut.1')]
    ant += f('Adóro te', [C('T', 'Adóro te supplex, latens Déitas, quæ sub his figúris vere látitas; Tibi se cor meum totum súbjicit, Quia te contémplans totum déficit.',
             'I adore thee, a suppliant, O hidden Godhead, who under these figures dost truly lie hid: my heart submits itself wholly to thee, because, contemplating thee, it wholly fails.', 'pp. 6–7', 'adoro.0')]
           + [C('T', x, y, 'pp. 6–7', 'adoro.%d' % i) for i, (x, y) in enumerate(zip(VI, VE), 1)])
    ant += f('Ave verum', [C('T', x, y, 'p. 8', 'ave.%d' % i) for i, (x, y) in enumerate((
             ('Ave verum corpus natum de María Vírgine:', 'Hail, true body, born of the Virgin Mary:'), ('Vere passum, immolátum in cruce pro hómine:', 'which truly suffered, and was sacrificed on the cross for man:'),
             ('Cujus latus perforátum fluxit aqua et sánguine:', 'whose pierced side flowed with water and blood:'), ('Esto nobis prægustátum mortis in exámine:', 'be thou to us a foretaste in the trial of death:'),
             ('O Jesu dulcis! O Jesu pie! O Jesu, fili Maríæ!', 'O sweet Jesus! O loving Jesus! O Jesus, Son of Mary!')))])
    ant += f('Panis angélicus', [C('T', x, y, 'pp. 8–9', 'panisa.%d' % i) for i, (x, y) in enumerate(PAN)]) + f('Panis angélicus, another melody', [C('T', x, y, 'p. 9', 'panisb.%d' % i) for i, (x, y) in enumerate(PAN)])
    ant += f('Veníte, pópuli', [C('T', 'Veníte, pópuli, ad sacrum et immortále mystérium, et libámen agéndum: cum timóre et fide accedámus; mánibus mundis pæniténtiæ munus communicémus quóniam Agnus Dei propter nos Patri sacrifícium propósitum est: ipsum solum adorémus, ipsum glorificémus, cum Angelis clamántes: allelúia.',
             'Come, ye peoples, to the sacred and immortal mystery, and to the offering that is to be made: let us draw near with fear and faith; with clean hands let us share in the gift of penance, for the Lamb of God has been set forth for us as a sacrifice to the Father: him alone let us adore, him let us glorify, crying out with the Angels: alleluia.', 'pp. 2–3', 'venite.0')])
    ant += f('O sacrum convívium', [C('T', 'O sacrum convívium, in quo Christus súmitur: recólitur memória passiónis ejus: mens implétur grátia: et futúræ glóriæ nobis pignus datur, allelúia, allelúia.',
             'O sacred banquet, in which Christ is received: the memory of his Passion is renewed, the mind is filled with grace, and a pledge of future glory is given to us, alleluia, alleluia.', 'p. 1', 'sacrum.0')])
    ant += f('O quam suávis', [C('T', 'O quam suávis est, Dómine, Spíritus tuus! qui ut dulcédinem tuam in fílios demonstráres, pane suavíssimo de cælo præstito, esuriéntes reples bonis, fastidiosósque dívites dimíttis inánes.',
             'O how sweet, O Lord, is thy spirit! who, to show thy sweetness towards thy children, by the most sweet bread given from heaven fillest the hungry with good things, and sendest the scornful rich away empty.', 'p. 2', 'suavis.0')])
    ant += f('Homo quidam', [C('T', 'Homo quidam fecit cenam magnam, et misit servum suum hora cenæ dícere invitátis ut venírent, ⁎ Quia paráta sunt ómnia. ℣. Veníte, comédite panem meum, et bíbite vinum, quod míscui vobis. ⁎ Quia.',
             'A certain man made a great supper, and sent his servant at the hour of supper to say to them that were invited, that they should come, ⁎ For all things are ready. ℣. Come, eat my bread, and drink the wine which I have mingled for you. ⁎ For.', 'pp. 3–4', 'homo.0')])
    ant += f('Respéxit Elías', [C('T', 'Respéxit Elías ad caput suum subcinerícium panem: qui surgens comédit et bibit, ⁎ Et ambulávit in fortitúdine cibi illíus Usque ad montem Dei. ℣. Si quis manducáverit ex hoc pane, vivet in ætérnum. ⁎ Et.',
             'Elias looked, and behold at his head a hearth cake: and he arose, ate and drank, ⁎ And he walked in the strength of that food unto the mount of God. ℣. If any man eat of this bread, he shall live for ever. ⁎ And he walked.', 'pp. 4–5', 'elias.0')])
    ant += f('Unus panis', [C('T', 'Unus panis, et unum corpus multi sumus, ⁎ Omnes, qui de uno pane, et de uno cálice Participámus. ℣. Parásti in dulcédine tua páuperi Deus: qui habitáre facis unánimes in domo. ⁎ Omnes.',
             'We, being many, are one bread and one body, ⁎ All we who partake of the one bread and of the one chalice. ℣. In thy sweetness, O God, thou hast provided for the poor: thou who makest men of one mind to dwell in a house. ⁎ All we.', 'pp. 5–6', 'unus.0')])
    ant += f('For the Pope', [
             C('V', 'Orémus pro Pontífice nostro N.', 'Let us pray for our Pontiff N.', 'p. 10', 'papa.0'),
             C('A', 'Dóminus consérvet eum, et vivíficet eum, et beátum fáciat eum in terra, et non tradat eum in ánimam inimicórum ejus.', 'The Lord preserve him and give him life, and make him blessed upon the earth: and deliver him not up to the will of his enemies.', 'p. 10', 'papa.1'),
             C('V', 'Fiat manus tua super virum déxteræ tuæ.', 'Let thy hand be upon the man of thy right hand:', 'p. 10', 'fiat.0'), C('A', 'Et super fílium hóminis quem confirmásti tibi.', 'And upon the son of man whom thou hast confirmed for thyself.', 'p. 10', 'fiat.1'),
             C('O', 'Orémus.', 'Let us pray.', 'p. 10', 'or.0'),
             C('P', 'Deus, ómnium fidélium pastor et rector, fámulum tuum N., quem pastórem Ecclésiæ tuæ præésse voluísti, propítius réspice: da ei, quæsumus, verbo et exémplo, quibus præest, profícere; ut ad vitam, una cum grege sibi crédito, pervéniat sempitérnam: Per Christum Dóminum nostrum.',
               'O God, the shepherd and ruler of all the faithful, look mercifully upon thy servant N., whom thou hast willed to set over thy Church as its shepherd: grant him, we beseech thee, so to profit by word and example those over whom he is set, that together with the flock entrusted to him he may come to everlasting life: Through Christ our Lord.', 'p. 10', 'pro.0'),
             C('A', 'Amen.', 'Amen.', 'p. 10', 'amen.0'),
             C('T', 'Tu es Petrus, et super hanc petram ædificábo Ecclésiam meam.', 'Thou art Peter; and upon this rock I will build my church.', 'pp. 10–11', 'petrus.0')])
    # ---- the Tantum ergo
    T1 = ('Tantum ergo Sacraméntum Venerémur cérnui, Et antíquum documéntum Novo cedat rítui; Præstet fides suppleméntum Sénsuum deféctui.', 'Let us therefore, prostrate, Adore so great a sacrament; And let the Old Law Give way to the new rite. Let faith give its support To the defect of the senses.')
    T2 = ('Genitóri, Genitóque Laus et jubilátio, Salus, honor, virtus quoque, Sit et benedíctio; Procedénti ab utróque Compar sit laudátio. Amen.', 'To the Father and to the Son Be praise, glory, salvation, Honor and power And also benediction; And to Him proceeding from both Let there be equal praise. Amen.')
    TP = ('p. 11', 'pp. 11–12', 'p. 12', 'pp. 12–13', 'p. 13', 'p. 14')
    A = (321, 322); B = (322, 322)
    tan = [L('R', 'Interim cantetur a Choro *Tantum ergo*.', 'Meanwhile the choir sings *Tantum ergo*.', A, sh='The choir sings the *Tantum ergo*. Meanwhile the celebrant, kneeling, incenses the Blessed Sacrament again.')]
    for i in range(1, 7): tan += [C('T', T1[0], T1[1], TP[i - 1], 'tan%d.0' % i, note=ENP + '.', **{'if': 'tan=%d' % i}), C('T', T2[0], T2[1], TP[i - 1], 'tan%d.1' % i, **{'if': 'tan=%d' % i})]
    tan += [L('R', 'Tunc Celebrans Sacramentum incenset, ut supra, et dicta ultima Stropha, Cantores vel Acolythi subdant:', 'Then the celebrant incenses the Sacrament, as above, and when the last stanza has been said, the cantors or the acolytes add:', A, sh='After the last strophe the cantors or the acolytes sing:'),
            L('V', 'Panem de cælo præstitísti eis[[alle=yes|, allelúia]].', 'You did give them bread from heaven[[alle=yes|, alleluia]].', A), L('A', 'Omne delectaméntum in se habéntem[[alle=yes|, allelúia]].', 'Containing in itself all sweetness[[alle=yes|, alleluia]].', A),
            L('R', 'Tempore paschali et per totam Octavam Corporis Christi addatur *Allelúia*.', 'In Paschaltide and through the whole Octave of Corpus Christi, *Alleluia* is added.', A, sh=''),
            L('R', 'Celebrans stans, Diacono librum sustinente, ceteris Ministris hinc inde adhuc genuflexis, dicat Orationem:', 'The celebrant, standing, the deacon holding the book and the other ministers on either side still kneeling, says the prayer:', B, sh='The celebrant stands, the deacon holding the book; the other ministers still kneel. He sings:'),
            L('O', 'Orémus.', 'Let us pray.', B), L('P', 'Deus, qui nobis sub Sacraménto mirábili Passiónis tuæ memóriam reliquísti: tríbue, quæsumus, ita nos Córporis et Sánguinis tui sacra mystéria venerári † ut redemptiónis tuæ fructum in nobis júgiter sentiámus: Qui vivis et regnas per ómnia sæcula sæculórum.',
              'O God, who under a wonderful sacrament has left us a memorial of Your passion; grant us, we beseech You, so to venerate the sacred mysteries of Your body and blood, that we may ever feel within us the fruit of Your redemption: who live and reign for ever and ever.', B, note=ENP + '; its last words are written out here as the Latin of this book has them.'), am(B)]
    # ---- the blessing
    ben = [
     L('R', 'Dicta Oratione, Sacerdos Altare ascendat, et prius genuflectens accipiat (cum velo) Ostensorium, utraque manu ante faciem illud elevando, et ad populum conversus, efformet cum illo signum Crucis, semel tantum, et sic astantes benedicat, rursumque super Altare reponat, et iterum maneat genuflexus in gradu inferiori, donec Diaconus sacram Hostiam et sphæram recipiens, illam in tabernaculo reponat, et ostium claudat.',
       'When the prayer has been said, the priest goes up to the altar and, genuflecting first, takes the monstrance (with the veil), raising it with both hands before his face; and turned to the people he makes the sign of the cross with it, once only, and so blesses those present. He puts it back on the altar and again remains kneeling on the lowest step, until the deacon, taking the sacred Host and the lunette, puts it back in the tabernacle and shuts the door.', (322, 322),
       sh='The priest takes the long veil, goes up to the altar and genuflects. With the veil he takes the monstrance, raises it with both hands before his face, turns to the people and makes the sign of the cross with it, once only. Then he puts it back on the altar.')
     if a else
     L('R', 'Dicta Oratione, Sacerdos, reassumpto velo, cum Diacono Altare ascendat, et postquam simul genuflexerint, Sacerdos erectus de manu Diaconi accipiat (cum velo ut supra) Ostensorium, utraque manu ante faciem illud elevando, et ad populum conversus, efformet cum illo signum Crucis, Diacono et Subdiacono in ora suppedanii genuflectentibus inclinatisque pluvialis fimbrias sublevantibus. Quo facto per cornu Evangelii convertat se ad Altare, et Ostensorium Diacono tradat, qui stans erectus illud accipiat et rursum super Altare reponat. Deinde, facta ab utroque genuflexione, Celebrans, solus descendens, in gradu inferiori maneat genuflexus, donec Diaconos sacram Hostiam et sphæram recipiens, illam in tabernaculo reponat, et repetita genuflexione, ostium claudat et ad Celebrantis dexteram redit.',
       'When the prayer has been said, the priest takes the veil again and goes up to the altar with the deacon. After they have genuflected together the priest, standing, receives the monstrance (with the veil, as above) from the hand of the deacon, raises it with both hands before his face, and turned to the people makes the sign of the cross with it, while the deacon and subdeacon, kneeling on the edge of the footpace and bowing, hold up the edges of the cope. This done, he turns back to the altar by the Gospel side and gives the monstrance to the deacon, who, standing upright, receives it and puts it back on the altar. Then both genuflect, and the celebrant, going down alone, remains kneeling on the lowest step, until the deacon, taking the sacred Host and the lunette, puts it back in the tabernacle, genuflects again, shuts the door and returns to the celebrant’s right.', (322, [322, 323]), note='The book prints “Diaconos” for “Diaconus”.',
       sh='The priest takes the long veil and goes up to the altar with the deacon; both genuflect. Standing, he receives the monstrance from the deacon with the veil, raises it with both hands before his face, turns to the people and makes the sign of the cross with it. The deacon and subdeacon kneel on the edge of the footpace, bowing, and hold up the edges of the cope. He turns back by the Gospel side and gives the monstrance to the deacon, who puts it on the altar.')]
    if not a: ben += [L('R', 'Sacerdos posticam Ostensorii partem ad se volvit illudque dextera velo cooperta capit ad nodum, sinistra vero ad pedem, ac mox sustinens ad summum pectoris per dexteram suam vertit se ad populum, erga quem stans illud elevat usque ad oculos, et continuo infra pectus dimittit: mox iterum attollit usque ad superiorem pectoris partem, et exinde ad sinistrum humerum ducit (quin pedes dimoveat), ac reducit ad dexterum.',
       'The priest turns the back of the monstrance towards himself, and with his right hand covered by the veil takes it by the knob, and with his left by the foot; then, holding it at the height of the breast, he turns by his right to the people. Standing towards them he raises it to the eyes and at once lowers it below the breast; then he raises it again to the upper part of the breast, and from there carries it to the left shoulder (without moving his feet) and brings it back to the right.', (322, 322), fold='How the cross is made',
       sh='The back of the monstrance is towards the priest; his right hand, covered by the veil, holds it by the knob, his left by the foot. He turns to the people by his right, holding it at the height of the breast. He raises it to the eyes, lowers it below the breast, raises it again to the upper breast, carries it to the left shoulder, and brings it back to the right, without moving his feet.')]
    ben += [
     caer('1749', '517', 'In benedicendo populo cum SS. Sacramento Celebrans nihil dicere, et Cantores et musici nihil quoque canere interim debent ad præscriptum Ritualis Romani et Cæremonialis Episcoporum, non obstante quacumque contraria consuetudine (S. R. C. 9 Febr. 1762). — « An in Benedictione populo impertienda cum augustissimo Eucharistiæ Sacramento permitti possit cantus alicujus Versiculi vernacula lingua concepti, vel ante vel post ipsam Benedictionem? » — R. « Permitti post Benedictionem. » (9 Aug. 1839.)',
          'While blessing the people with the Most Blessed Sacrament the celebrant must say nothing, and the cantors and musicians must also sing nothing meanwhile, as the Roman Ritual and the Ceremonial of Bishops prescribe, notwithstanding any contrary custom (S.R.C., 9 Feb. 1762). — « In giving the blessing to the people with the most august Sacrament of the Eucharist, may the singing of a versicle composed in the vernacular be permitted, either before or after the blessing itself? » — Answer: « It is permitted after the blessing. » (9 Aug. 1839.)',
          'While he gives the blessing the priest says nothing, and nothing is sung. After the blessing something may be sung in the vernacular.'),
     dict(k='R', la='-', en='-', x='short', src='Processionarium %s' % ('1913, p. 322' if a else '1930, p. 323'),
          sh='The celebrant kneels on the lowest step' + ('' if a else ', after both have genuflected,') + ' until the deacon has put the Host back in the tabernacle and shut the door.')]
    # ---- after the blessing
    PS = [('Quóniam confirmáta est super nos misericórdia ejus: ⁎ et véritas Dómini manet in ætérnum.', 'For his mercy is confirmed upon us: ⁎ and the truth of the Lord remaineth for ever.'), ('Glória Patri, et Fílio, ⁎ et Spirítui Sancto.', 'Glory be to the Father, and to the Son, ⁎ and to the Holy Ghost.'),
          ('Sicut erat in princípio, et nunc, et semper, ⁎ et in sǽcula sæculórum. Amen.', 'As it was in the beginning, is now, and ever shall be, ⁎ world without end. Amen.')]
    PQ = lambda n, p: [C('T', 'Laudáte Dóminum omnes gentes: laudáte eum omnes pópuli.', 'O Praise the Lord, all ye nations: praise him, all ye people.', p, 'laud%d.0' % n, note='The book prints the notes of the first verse only; the others are sung in the same way.' if n == 5 else '')] + [C('T', x, y, p, ve=1) for x, y in PS]
    pos = PQ(5, 'p. 14') + f('Psalm 116, sixth tone', PQ(6, 'p. 15'))
    pos += f('Cor Jesu', [C('T', 'Cor Jesu sacratíssimum, miserére nobis.', 'Most sacred Heart of Jesus, have mercy on us.', 'p. 15', 'cor.0')])
    pos += f('Parce, Dómine', [C('T', 'Parce, Dómine, parce pópulo tuo: ne in ætérnum irascáris nobis.', 'Spare, O Lord, spare thy people: be not angry with us for ever.', 'p. 15', 'parce.0')])
    td = [l for q in habit.HABIT['editions']['1913']['parts'] for l in q['lines'] if l.get('fold') == 'Te Deum' and l.get('ve')]; assert len(td) == 29, len(td)   # "Hymnus pro gratiarum actione, ex Processionario O. P."
    pos += [dict({k: v for k, v in l.items() if k in ('k', 'la', 'en', 've')}, fold='Te Deum', src=CB + ', pp. 15–18', ref=1, g='td13.%d' % i) for i, l in enumerate(td)]
    pos += [L('R', 'Tunc Celebrans, cum suis Ministris, surgat; atque omnibus aliis (cereis exstinctis) recedentibus ab Altari, ultimus omnium procedat Celebrans cum Ministris, capite cooperto, ad Sacristiam, sacras vestes depositurus.', 'Then the celebrant rises with his ministers and, all the others (the candles put out) going away from the altar, the celebrant goes last of all with the ministers, his head covered, to the sacristy, to put off the sacred vestments.', (322, 323), sh='All leave the altar, the celebrant last with his ministers, his head covered, and go to the sacristy.')]
    return [dict(id='exp', la='', en='The exposition', lines=exp), dict(id='ant', la='Ante Benedictionem.', en='Chants before the blessing', lines=ant), dict(id='tan', la='Tantum ergo.', en='The Tantum ergo and the prayer', lines=tan),
            dict(id='ben', la='', en='The blessing', lines=ben), dict(id='pos', la='Post Benedictionem.', en='After the blessing', lines=pos)]
def ties(r):   # the versicle, its answer and the prayer, with or without Alleluia
    for e in r['editions'].values():
        for p in e['parts']:
            if p['id'] != 'tan': continue
            q = []
            for l in p['lines']:
                if '[[alle=yes|' in l['la']:
                    i = 0 if l['k'] == 'V' else 1
                    for al in ('no', 'yes'): z = lambda t: re.sub(r'\[\[alle=yes\|(.*?)\]\]', r'\1' if al == 'yes' else '', t); q.append(dict(l, la=z(l['la']), en=z(l['en']), g='benpanem%s.%d' % ('al' if al == 'yes' else '', i), **{'if': 'alle=' + al}))
                    continue
                if l['la'] == 'Orémus.': l['g'] = 'benor.0'
                elif l['la'] == 'Amen.': l['g'] = 'benamen.0'
                elif l['k'] == 'P': l['g'] = 'benqui.0'
                q.append(l)
            p['lines'] = q
RITE = dict(id='benediction', title=dict(la='De Expositione, Benedictione et Repositione SS. Sacramenti', en='Benediction of the Blessed Sacrament'), sub='', who={}, several=0, name=0,
            sw=[dict(id='tan', vals=[[str(i), ''] for i in range(1, 7)]), dict(id='alle', vals=[['no', ''], ['yes', '']])],
            editions={k: dict(label=receptions.ED[k][0], era=receptions.ED[k][1], book=receptions.ED[k][2], parts=rite(k == '1913')) for k in ('1913', '1930')})
ties(RITE)
def files():   # the Adóro te whole, for the Library
    t = 'name:Adóro te supplex, latens Déitas;\noffice-part:Hymnus;\nmode:5;\nbook:%s, pp. 6-7;\ntranscriber:Read from the pages for dominicanrite.com, 24 December 2026;\ncommentary:The book prints the notes with the first strophe; the others are sung to the same notes. The Amen is that of the fifth tone in the same book (p. 12);\n%%%%\n' % CB
    open(os.path.join(W, 'gabc/op-hyf-op-b09-adoro.gabc'), 'w', encoding='utf-8').write(t + ADORO[0] + ' ' + ' '.join('%d. %s' % (i, x.replace('(c3) ', '', 1)) for i, x in enumerate(ADORO[1:], 2)) + '\n')
