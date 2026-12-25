"""quad62.py: Lent and Passiontide, what the rubrics give for every day (pars prior pp. 246-326; Psalter pp. 569 ff.; Compline pp. 613-614). general(D, PS) -> slots; the pieces of the day stand over it (props62.json, hand62.py).
D.fe: days from Easter; -46 Ash Wednesday, -42 the first Sunday, -14 Passion Sunday, -7 Palm Sunday."""
H = lambda *s: [[x.replace(' / ', '<br> '), None] for x in s]
IAM = H('Iam, Christe, sol iustítiæ, / Mentis dehíscant ténebræ, / Virtútum ut lux rédeat, / Terris diem cum réparas.', 'Da tempus acceptábile, / Et pǽnitens cor tríbue: / Convértat ut benígnitas / Quos longa suffert píetas.', 'Quiddámque pæniténtiæ / Da ferre, quamvis grávium, / Maióre tuo múnere, / Quo démptio fit críminum.',
    'Dies venit, dies tua, / In qua reflórent ómnia: / Lætémur in hac, ad tuam / Per hanc redúcti grátiam.', 'Te rerum univérsitas, / Clemens, adóret, Trínitas: / Et nos, novi per véniam, / Novum canámus cánticum.')
SUMMI = H('Summi largítor prǽmii, / Spes qui es única mundi, / Preces inténde servórum / Ad te devóte clamántium.', 'Nostra te consciéntia / Grave offendísse monstrat: / Quam emúndes, supplicámus, / Ab ómnibus piáculis.', 'Si rénuis, quis tríbuet? / Indúlge, quia potens es: / Te corde rogáre mundo / Fac nos, precámur, Dómine.',
    'Ergo nunc accépta nostrum, / Qui sacrásti ieiúnium: / Quo mýstice paschália / Capiámus sacraménta.', 'Summa nobis hoc cónferat / In Deitáte Trínitas, / In qua gloriátur unus / Per cuncta sǽcula Deus.')
AUDI = H('Audi, benígne Cónditor, / Nostras preces cum flétibus / In hoc sacro ieiúnio / Fusas quadragenário.', 'Scrutátor alme córdium, / Infírma tu scis vírium: / Ad te revérsis éxhibe / Remissiónis grátiam.', 'Multum quidem peccávimus, / Sed parce confiténtibus: / Ad laudem tui nóminis / Confer medélam lánguidis.',
    'Sic corpus extra cónteri / Dona per abstinéntiam, / Ieiúnet ut mens sóbria / A labe prorsus críminum.', 'Præsta, beáta Trínitas, / Concéde, simplex Unitas, / Ut fructuósa sint tuis / Ieiuniórum múnera.')
PANGE = H('Pange, lingua, gloriósi / Prǽlium certáminis, / Et super Crucis trophǽum / Dic triúmphum nóbilem, / Quáliter Redémptor orbis / Immolátus vícerit.', 'De paréntis protoplásti / Fraude Factor cóndolens, / Quando pomi noxiális / Morsu in mortem córruit, / Ipse lignum tunc notávit, / Damna ligni ut sólveret.',
    'Hoc opus nostræ salútis / Ordo depopóscerat, / Multifórmis proditóris / Ars ut artem fálleret, / Et medélam ferret inde / Hostis unde lǽserat.', 'Quando venit ergo sacri / Plenitúdo témporis, / Missus est ab arce Patris / Natus, orbis Cónditor, / Ac de ventre virgináli / Caro factus pródiit.',
    'Vagit infans inter arcta / Cónditus præsépia: / Membra pannis involúta / Virgo mater álligat, / Et manus, pedésque et crura / Stricta cingit fáscia.', 'Glória et honor Deo / Usquequáque altíssimo, / Una Patri, Filióque, / Inclito Paráclito: / Cui laus est et potéstas / Per ætérna sǽcula.')
LUSTRIS = H('Lustris sex qui iam peráctis / Tempus implens córporis, / Se volénte natus ad hoc, / Passióni déditus, / Agnus in crucis levátur / Immolándus stípite.', 'Hic acétum, fel, arúndo, / Spina, clavi, láncea: / Mite corpus perforátur, / Sanguis, unda prófluit: / Terra, pontus, astra, mundus, / Quo lavántur flúmine!',
    'Crux fidélis, inter omnes / Arbor una nóbilis: / Nulla silva talem profert / Fronde, flore, gérmine: / Dulce lignum, dulces clavos, / Dulce pondus sústinet.', 'Flecte ramos, arbor alta, / Tensa laxa víscera, / Et rigor lentéscat ille, / Quem dedit natívitas, / Ut supérni membra Regis / Miti tendas stípite.',
    'Sola digna tu fuísti / Ferre sæcli prétium, / Atque portum præparáre / Nauta mundo náufrago: / Quem sacer cruor perúnxit / Fusus Agni córpore.', 'Glória et honor Deo / Usquequáque altíssimo, / Una Patri, Filióque, / Inclito Paráclito: / Cui laus est et potéstas / Per ætérna sǽcula.')
