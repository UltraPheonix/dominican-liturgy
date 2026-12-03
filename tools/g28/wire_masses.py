"""Wire chants typeset from the Graduale O.P. 1928 scan into data/masses.js (helper of 2 Dec 2026, night).
Idempotent: python3 tools/g28/wire_masses.py   (do NOT use tools/g28/apply.py: it undoes later fixes in masses.js).
Each entry below sets the parts it names, adds the chant records, and sets/drops Mass keys; nothing else is touched.
The JSON round-trip of masses.js is byte-identical, so the diff shows only these changes."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = R + '/data/masses.js'

P262 = ('G28 p. 262 (djvu 142 left): "Quatuor Allelúia sequentia a toto Choro stante, (omisso neumate) cantantur, et non '
        'repetuntur nec ante nec post Versum. Post I. Lect. Allelúia, V. Emítte, pag. 249. Post II. Lect. Allelúia, V. Loquebántur, '
        'pag. 255. Post III. Lect. Allelúia, V. Factus est, pag. 257. Post IV. Lect. Allelúia, V. Veni, Sancte Spíritus, pag. 249. '
        'Post V. Lect. Allelúia, V. Benedíctus es, pag. 265, a duobus cantetur et solum post Versum repetatur (cum neumate) Post '
        'Epistolam cantatur sequens similiter." (typeset from the 1928 scan; Missale O.P. 1939, Sabbato IV Temp. Pentecostes)')

# chant id -> D.chants record
CHANTS = {
  'op-g28-pent0s-al1': {'p': 'al', 'i': 'Emitte Spiritum (omisso neumate)', 'pg': '249 (1928)', 'norep': True},
  'op-g28-pent0s-al2': {'p': 'al', 'i': 'Loquebantur (omisso neumate)', 'pg': '255 (1928)', 'norep': True},
  'op-g28-pent0s-al3': {'p': 'al', 'i': 'Factus est repente (omisso neumate)', 'pg': '257 (1928)', 'norep': True},
  'op-g28-pent0s-al4': {'p': 'al', 'i': 'Veni Sancte Spiritus (omisso neumate)', 'pg': '249 (1928)', 'norep': True},
  'op-g28-pent0s-al5': {'p': 'al', 'i': 'Benedictus es Domine', 'pg': '265-266 (1928)'},
  'op-g28-pent0s-al6': {'p': 'al', 'i': 'Laudate Dominum omnes Gentes', 'pg': '262 (1928)'},
  'op-g28-gaudeamus-dianae': {'p': 'in', 'i': 'Gaudeamus... sanctarum Virginum', 'pg': '51*-52* (1928)'},
  'op-g28-c44cor-in': {'p': 'in', 'i': 'Egredimini', 'pg': '363 (1928)'},
  'op-g28-c44cor-gr': {'p': 'gr', 'i': 'Dicite filiae Sion', 'pg': '364 (1928)'},
  'op-g28-c44cor-al': {'p': 'al', 'i': 'Discite a me', 'pg': '364-365 (1928)'},
  'op-g28-c44cor-tr': {'p': 'tr', 'i': 'Ego autem sum vermis', 'pg': '365-366 (1928)'},
  'op-g28-c44cor-alp1': {'p': 'al', 'i': 'Domine Deus meus clamavi', 'pg': '366-367 (1928)'},
  'op-g28-c44cor-alp2': {'p': 'al', 'i': 'Convertisti planctum', 'pg': '367 (1928)'},
  'op-g28-c44cor-of': {'p': 'of', 'i': 'Domine Deus in simplicitate', 'pg': '367-368 (1928)'},
  'op-g28-c44cor-co': {'p': 'co', 'i': 'Gustate et videte', 'pg': '368 (1928)'},
  'op-g28-gaudeamus-elisabeth': {'p': 'in', 'i': 'Gaudeamus... beatae Elisabeth', 'pg': '51*-52* (1928)'},
}

# chant id -> D.trans record (English), copied from the same chant's existing record, cut to the words this form sings
TRANS = {
  'op-g28-pent0s-al1': {'t': 'Alleluia. ℣. Thou shalt send forth thy spirit, and they shall be created: and thou shalt renew the face of the earth.', 'r': 'Ps. 103, 30', 's': 'douay'},
  'op-g28-pent0s-al2': {'t': 'Alleluia. ℣. The Apostles spoke in divers tongues the wonderful works of God.', 'r': 'Act. 2', 's': 'own'},
  'op-g28-pent0s-al3': {'t': 'Alleluia. ℣. Suddenly there came a sound from heaven, as of a mighty wind coming.', 'r': 'Act. 2, 2', 's': 'douay'},
  'op-g28-pent0s-al4': {'t': 'Alleluia. ℣. (The choir kneels as far as “Reple”, and sings the whole.) Come, Holy Spirit, fill the hearts of thy faithful, and kindle in them the fire of thy love.', 'r': '', 's': 'own'},
  'op-g28-pent0s-al5': {'t': 'Alleluia. ℣. Blessed art thou, O Lord the God of our fathers: and worthy to be praised for ever. Alleluia.', 'r': 'Dan. 3, 52', 's': 'dra'},
  'op-g28-pent0s-al6': {'t': 'Alleluia. ℣. O praise the Lord, all ye nations: and praise him, all ye people. Alleluia.', 'r': 'Ps. 116, 1', 's': 'own'},
  'op-g28-gaudeamus-dianae': {'t': 'Let us all rejoice in the Lord, celebrating a festival day in honour of the holy Virgins: at whose solemnity the Angels rejoice and together praise the Son of God. (P.T. Alleluia, alleluia.) ℣. My heart hath uttered a good word: I speak my works to the king.', 'r': 'Ps. 44, 2', 's': 'own'},
  'op-g28-c44cor-in': {'t': 'Go forth, ye daughters of Sion, and see king Solomon in the diadem, wherewith his mother crowned him in the day of his espousals, and in the day of the joy of his heart. (P.T. Alleluia, alleluia.) ℣. My heart hath uttered a good word: I speak my works to the king.', 'r': 'Cant. 3, 11; Ps. 44, 2', 's': 'douay'},
  'op-g28-c44cor-gr': {'t': 'Tell ye the daughters of Sion: Behold thy king cometh to thee, meek. ℣. He shall not be sad, nor troublesome: he shall not cry, neither shall his voice be heard abroad.', 'r': 'Matth. 21, 5; Isai. 42, 4. 2', 's': 'own'},
  'op-g28-c44cor-al': {'t': 'Alleluia. ℣. Learn of me, because I am meek, and humble of heart: and you shall find rest to your souls.', 'r': 'Matth. 11, 29', 's': 'douay'},
  'op-g28-c44cor-tr': {'t': 'But I am a worm, and no man: the reproach of men, and the outcast of the people. ℣. All they that saw me have laughed me to scorn: they have spoken with the lips, and wagged the head. ℣. I am poured out like water, and all my bones are scattered: my heart is become like wax melting in the midst of my bowels.', 'r': 'Ps. 21, 7-8. 15', 's': 'douay'},
  'op-g28-c44cor-alp1': {'t': 'Alleluia. ℣. O Lord my God, I have cried to thee, and thou hast healed me: thou hast brought forth my soul from hell.', 'r': 'Ps. 29, 3-4', 's': 'douay'},
  'op-g28-c44cor-alp2': {'t': 'Alleluia. ℣. Thou hast turned for me my mourning into joy: thou hast cut my sackcloth, and hast compassed me with gladness.', 'r': 'Ps. 29, 12', 's': 'douay'},
  'op-g28-c44cor-of': {'t': 'O Lord God, in the simplicity of my heart I have joyfully offered all these things: and I have seen with great joy thy people offer thee their offerings: O God of Israel, keep this will of their heart, alleluia.', 'r': '1 Par. 29, 17-18', 's': 'own'},
  'op-g28-c44cor-co': {'t': 'O taste, and see that the Lord is sweet: his mercy endureth for ever, alleluia.', 'r': 'Ps. 33, 9; Ps. 99, 5', 's': 'own'},
  'op-g28-raphael-gr': {'t': 'Praise ye the Lord from the heavens: praise ye him in the high places. ℣. Praise ye him, all his angels: praise ye him, all his hosts.', 'r': 'Ps. 148, 1-2', 's': 'douay'},
  'op-g28-gaudeamus-elisabeth': {'t': 'Let us all rejoice in the Lord, celebrating a festival day in honour of blessed Elizabeth: at whose solemnity the Angels rejoice and together praise the Son of God. ℣. My heart hath uttered a good word: I speak my works to the king.', 'r': 'Ps. 44, 2', 's': 'own'},
}

# Mass key -> {'parts': {p: [ids]}, 'drop': [parts], 'set': {key: value}, 'unset': [keys]}
MASSES = {
  # Ember Saturday of Pentecost: an Alleluia after each of the five lessons and after the Epistle (G28 p. 262; M39 the same,
  # with "Allelúia. V. Dan. 3 Benedíctus es ..." after Lesson V: the hymn Benedictus es (6986) there was wrong)
  'Pent0s': {'parts': {'al': ['op-g28-pent0s-al1', 'op-g28-pent0s-al2', 'op-g28-pent0s-al3', 'op-g28-pent0s-al4',
                              'op-g28-pent0s-al5', 'op-g28-pent0s-al6']},
             'drop': ['gr'], 'set': {'alEach': True}, 'unset': ['grAt'], 'src': P262},
  # BB. Diana, Cecilia and Amata: G28 p. 480 "Missa Gaudeamus ... cum hac differentia in Officio: sanctárum Vírginum de quarum"
  'S0609b': {'parts': {'in': ['op-g28-gaudeamus-dianae']},
             'src': 'G28 p. 480 (djvu 254 left), 9 June: "Missa Gaudeamus ut in Communi unius Virginis non Martyris, pag. 51*, cum hac '
                    'differentia in Officio: sanctárum Vírginum de quarum ..."; the segment as notated on p. 52* ("In Festo BB. Dianæ et Soc., '
                    'Virg."); typeset from the 1928 scan'},
  # St Elizabeth: G28 p. 601 "Missa Gaudeamus de Communi unius Sanctae Mulieris, pag. 59*" = p. 51* "cum differentia notata pag. 52*"
  'S1119': {'parts': {'in': ['op-g28-gaudeamus-elisabeth']},
            'src': 'G28 p. 601 (djvu 315 right), 19 Nov.: "Missa Gaudeamus de Communi unius Sanctae Mulieris, pag. 59*"; p. 59*: "Missa '
                   'Gaudeamus, ut in Festo Virg. non Mart., pag. 51* (cum differentia notata pag. 52*)"; p. 52* "In Festo nec Virg. nec Mart.: '
                   '* beátæ ... vel Elísabeth" (typeset from the 1928 scan). Missale O.P. 1939 (19 Nov.): "sub honóre beátæ Elísabeth"'},
  # Mass in time of pestilence: G28 p. 95* "Responsorium Misit Dóminus, pag. 49" (GregoBase G50 6504, the Gradual of p. 49)
  'C104s': {'parts': {'gr': [6504]},
            'src': 'G28 p. 95* (djvu 364 right), Pro vitanda mortalitate: "Responsorium Misit Dóminus, pag. 49" (G28 pp. 49-50 = G50 6504). '
                   'Its words end "de intéritu eórum"; the Missale O.P. 1939, p. 90*, prints "et erípuit eos de morte eórum"'},
  # Votive Mass of SS. Peter and Paul in Paschaltide: G28 p. 81* "... II. Allelúia, V. In die resurrectiónis, pag. 211. Offertorium
  # Repléti sumus, et Communio Ego sum vitis, ut in die 25 Aprilis" (G50 5632 = p. 211; G50 5938 = the Offertory of 25 April)
  'C63pp': {'season': {'pasch': {'al': [5348, 5632], 'of': [5938]}},
            'src': 'G28 p. 81* (djvu 357 right), De Sanctis Apostolis Petro et Paulo, Tempore Paschali: "II. Allelúia, V. In die '
                   'resurrectiónis, pag. 211. Offertorium Repléti sumus, et Communio Ego sum vitis, ut in die 25 Aprilis." Missale O.P. '
                   '1939, p. 64*',
            'set': {'note': 'Missale O.P. (1939), pp. 63*-64*: De SS. Petro et Paulo Apostolis, extra tempus Paschale (Officium Mihi autem, '
                            'R. Constitues eos, Alleluia Nimis honorati, Offertory In omnem terram, Communion Vos qui secuti estis: Graduale O.P. '
                            '1950, Commune Apostolorum pp. 1*-6*; infra Septuagesimam Tract Qui seminant, p. 23*) and tempore Paschali (Officium '
                            'Protexisti, p. 15*; Alleluia Nimis honorati and In die resurrectionis meae; Offertory Repleti sumus; Communion Ego sum '
                            'vitis; T. Ascens. Ascendens Christus): \'Oratio, cum reliquis omnibus, ut supra\'. Graduale O.P. (1928), p. 81*: '
                            '"II. Allelúia, V. In die resurrectiónis, pag. 211. Offertorium Repléti sumus, et Communio Ego sum vitis, ut in die 25 '
                            'Aprilis" (the Alleluia, G28 pp. 211-212, and the Offertory, G28 p. 452, checked note by note against the 1928 scan: '
                            'they agree with the Graduale O.P. 1950). Preface of the Apostles.'}},
  # Votive Mass of the Sacred Heart: all its chants are those of the feast, G28 pp. 363-368 (typeset from the 1928 scan,
  # 3 Dec 2026; not on GregoBase: G50 has the 1929 Mass). Missale O.P. 1939 pp. 44*-46*
  'C44cor': {'parts': {'in': ['op-g28-c44cor-in'], 'gr': ['op-g28-c44cor-gr'], 'al': ['op-g28-c44cor-al'],
                       'of': ['op-g28-c44cor-of'], 'co': ['op-g28-c44cor-co']},
             'season': {'lent': {'tr': ['op-g28-c44cor-tr']}, 'pasch': {'al': ['op-g28-c44cor-alp1', 'op-g28-c44cor-alp2']}},
             'src': 'Graduale O.P. (1928), pp. 363-368 (djvu 192 right - 195 left), Feria VI. post Oct. Corporis Christi, Sanctissimi '
                    'Cordis Jesu: Officium Egredímini (p. 363), Responsorium Dícite fíliæ Sion (p. 364), Allelúia V. Díscite a me (pp. '
                    '364-365); "In Missis votivis. Post Septuagesimam, omisso Allelúia, dicitur sequens Tractus" Ego autem sum vermis (pp. '
                    '365-366); "Tempore Paschali, omissis praecedentibus dicuntur Allelúia sequentia": V. Dómine Deus meus (pp. 366-367), '
                    'V. Convertísti planctum (p. 367); Offertorium Dómine Deus in simplicitáte (pp. 367-368), Communio Gustáte (p. 368). '
                    'Typeset from the 1928 scan for this site. Missale O.P. 1939, pp. 44*-46*',
             'set': {'note': 'Missale O.P. (1939), pp. 44*-46*: De SS. Corde Jesu. \'Ubi (positis ponendis ad mentem Decretorum S. R. C.) '
                             'cantatur aut etiam legitur Missa Votiva de SS. Corde Jesu, Feria sexta quae prima in unoquoque mense occurrit, '
                             'dicatur cum Gloria in excelsis Deo, Credo, unica Oratione ... et in fine Missae Evangelio In principio erat '
                             'Verbum. Coram Sanctissimo exposito omittatur Memoria de SS. Sacramento.\' The chants are those of the feast in '
                             'the Graduale O.P. (1928), pp. 363-368, with its Tract for the votive Mass after Septuagesima and its two '
                             'Alleluias for Paschaltide (typeset from the scan for this site). The Graduale prints no T. P. Alleluia after '
                             'the Introit antiphon (the Missal has one). Preface of the Nativity (from Septuagesima to the Vigil of '
                             'Pentecost that of the Cross).'}},
  # Votive Mass of the Angels (Joseph, 3 Dec 2026): the St Raphael Gradual (G28 pp. 589-590) and the Alleluia In conspectu
  # (G28 pp. 470-471 = G50 5176, checked note by note against the 1928 scan); the G28 has no votive Mass of the Angels
  'C61ang': {'parts': {'gr': ['op-g28-raphael-gr'], 'al': [5176]},
             'season': {'pasch': {'al': [5176, 6824]}},
             'src': 'Graduale O.P. (1928) has no votive Mass of the Angels; by Joseph\'s ruling (3 Dec 2026) the Gradual Laudáte Dóminum '
                    'de cælis of St Raphael (G28 pp. 589-590, djvu 308-309) and the Alleluia In conspéctu Angelórum of St Michael (G28 pp. '
                    '470-471, djvu 247; = G50 5176), whose texts are those of the Missal (p. 61*). The Graduale sings the Alleluia verse '
                    '"... psallam tibi, Dómine Deus meus"; the Missal prints "... psallam tibi: adorábo ad templum sanctum tuum, et '
                    'confitébor nómini tuo".',
             'set': {'note': 'Missale O.P. (1939), pp. 61*-62*: De Angelis. Officium Benedicite Dominum, Offertory Stetit Angelus, '
                             'Communion Benedicite omnes Angeli (the chants of St Michael, Graduale O.P. 1950, pp. 436-440). The Graduale has '
                             'no votive Mass of the Angels: the Gradual Laudate Dominum de caelis is sung to the St Raphael melody (G28 pp. '
                             '589-590) and the Alleluia In conspectu to that of St Michael (G28 p. 470), which sings the verse "... psallam '
                             'tibi, Domine Deus meus" (the Missal: "... adorabo ad templum sanctum tuum, et confitebor nomini tuo"). The Tract '
                             'Angelis suis (infra Septuagesimam) has no Dominican melody: the Missal\'s text. T. P. first Alleluia In '
                             'conspectu, second Alleluia Angelus Domini (p. 214), T. Ascens. Ascendit Deus (p. 240).'}},
}

s = open(F, encoding='utf8').read(); head, js = s.split('var DOMINICAN = ', 1); D = json.loads(js.rstrip().rstrip(';'))
# The audit fixes (tools/audit/fixes/*.json, applied by tools/audit/apply_fixes.py) ADD some of these Masses whole (C3.json:
# C61ang, C63pp, C44cor, S1208.vot). Their "new" values are the base this script edits: the chant items it replaces keep the
# Missal's text (vtext/vnote) as mtext/mnote (not displayed), and at the end every such "add" entry is set to the wired value,
# so apply_fixes --dry finds them done (0 conflicts) and nothing the audit added is lost.
import glob
FIXES = {ff: json.load(open(ff, encoding='utf8')) for ff in sorted(glob.glob(R + '/tools/audit/fixes/*.json'))}
def at(obj, path):
    for k in path: obj = obj[k] if isinstance(obj, dict) and k in obj or isinstance(obj, list) and isinstance(k, int) and k < len(obj) else None
    return obj
def base(path):
    # the audit's value at path (from an "add" entry for the Mass or a parent of path), else None
    for ff, E in FIXES.items():
        for e in E:
            if e.get('op') == 'add' and e['file'] == 'data/masses.js' and path[:len(e['path'])] == e['path']:
                v = at(e['new'], path[len(e['path']):])
                if v is not None: return v
    return None
def carry(rec, prevs):
    # keep the Missal's text of the item this chant replaces (same position), or the mtext already kept
    for pv in prevs:
        if not isinstance(pv, dict): continue
        if pv.get('vtext'): rec['mtext'] = pv['vtext']; rec['mnote'] = pv.get('vnote', ''); return rec
        if pv.get('mtext') and pv.get('id') == rec['id']: rec['mtext'] = pv['mtext']; rec['mnote'] = pv.get('mnote', ''); return rec
    return rec
def item(i, e):
    return {'id': i, 'm39': 'G28', 'v28': e['src']} if isinstance(i, str) else {'id': i, 'm39': 'G50', 'v50': e['src']}
for cid, rec in CHANTS.items():
    assert os.path.exists(R + '/gabc/' + cid + '.gabc'), cid
    D['chants'][cid] = rec
for cid, rec in TRANS.items(): D['trans'][cid] = rec
for k, e in MASSES.items():
    m = D['masses'][k]
    for p in e.get('drop', []):
        m['parts'].pop(p, None)
        if p in m.get('req', []): m['req'].remove(p)
    for p, ids in e.get('parts', {}).items():
        live = m['parts'].get(p, []); aud = base(['masses', k, 'parts', p]) or []
        m['parts'][p] = [carry(item(i, e), [x[n] for x in (live, aud) if n < len(x)]) for n, i in enumerate(ids)]
        if p not in m.setdefault('req', []): m['req'].append(p)
    for sk, sv in e.get('season', {}).items():
        for p, ids in sv.items():
            live = m.setdefault('season', {}).setdefault(sk, {}).get(p, []); aud = base(['masses', k, 'season', sk, p]) or []
            old = {x.get('id'): x for x in live if isinstance(x, dict)}
            m['season'][sk][p] = [old[i] if i in old and i is not None and not (n < len(aud) and isinstance(aud[n], dict) and aud[n].get('vtext') and 'mtext' not in old[i])
                                  else carry(item(i, e), [x[n] for x in (live, aud) if n < len(x)]) for n, i in enumerate(ids)]
    for key, v in e.get('set', {}).items(): m[key] = v
    for key in e.get('unset', []): m.pop(key, None)
    print(k, {p: [x['id'] for x in v] for p, v in m['parts'].items()})
open(F, 'w', encoding='utf8').write(head + 'var DOMINICAN = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
for ff, E in FIXES.items():
    ch = 0
    for e in E:
        if e.get('op') == 'add' and e['file'] == 'data/masses.js' and len(e['path']) >= 2 and e['path'][0] == 'masses' and e['path'][1] in MASSES:
            v = at(D, e['path'])
            if v is not None and v != e['new']:
                e['new'] = v; e['wired'] = 'chants wired by tools/g28/wire_masses.py (Graduale O.P. 1928 / GregoBase G50); kept equal to masses.js by it'; ch += 1
    if ch:
        open(ff, 'w', encoding='utf8').write(json.dumps(E, ensure_ascii=False, indent=1)); print('synced', os.path.basename(ff), ch)
