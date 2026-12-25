"""ferfix.py: what a reader settled on the page in the weekday lessons (feriae62.json, made by feriae.py). Run once after feriae.py; it may be run again."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'feriae62.json'); J = json.load(open(P, encoding='utf-8')); n = 0
def r(k, s, *pairs):   # words of a lesson
    global n
    for a, b in pairs:
        t = J[k][s][0][2]
        if a in t and (b not in t or a not in b): assert t.count(a) == 1, (k, s, a, t.count(a)); J[k][s][0][2] = t.replace(a, b); n += 1
        else: assert b in t, (k, s, a)
def cut(k, s, end):   # the lesson ends with these words
    t = J[k][s][0][2]; i = t.find(end); assert i > 0, (k, s, end); J[k][s][0][2] = t[:i + len(end)]
def cap(k, s, c): J[k][s][0][1] = 'Cap. ' + c if c else ''
def res(k, s, la, en, last, gl=False): J[k][s] = [la, en, last, gl]
r('E1-2', 'lec1', ('Et! ego,', 'Et ego,')); r('E1-7', 'lec1', ('De: quibus', 'De quibus'), ('tángere: Propter', 'tángere: propter')); r('E1-5', 'lec2', ('AD verecúndiam', 'Ad verecúndiam')); r('E1-5', 'lec3', ('neque: adúlteri', 'neque adúlteri'))
r('E1-6', 'lec1', ('expédiunt: Omnia', 'expédiunt. Omnia'), ('et hunc, et has', 'et hunc et has')); r('E1-6', 'lec2', ('enim inquit duo', 'enim (inquit) duo')); r('E1-7', 'lec2', ('discédere: Quod', 'discédere: quod'), ('virum: Sanctificátus', 'virum: sanctificátus'))
r('E2-2', 'lec2', ('Enim vos', 'Nolo enim vos'), ('transiérunt Et omnes', 'transiérunt et omnes'), ('mari: Et omnes eámdem', 'mari: et omnes eándem'), ('manducavérunt Et omnes eúmdem', 'manducavérunt et omnes eúndem'), ('bibérunt: bibébant', 'bibérunt: (bibébant'), ('Christus Sed', 'Christus) sed'))
cut('E2-2', 'lec3', 'tria míllia.')
r('E2-3', 'lec2', ('potéstis mense Dómini', 'potéstis mensæ Dómini'), ('dæmoniórum: Non potéstis cálicem', 'dæmoniórum: non potéstis cálicem')); cut('E2-4', 'lec1', 'decalvétur.')
r('E2-5', 'lec1', ('eúntes, Ideo', 'eúntes. Ideo')); r('E2-5', 'lec2', ('4álii', 'álii'), ('eúmdem Spíritum', 'eúndem Spíritum')); r('E2-5', 'lec3', ('síngulis. prout', 'síngulis prout'))
r('E2-6', 'lec1', ('Si: linguis', 'Si linguis')); r('E2-6', 'lec2', ('Csrites pátiens', 'Cáritas pátiens'), ('non smulátur', 'non æmulátur'), ('non quserit', 'non quærit'), ('propneu evacuabúntur', 'prophetíæ evacuabúntur'), ('sive inguæ', 'sive linguæ')); cut('E2-6', 'lec2', 'sciéntia destruétur.')
r('E2-7', 'lec2', ('univérsa Ecclésia', 'univérsa ecclésia'), ('ómnibus: Occúlta', 'ómnibus: occúlta'), ('interpretatiónem habet', 'interpretatiónem habet'))
r('LXX-4', 'lec2', ('comédit, Et apérti', 'comédit. Et apérti')); r('LXX-5', 'lec1', ('Et: ait', 'Et ait'), ('calcáneo eius, Mulíeri', 'calcáneo eius. Mulíeri')); r('LXX-5', 'lec3', ('Vocávit Adam nomen', 'Et vocávit Adam nomen')); cap('LXX-5', 'lec3', '3 et 4')
r('LXX-6', 'lec2', ('fratrem. suum', 'fratrem suum'), ('interfécit cum.', 'interfécit eum.')); r('LXX-6', 'lec3', ('Os suum', 'os suum')); r('LXX-7', 'lec1', ('Ecce éiicis', 'Ecce éicis'))
r('LXX-7', 'lec2', ('concépit et Henoch', 'concépit et péperit Henoch'), ('Porro. Henoch', 'Porro Henoch'), ('Lamech, Qui', 'Lamech, qui'), ('vocavítque, nomen', 'vocavítque nomen')); cut('LXX-7', 'lec2', 'nomen eius Seth.'); cap('LXX-7', 'lec2', '4 et 5')
r('LX-2', 'lec2', ('fontes abyssi', 'fontes abýssi')); r('LX-2', 'lec3', ('diéi illíus', 'diéi illíus')); r('LX-5', 'lec1', ('est ergo. Noë', 'est ergo Noë')); r('LX-5', 'lec3', ('tráditi sunt, Et omne', 'tráditi sunt. Et omne'))
r('LX-4', 'lec3', ('apériens Noe ', 'apériens Noë '), ('ad Noe, ', 'ad Noë, '))
r('LX-6', 'lec1', ('signum deris quod', 'signum fœ́deris quod'), ('signum deris inter', 'signum fœ́deris inter'), ('recordábor deris', 'recordábor fœ́deris')); r('LX-6', 'lec2', ('recordábor deris', 'recordábor fœ́deris'), ('Dixítque. Deus', 'Dixítque Deus'), ('signum deris', 'signum fœ́deris')); cut('LX-6', 'lec2', 'Cham et Iapheth.')
r('LX-7', 'lec1', ('sermónum eorúmdem', 'sermónum eorúndem')); r('LX-7', 'lec2', ('fílii Adam, Et dixit', 'fílii Adam, et dixit'))
r('L-2', 'lec2', ('Et adiuváre dignétur. Amen. Sed et Lot', 'Sed et Lot'), ('pastóres. gregum', 'pastóres gregum')); r('L-3', 'lec2', ('ipsum habébis herédem, Eduxítque cum foras', 'ipsum habébis herédem. Eduxítque eum foras'), ('dixit ei; Sic', 'dixit ei: Sic'))
cut('L-3', 'lec3', 'reverténtur huc.')
for q in ('LXX-3', 'LXX-6'): J[q]['res2'][0] = [x.replace('operarétur. et', 'operarétur et').replace('pósuit cum in', 'pósuit eum in') for x in J[q]['res2'][0]]
J['LXX-6']['res2'][0][0] = J['LXX-6']['res2'][0][0].replace('pósuit cum in', 'pósuit eum in'); J['LXX-5']['res3'][0][2] = J['LXX-5']['res3'][0][2].replace('et hebdomadæ erant', 'et erant'); J['LX-5']['res1'][0][1] = 'Et fecit ómnia quæcúmque præcépit ei Deus.'; J['L-3']['res2'][0][2] = J['L-3']['res2'][0][2].replace('Dóinine', 'Dómine'); J['LX-4']['res3'][0][1] = J['LX-4']['res3'][0][1].replace('Homo.', 'homo.')
VERSE = {('LXX-4', 'res2'): 'Chérubim collocávit Dóminus et flámmeum gládium atque versátilem, ad custodiéndam viam ligni vitæ, et ait.', ('LXX-5', 'res1'): 'Formávit ígitur Deus hóminem de limo terræ, et inspirávit in fáciem eius spiráculum vitæ.', ('LXX-5', 'res2'): 'Igitur perfécti sunt cæli et terra et omnis ornátus eórum.',
    ('LX-2', 'res1'): 'Noë autem invénit grátiam ante Dóminum Deum.', ('LX-5', 'res1'): 'Noë autem invénit grátiam ante Dóminum Deum.'}
for (k, s), v in VERSE.items(): J[k][s][0][2] = v
J['LX-4']['lec2'] = [['', '', 'Exspectátis autem ultra septem diébus áliis, rursum dimísit colúmbam ex arca. At illa venit ad eum ad vésperam, portans ramum olívæ viréntibus fóliis in ore suo. Intelléxit ergo Noë quod cessássent aquæ super terram. Exspectavítque nihilóminus septem álios dies: et emísit colúmbam, quæ non est revérsa ultra ad eum. Igitur sexcentésimo primo anno, primo mense, prima die mensis immínútæ sunt aquæ super terram.'.replace('immínútæ', 'imminútæ'), '']]
res('LX-4', 'res2', ['Ecce ego státuam pactum meum vobíscum et cum sémine vestro post vos:', 'Neque erit deínceps dilúvium díssipans terram.', 'Erit arcus meus in núbibus, et vidébo illum, et recordábor fœ́deris mei sempitérni.'], ['', '', ''], None)
res('LX-6', 'res3', ['Ponam arcum meum in núbibus cæli, dixit Dóminus ad Noë:', 'Et recordábor fœ́deris mei, quod pépigi tecum.', 'Cumque obdúxero núbibus cælum, apparébit arcus meus in núbibus.'], ['', '', ''], None, True)
res('E1-4', 'res3', ['Adiútor meus, tibi psallam, quia, Deus, suscéptor meus es,', 'Deus meus, misericórdia mea.', 'Eripe me de inimícis meis, Deus meus, et ab insurgéntibus in me líbera me.'], ['', '', ''], None, True)
for q in range(2, 8):   # the responsories of the week are the same in every week from the Epiphany to Septuagesima (p. 175)
    for s in ('res1', 'res2', 'res3'):
        if s in J['E1-%d' % q]: J['E2-%d' % q][s] = json.loads(json.dumps(J['E1-%d' % q][s]))
EN = {'Ascéndens ergo Deus ab Abraham, pluit ignem et sulphur super Sódomam:': 'God then going up from Abraham, rained fire and brimstone upon Sodom:', 'Abraham mane consúrgens stetit, et evérsas urbes a longe conspéxit.': 'Abraham, rising up in the morning, stood, and beheld from afar the cities overthrown.', 'Recordátus est Deus Abraham, et liberávit Lot de subversióne Sódomæ.': 'God remembered Abraham, and delivered Lot out of the destruction of Sodom.', 'Formávit ígitur Deus hóminem de limo terræ, et inspirávit in fáciem eius spiráculum vitæ.': 'The Lord God therefore formed man of the slime of the earth, and breathed into his face the breath of life.', 'Igitur perfécti sunt cæli et terra et omnis ornátus eórum.': 'So the heavens and the earth were finished, and all the furniture of them.',
    'Chérubim collocávit Dóminus et flámmeum gládium atque versátilem, ad custodiéndam viam ligni vitæ, et ait.': 'The Lord placed Cherubims, and a flaming sword, turning every way, to keep the way of the tree of life, and said.', 'Noë autem invénit grátiam ante Dóminum Deum.': 'But Noe found grace before the Lord God.',
    'Ecce ego státuam pactum meum vobíscum et cum sémine vestro post vos:': 'Behold I will establish my covenant with you, and with your seed after you:', 'Neque erit deínceps dilúvium díssipans terram.': 'Neither shall there be from henceforth a flood to waste the earth.',
    'Erit arcus meus in núbibus, et vidébo illum, et recordábor fœ́deris mei sempitérni.': 'My bow shall be in the clouds, and I shall see it, and shall remember my everlasting covenant.', 'Ponam arcum meum in núbibus cæli, dixit Dóminus ad Noë:': 'I will set my bow in the clouds of heaven, said the Lord to Noe:',
    'Et recordábor fœ́deris mei, quod pépigi tecum.': 'And I will remember my covenant, which I have made with thee.', 'Cumque obdúxero núbibus cælum, apparébit arcus meus in núbibus.': 'And when I shall cover the sky with clouds, my bow shall appear in the clouds.',
    'Clamor, inquit Dóminus, Sodomórum et Gomórrhæ venit ad me:': 'The cry, saith the Lord, of Sodom and Gomorrha is come unto me:', 'Descéndam, et vidébo utrum clamórem ópere compléverint.': 'I will go down and see whether they have done according to the cry.', 'Abraham stabat coram Deo, et ait: Absit a te, Dómine, ut perdas iustum cum ímpiis.': 'Abraham stood before God, and said: Far be it from thee, O Lord, to destroy the just with the wicked.',
    'Adiútor meus, tibi psallam, quia, Deus, suscéptor meus es,': 'Unto thee, O my helper, will I sing, for thou art God my defence:', 'Deus meus, misericórdia mea.': 'My God, my mercy.', 'Eripe me de inimícis meis, Deus meus, et ab insurgéntibus in me líbera me.': 'Deliver me from my enemies, O my God, and defend me from them that rise up against me.',
    'Et fecit ómnia quæcúmque præcépit ei Deus.': 'And he did all things whatsoever God commanded him.', 'Noë, vir iustus atque perféctus, cum Deo ambulávit:': 'Noe, a just and perfect man, walked with God:', 'Ab omni ópere quod patrárat.': 'From all his work which he had done.'}
J['LX-5']['res3'][2] = None; J['LXX-5']['res3'][2] = ['Ab omni ópere quod patrárat.', EN['Ab omni ópere quod patrárat.']]
for k in ('E1-3', 'E2-3'): J[k]['res3'][2] = None; J[k]['res3'][0] = ['Ego dixi: Dómine, miserére mei;', 'Sana ánimam meam, quia peccávi tibi.', 'Dómine, ne in ira tua árguas me, neque in furóre tuo corrípias me.']; J[k]['res3'][1][2] = 'O Lord, rebuke me not in thine anger, neither chasten me in thine hot displeasure.'
J['LX-2']['res3'] = json.loads(json.dumps(J['LX-5']['res3'])); J['LXX-7']['res2'] = json.loads(json.dumps(J['LXX-4']['res3'])); J['LXX-7']['res2'][3] = False
res('L-3', 'res3', ['Ascéndens ergo Deus ab Abraham, pluit ignem et sulphur super Sódomam:', 'Abraham mane consúrgens stetit, et evérsas urbes a longe conspéxit.', 'Recordátus est Deus Abraham, et liberávit Lot de subversióne Sódomæ.'], ['', '', ''], None, True)
for k, c in {'E1-4': '5', 'E1-7': '7', 'E2-3': '10', 'E2-4': '11', 'E2-6': '13', 'LX-3': '7', 'LX-5': '8', 'LX-7': '11', 'L-3': '15'}.items(): cap(k, 'lec1', c)   # CAPS
cap('E2-2', 'lec2', '10')
J.pop('LXX-2', None)   # not settled yet (25 January is always kept as a feast in the years made so far)
for k in J:
    for s in J[k]:
        if s.startswith('res'): J[k][s][0] = [re.sub(r'\s+', ' ', x).replace('fœderis', 'fœ́deris') for x in J[k][s][0]]; J[k][s][1] = [EN.get(x, y) if not y or x in EN else y for x, y in zip(J[k][s][0], J[k][s][1] or ['', '', ''])]
def ecut(k, s, end):   # the English ends with these words
    t = J[k][s][0][3]; i = t.find(end); assert i > 0, (k, s, end); J[k][s][0][3] = t[:i + len(end)]
ecut('E2-4', 'lec1', 'as if she were shaven.'); ecut('E2-6', 'lec2', 'knowledge shall be destroyed.'); ecut('L-3', 'lec3', 'shall return hither.'); ecut('LXX-7', 'lec2', 'his name Seth.')
for k, s, e in (('E1-6', 'lec3', 'Fly fornication. Every sin that a man doth, is without the body; but he that committeth fornication, sinneth against his own body. Or know you not, that your members are the temple of the Holy Ghost, who is in you, whom you have from God; and you are not your own? For you are bought with a great price. Glorify and bear God in your body.'),
    ('E2-2', 'lec3', 'Now these things were done in a figure of us, that we should not covet evil things as they also coveted. Neither become ye idolaters, as some of them, as it is written: The people sat down to eat and drink, and rose up to play. Neither let us commit fornication, as some of them committed fornication, and there fell in one day three and twenty thousand.'),
    ('LX-4', 'lec2', 'And having waited yet seven other days, he again sent forth the dove out of the ark. And she came to him in the evening, carrying a bough of an olive tree, with green leaves, in her mouth. Noe therefore understood that the waters were ceased upon the earth. And he stayed yet other seven days: and he sent forth the dove, which returned not any more unto him. Therefore in the six hundredth and first year, the first month, the first day of the month, the waters were lessened upon the earth.')): J[k][s][0][3] = e
json.dump(J, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True); print('settled', n)