VEXILLA = H('Vexílla Regis pródeunt, / Fulget Crucis mystérium, / Quo carne carnis Cónditor / Suspénsus est patíbulo.', 'Quo vulnerátus ínsuper / Mucróne diro lánceæ, / Ut nos laváret crímine, / Manávit unda et sánguine.', 'Impléta sunt quæ cóncinit / David fidéli cármine / Dicens: In natiónibus / Regnávit a ligno Deus.',
    'Arbor decóra et fúlgida, / Ornáta Regis púrpura, / Elécta digno stípite / Tam sancta membra tángere.', 'Beáta, cuius bráchiis / Sæcli pepéndit prétium, / Statéra facta córporis, / Prædámque tulit tártari.', 'O Crux, ave, spes única, / Hoc Passiónis témpore / Auge piis iustítiam, / Reísque dona véniam.',
    'Te, summa, Deus, Trínitas, / Colláudet omnis spíritus: / Quos per Crucis mystérium / Salvas, rege per sǽcula.')
v = lambda a, b: [a, b, None, None]
lr = lambda a, b, c: [[[a, None], [b, None]], ['', c, '', None]]
ANG = v('Angelis suis Deus mandávit de te.', 'Ut custódiant te in ómnibus viis tuis.'); SCUTO = v('Scuto circúmdabit te véritas eius.', 'Non timébis a timóre noctúrno.')
DICET = v('Dicet Dómino: Suscéptor meus es tu.', 'Et refúgium meum, Deus meus.'); IPSE = v('Ipse liberávit me de láqueo venántium.', 'Et a verbo áspero.'); SCAP = v('Scápulis suis obumbrábit tibi.', 'Et sub pennis eius sperábis.')
ERIPE = v('Eripe me, Dómine, ab hómine malo.', 'A viro iníquo éripe me.'); INIM = v('Eripe me de inimícis meis, Deus meus.', 'Et ab insurgéntibus in me líbera me.')
ORE = v('De ore leónis líbera me, Dómine.', 'Et a córnibus unicórnium humilitátem meam.'); PERD = v('Ne perdas cum ímpiis, Deus, ánimam meam.', 'Et cum viris sánguinum vitam meam.')
L12 = {'T.lr': lr('Partícipem me fac, Deus, ómnium timéntium te', 'Et custodiéntium mandáta tua.', 'Aspice in me et miserére mei secúndum iudícium diligéntium nomen tuum.'), 'S.lr': lr('Ab omni via mala prohíbui pedes meos,', 'Ut custódiam mandáta tua, Dómine.', 'A iudíciis tuis non declinávi, quia tu legem posuísti mihi.'),
    'N.lr': lr('Sépties in die laudem dixi tibi, Dómine Deus meus:', 'Ne perdas me.', 'Errávi sicut ovis quæ períerat: requíre servum tuum, Dómine, quia mandáta tua non sum oblítus.')}
L34 = {'T.lr': lr('Bonum mihi, Dómine, quod humiliásti me:', 'Bonum mihi lex oris tui super míllia auri et argénti.', 'Manus tuæ fecérunt me et plasmavérunt me: da mihi intelléctum, ut discam mandáta tua.'), 'S.lr': lr('Servus tuus ego sum:', 'Da mihi intelléctum, Dómine.', 'Ut discam mandáta tua.'),
    'N.lr': lr('Declára super nos, Deus,', 'Tuam misericórdiam.', 'Declarátio sermónum tuórum dat intelléctum, Dómine.')}
INVF = {1: 'Veníte, * Exsultémus Dómino.', 2: 'Iubilémus Deo, * Salutári nostro.', 3: 'Deum magnum Dóminum, * Veníte, adorémus.', 4: 'Regem magnum Dóminum, * Veníte, adorémus.', 5: 'Dóminum Deum nostrum, * Veníte, adorémus.', 6: 'Pópulus Dómini, et oves páscuæ eius: * Veníte, adorémus.'}
INVD = {-42: 'Non sit vobis vanum mane súrgere ante lucem: * Quia promísit Dóminus corónam vigilántibus.', -35: 'Quóniam Deus magnus Dóminus, * Et Rex magnus super omnes deos.', -28: 'Plorémus coram Dómino Deo nostro, * Qui fecit nos.', -21: 'Pópulus Dómini, et oves páscuæ eius, * Veníte, adorémus Dóminum.', -14: 'Hódie, si vocem Dómini audiéritis, * Nolíte obduráre corda vestra.', -7: None}
def office(D, PS, ferial):
    """the Office of the Time (Sundays and weekdays) from the first Sunday of Lent to Wednesday of Holy Week"""
    S = {}; w = str(D.wd)
    if not -42 <= D.fe <= -4: return S
    pas = D.fe >= -14; k = 'pas' if pas else 'quad'
    i = INVD.get(D.fe) if D.wd == 0 else 'Adorémus Dóminum, * Qui nos redémit per crucem.' if pas else INVF[D.wd]
    if i: S['M.inv'] = [i, None]
    S['M.v1'] = PS['noct'][k][w]; S['L.v0'] = PS['ante'][k][w] if w in PS['ante'][k] else PS['ante'][k]['1']
    if pas: S.update({'M.hym': PANGE, 'L.hym': LUSTRIS, 'L.v': INIM, 'T.v': ORE, 'S.v': PERD, 'N.v': INIM})
    else: S.update({'M.hym': SUMMI, 'L.hym': IAM, 'L.v': SCUTO, 'T.v': DICET, 'S.v': IPSE, 'N.v': SCAP}); S.update(L12 if D.fe < -28 else L34)
    return S
def vespers(D):
    """Vespers of the Time: the first Vespers of a Sunday stand on the Saturday"""
    if D.fe == -43 or -42 <= D.fe <= -16: return {'V.hym': AUDI, 'V.v': ANG}
    if -15 <= D.fe <= -5: return {'V.hym': VEXILLA, 'V.v': ERIPE}
    return {}
