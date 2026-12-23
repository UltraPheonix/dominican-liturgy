#!/usr/bin/env python3
"""offices33.py: Vespers and Lauds of two feasts of the Order whose Office is younger than the Breviary of 1924, in the 1954 Office, from the Order's
own Antiphonary (Antiphonarium S.O.P. 1933): S. Albert the Great, 15 November (pp. 1032-1039, pdf 1039-1046), and S. Margaret of Hungary, 19 January
(the "Addenda in Antiphonario S.O.P." bound after it, pp. 1-10, pdf 1226-1235). Before this script S. Albert had the Common of a Confessor (the page of
1924 is that of a Blessed) and S. Margaret the order of 1962, which gives no I Vespers and other hymns at Lauds and Vespers. What the Antiphonary does not
print (chapters, collects, lessons) stays as it was; the collect of S. Albert is that of the Missal of the Order of 1939, the same day's Mass. The texts are
read on the page images (23 Dec 2026); the English is ours. Runs in tools/office/after.sh, before en_fix.py; it can be run again."""
import glob, hashlib, json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
S = lambda t: '\n\n'.join('<br> '.join(x.strip() for x in s.split('/')) for s in t.split('||'))      # strophes || lines /
AMEN = '\nAmen.'
ALB = {
 'ant1v': ('O Doctor óptime Prædicatórum decus, Germániæ splendor, Ecclésiæ sanctæ colúmna áurea, beáte Albérte, deprecáre pro nobis Fílium Dei.',
           'O most excellent Doctor, glory of the Preachers, splendour of Germany, golden pillar of holy Church, blessed Albert, entreat the Son of God for us.', 'p. 1032 (pdf 1039)'),
 'resp': ('<r>℟.</r> Visi sunt beátæ Mechtíldi Albértus et Thomas velut duo prænóbiles príncipes cæléstia penetráre: Angeli magni præcedébant eos, * Et sic pervenérunt Ante thronum Dei.\n'
          '<r>℣.</r> Verba quæ scrípserant, in vestiméntis eórum velut áureis lítteris inscrípta apparébant.\n<r>℟.</r> Et sic pervenérunt Ante thronum Dei.\n'
          '<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.\n<r>℟.</r> Ante thronum Dei.',
          '<r>℟.</r> Albert and Thomas were seen by blessed Mechtild entering the heavenly places like two most noble princes: great Angels went before them, * And so they came Before the throne of God.\n'
          '<r>℣.</r> The words which they had written were seen inscribed upon their garments as in letters of gold.\n<r>℟.</r> And so they came Before the throne of God.\n'
          '<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.\n<r>℟.</r> Before the throne of God.', 'pp. 1032-1033 (pdf 1039-1040)'),
 'hymn_v': (S('Eja festívis celebrétur hymnis/Nomen Albérti résonans ubíque:/Sanctus ac Doctor mérito vocátur/Magnus in orbe.||'
              'Digna Gusmáni sóboles refúlsit;/Asperam vixit sine labe vitam,/Ac Dei verbum dócuit poténtis/Arte loquélæ.||'
              'Rite, doctrínæ rádiis supérnæ,/Méntium densas ténebras fugávit,/Et gregem pastor pius ad salútis/Páscua duxit.||'
              'Panis et vini spécie laténtem/Extulit Christum rédamans, adórans:/Vírginem fervens cóluit Maríam/Pacis amátor.||'
              'Christe, Rex regum, tibi sit potéstas:/Sit decus, virtus, honor atque Patri,/Et Paracléto páriter resúltet/Glória in ævum.') + AMEN,
            S('Come, let the name of Albert, that resounds/on every side, be praised in festal hymns:/holy, and Doctor, he is rightly called/Great in the world.||'
              'A worthy son of Guzman, he shone forth;/he lived an austere life without a stain,/and taught the word of God with all the art/of mighty speech.||'
              'With the rays of heavenly doctrine duly/he put to flight the thick darkness of minds,/and, loving shepherd, led his flock to feed/in salvation\'s pastures.||'
              'Christ, hidden under the form of bread and wine,/he extolled, loving him in return, adoring:/with fervour he honoured the Virgin Mary,/a lover of peace.||'
              'O Christ, thou King of kings, thine be the power:/be glory, might and honour to the Father,/and to the Paraclete let equal praise/resound for ever.') + AMEN, 'pp. 1033-1035 (pdf 1040-1042)'),
 'v_v': ('<r>℣.</r> Ora pro nobis, beáte Albérte.\n<r>℟.</r> Ut digni efficiámur promissiónibus Christi.', '<r>℣.</r> Pray for us, blessed Albert.\n<r>℟.</r> That we may be made worthy of the promises of Christ.', 'p. 1035 (pdf 1042)'),
 'magn1': ('Albértus Dei præco ac miníster assíduus, Christi pacem ubíque firmávit.', 'Albert, the herald and unwearied minister of God, everywhere made firm the peace of Christ.', 'p. 1035 (pdf 1042)'),
 'laud': [('Pro denário vitæ ætérnæ, ad laborándum in vínea tua me, Dómine, primo mane conduxísti.', 'For the penny of eternal life thou didst hire me, O Lord, early in the morning, to labour in thy vineyard.', 'p. 1038 (pdf 1045); p. 1035: "1. Ant. Pro denário, ut in II Vesperis"'),
          ('Oratióne et devotióne magis quam stúdio hæc sacra sciéntia comparátur.', 'By prayer and devotion, more than by study, is this sacred science gained.', 'pp. 1035-1036 (pdf 1042-1043)'),
          ('Doce me, Dómine, radíces árboris meæ cælo et non terræ infígere: ne in fóliis verbórum, sed pótius in frúctibus bonórum óperum, fidélis cognóscar.', 'Teach me, O Lord, to fix the roots of my tree in heaven and not in the earth: that I may be known as faithful, not in leaves of words, but rather in fruits of good works.', 'p. 1036 (pdf 1043)'),
          ('Qui nos Fílii tui vivificásti morte, carne enútris ac sánguine, Deus a nobis benedicáris in sæcula.', 'O God, who hast given us life by the death of thy Son, and dost nourish us with his flesh and blood, be thou blessed by us for ever.', 'pp. 1036-1037 (pdf 1043-1044)'),
          ('Fac Dómine, ut sim prædicatiónis templum, domus oratiónis et laudis tuæ in perpétuum.', 'Grant, O Lord, that I may be a temple of preaching, a house of prayer and of thy praise for ever.', 'p. 1037 (pdf 1044)')],
 'hymn_l': (S('Noctis tenébras díssipans/Auróra solis núntia/Hortátur ut post cánticum/Sequámur Albérti vias.||Qui factus est apóstolus/Iter salútis prædicans,/Ut dormiéntes súrgerent,/Christi fruéntes lúmine.||'
              'Greges miníster sédulus/Deféndit a raptóribus,/Salvans, redúcens, álligans,/Vitæque fontes índicans.||Pacis sequéster ímpiger,/Albérte, cunctis géntibus/Pacis supérnæ múnera/Indesinénter ímpetra.||'
              'Deo Patri sit glória/Ejúsque soli Fílio/Cum Spíritu Paráclito/Nunc, et per omne sæculum.') + AMEN,
            S('The dawn, the herald of the sun,/scattering the darkness of the night,/bids us, now that the canticle is done,/to follow in the ways of Albert.||He was made an apostle,/preaching the way of salvation,/that those who slept might rise/and enjoy the light of Christ.||'
              'A diligent minister, he defended/the flocks from them that would seize them,/saving them, leading them back, binding them up,/and showing them the springs of life.||Untiring maker of peace,/O Albert, obtain unceasingly/for all the nations/the gifts of heavenly peace.||'
              'To God the Father be glory,/and to his only Son,/with the Spirit, the Paraclete,/now, and through every age.') + AMEN, 'p. 1037 (pdf 1044)'),
 'v_l': ('<r>℣.</r> Justus germinábit sicut lílium.\n<r>℟.</r> Et florébit in ætérnum ante Dóminum.', None, 'p. 1037 (pdf 1044)'),
 'bened': ('Austeritáte vitæ, oratiónis devotióne, amóre fraternitátis, doctrínæ effusióne, Albértus glorificávit Dóminum.', 'By austerity of life, by devotion in prayer, by brotherly love, by the outpouring of his doctrine, Albert glorified the Lord.', 'p. 1038 (pdf 1045)'),
 'magn2': ('Deus scientiárum, Dómine, te toto corde et ore, laudámus atque benedícimus, quia de pátribus nostris magnum suscitásti doctórem.', 'O Lord, God of all knowledge, with our whole heart and voice we praise and bless thee, for from among our fathers thou hast raised up a great doctor.', 'p. 1039 (pdf 1046)'),
 'coll': (('Exáudi, quæsumus Dómine, preces nostras, quas in beáti Albérti Confessóris tui atque Pontíficis solemnitáte deférimus: ut qui tibi digne méruit famulári, ejus intercedéntibus méritis, ab ómnibus nos absólvas peccátis.',
           'Deus, qui beátum Albértum, Pontíficem tuum atque Doctórem, in humána sapiéntia divínæ fídei subjiciénda magnum effecísti: da nobis, quæsumus, ita ejus magistérii inhærére vestígiis; ut luce perfécta fruámur in cælis.'),
          ('Hear, we beseech thee, O Lord, our prayers, which we offer on the solemnity of blessed Albert, thy Confessor and Bishop: that by the intercession of the merits of him who deserved to serve thee worthily, thou wouldst absolve us from all our sins.',
           'O God, who didst make blessed Albert, thy Bishop and Doctor, great in subjecting human wisdom to divine faith: grant us, we beseech thee, so to follow in the footsteps of his teaching, that we may enjoy perfect light in heaven.'),
          'Missale S.O.P. 1939, 15 Nov. (the collect of the Mass of the feast)'),
}
ORA = ('<r>℣.</r> Ora pro nobis, beáta Margaríta.\n<r>℟.</r> Ut digni efficiámur promissiónibus Christi.', '<r>℣.</r> Pray for us, blessed Margaret.\n<r>℟.</r> That we may be made worthy of the promises of Christ.')
MAR = {
 'ant1v': ('Lauda, pia mater Ecclésia, Dóminum Jesum Christum, almæ Vírginis Fílium, qui hódie decorávit sponsam suam coróna virginális excelléntiæ.',
           'Praise, O loving mother Church, the Lord Jesus Christ, the Son of the gracious Virgin, who on this day adorned his spouse with the crown of virginal excellence.', 'Addenda, p. 1 (pdf 1226)'),
 'resp': ('<r>℟.</r> Exístimo ómnia detriméntum esse propter eminéntem sciéntiam Jesu Christi Dómini mei, * Propter quem ómnia detriméntum feci, ut eum lucrifáciam.\n'
          '<r>℣.</r> Regna mundi et omnem ornátum sæculi contémpsi propter amórem Dómini mei Jesu Christi.\n<r>℟.</r> Propter quem ómnia detriméntum feci, ut eum lucrifáciam.\n'
          '<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.\n<r>℟.</r> Propter quem ómnia detriméntum feci, ut eum lucrifáciam.',
          '<r>℟.</r> I count all things to be but loss for the excellent knowledge of Jesus Christ my Lord: * For whom I have suffered the loss of all things, that I may gain him.\n'
          '<r>℣.</r> The kingdoms of the world and all the adornment of this age have I despised, for the love of my Lord Jesus Christ.\n<r>℟.</r> For whom I have suffered the loss of all things, that I may gain him.\n'
          '<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.\n<r>℟.</r> For whom I have suffered the loss of all things, that I may gain him.', 'Addenda, p. 2 (pdf 1227)'),
 'hymn_v': (S('Hac margaríta Pánnonis/Ornáta tellus géstiat,/Patrísque Guzman ádsonet/Lætánter ordo pláusibus.||Periclitánte pátria,/Sacris Deo recéssibus/Piaculáris hóstia/Dicánda, voto expóscitur.||'
              'Recépta claustris, ócculit/Ortum decúsque régium,/Et corpus insons hórridis/Flagris faméque mácerat.||Amóre Christi férvida,/Inhæret ipsi júgiter,/Ejúsque membris ímpigra/Servíre tendit lánguidis.||'
              'Laus et perénnis glória/Deo Patri cum Fílio,/Sancto simul Paráclito,/In sempitérna sæcula.') + AMEN,
            S('Adorned with this pearl let the Pannonian land exult, and let the Order of Father Guzman resound with glad applause.||When her country was in peril, a victim of atonement was asked by vow, to be given to God in his holy retreats.||'
              'Received into the cloister, she hid her birth and royal honour, and wore down her innocent body with harsh scourges and with hunger.||Burning with the love of Christ, she clung to him unceasingly, and strove untiring to serve his ailing members.||'
              'Praise and everlasting glory be to God the Father with the Son, and with the Holy Paraclete, for everlasting ages.') + AMEN, 'Addenda, pp. 3-4 (pdf 1228-1229)'),
 'v_v': ORA + ('Addenda, p. 4 (pdf 1229)',),
 'magn1': ('Beáta Margaríta, æmula angélicæ integritátis, illíus thálamo se devóvit, qui perpétuæ virginitátis est sponsus, sicut perpétuæ virginitátis est fílius.',
           'Blessed Margaret, who vied with the Angels in purity, vowed herself to the bridal chamber of him who is the spouse of everlasting virginity, even as he is the son of everlasting virginity.', 'Addenda, p. 4 (pdf 1229)'),
 'hymn_l': (S('Deo canámus débitum/Præcónium, qui vírginem/Ditávit hanc humíllimam/Donis supérnis áffatim.||Quam sæpe, Manna cælicum/Dum corde hiánte súscipit/Jesúmque amóre déperit,/Abrépta languet sénsibus!||'
              'Leváre curas sédula,/Mæstas sodáles érigit/Scrutáta cordis ábdita,/Morbísque diris éximit.||Mors ipsa nimbo glóriæ/Suffúndit ora vírginis,/Virtútis, afflat, índice,/Suavíssima fragrántia.||'
              'O Margaríta, pátriæ/Adésse perge cælitus,/Tuísque da cliéntulis/Portum salútis tángere.||Laus et perénnis glória/Deo Patri cum Fílio,/Sancto simul Paráclito,/In sempitérna sæcula.') + AMEN, 'EN:Vespera', 'Addenda, pp. 7-8 (pdf 1232-1233)'),
}
LAUDP = 'Addenda, pp. 5-10 (pdf 1230-1235)'
ANT = 'Antiphonarium S.O.P. 1933, '
WHY = ' — read on the page image, 23 Dec 2026'
def run():
    C = json.load(open(R + '/data/office/common.json', encoding='utf-8')); C = C.get('b', C); n = 0
    for f in sorted(glob.glob(R + '/data/office/20*/*.json')):
        d = f[-10:-5]
        if d not in ('01-18', '01-19', '11-14', '11-15'): continue
        raw = open(f, encoding='utf-8').read(); D = json.loads(raw); B = D['b']; K = D.setdefault('k', {}); T, V = D['t'][0], (D.get('tv') or D['t'])[0]
        g = lambda i: B.get(i) or C.get(i) or ''
        def put(row, la, en, page):
            a, b = hid(la), hid(en)
            old = K.get(row[0], '')
            if a != row[0] or b != row[1]: B[a] = la; B[b] = en; row[0], row[1] = a, b
            if page: K[a] = (page if page.startswith('Missale') else ANT + page) + WHY
            elif old and a not in K: K[a] = old
        rub = lambda l: bool(re.match(r'^(⟦|<n>.*</n>$|<h>(?!.</h>))', l)) or not l.strip()
        def body(row, la, en, page):                      # the text after the heading and its rubrics
            out = []
            for i, x in ((0, la), (1, en)):
                L = g(row[i]).split('\n'); j = 0
                while j < len(L) and rub(L[j]): j += 1
                out.append('\n'.join(L[:j] + [x]) if x is not None else g(row[i]))
            put(row, out[0], out[1], page)
        def ant(row, la, en, page):
            put(row, *[re.sub(r'(?m)^<r>Ant\.</r> .*$', lambda m: '<r>Ant.</r> ' + x, g(row[i])) for i, x in ((0, la), (1, en))], page)
        def head(h, w): return [r for r in D['h'][h] if g(r[0]).split('\n')[0] == '<h>%s</h>' % w]
        def vesp(P, first):
            h = D['h']['Vespera']; i = h.index(head('Vespera', 'Psalmi')[0]); j = h.index(head('Vespera', 'Capitulum')[0]); a = P['ant1v'] if first else P['laud'][0] if 'laud' in P else None
            if a:
                ant(h[i], *a)
                for r in h[i + 1:j]:
                    if '<r>Ant.</r>' in g(r[0]): ant(r, *a)
            if first: body(head('Vespera', 'Responsorium')[0], *P['resp'])
            q = head('Vespera', 'Hymnus')[0]; body(q, *P['hymn_v']); body(h[h.index(q) + 1], *P['v_v'])
            m = P['magn1'] if first else P.get('magn2')
            if m: ant(head('Vespera', 'Canticum: Magnificat')[0], *m)
        def lauds(P):
            h = D['h']['Laudes']
            if 'laud' in P:
                i = h.index(head('Laudes', 'Psalmi')[0])
                for k in range(5): ant(h[i + k], *P['laud'][k])
                ant(head('Laudes', 'Canticum: Benedictus')[0], *P['bened'])
                for H, k in (('Prima', 0), ('Tertia', 1), ('Sexta', 2), ('Nona', 4)):                     # "Ad Laudes et per Horas"
                    for r in D['h'][H]:
                        if '<r>Ant.</r>' in g(r[0]) and g(r[0]).split('\n')[0][:8] in ('<h>Psalm', '<r>Psalm', '<r>Ant.<', '⟦c⟧<n>A') and 'Memoria' not in g(r[0]): ant(r, *P['laud'][k])
            q = head('Laudes', 'Hymnus')[0]; la, en, p = P['hymn_l']
            if en.startswith('EN:'):
                src = [r for r in D['h']['Vespera'] + D['h']['Laudes'] if 'Deo canámus débitum' in g(r[0])]
                e = g(src[0][1]).split('\n'); j = 0
                while rub(e[j]): j += 1
                en = '\n'.join(e[j:])
            body(q, la, en, p)
            v = h[h.index(q) + 1]
            if 'v_l' in P and P['v_l'][1] is None: K[v[0]] = ANT + P['v_l'][2] + WHY
        if 'Albérti' not in raw and 'Margarít' not in raw: continue
        if d == '11-14' and 'Alberti Magni' in V: vesp(ALB, True)
        if d == '11-15' and 'Alberti Magni' in T:
            lauds(ALB)
            if 'Alberti Magni' in V: vesp(ALB, False)
        if d == '01-18' and 'ab Hungaria' in V: vesp(MAR, True)
        if d == '01-19' and 'ab Hungaria' in T:
            lauds(MAR)
            if 'ab Hungaria' in V: vesp(MAR, False)
            for h in D['h']:                                       # the pieces that stand in the Addenda, in its spelling
                for r in D['h'][h]:
                    t = g(r[0]); u = t.replace('cuius vita erat cum ipso abscóndita', 'cujus vita erat cum ipso abscóndita').replace('ánimæ iustórum, benedícite Dómino', 'ánimæ justórum, benedícite Dómino').replace('Próximæ eius afferéntur', 'Próximæ ejus afferéntur')
                    if u != t: put(r, u, g(r[1]), LAUDP if h != 'Matutinum' else None)
        for h in D['h']:
            for r in D['h'][h]:
                for i in (0, 1):
                    t = g(r[i]); a, b = ALB['coll'][i]
                    if a in t:
                        w = [g(r[0]), g(r[1])]; w[0] = w[0].replace(*ALB['coll'][0]); w[1] = w[1].replace(*ALB['coll'][1]); put(r, w[0], w[1], ALB['coll'][2]); break
        used = {i for h in D['h'] for r in D['h'][h] for i in r}
        for i in [i for i in B if i not in used]: del B[i]
        for i in [i for i in K if i not in used]: del K[i]
        new = json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else '')
        if new != raw: open(f, 'w', encoding='utf-8').write(new); n += 1
    print('offices33: %d days changed' % n)
run()
