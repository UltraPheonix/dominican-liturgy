#!/usr/bin/env python3
"""M1: the four Masses the site lacked, as "op":"add" fix entries (tools/audit/fixes/M1.json). Every Latin text seen on the
M39 scan (crops in /tmp/M1); English from the St Dominic Missal 1959 where it prints the same Latin (pdf pages given), else
the 1959 wording adapted or an AI translation (labelled). State = /tmp/E1/stateZ (all fixes files applied in memory)."""
import json, sys, copy
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/audit/scripts/E1')
from e1 import assemble
ST = '/tmp/E1/stateZ/'; F = '/home/claude/dominican-liturgy/tools/audit/fixes/M1.json'
O = json.load(open(ST + 'orations.json')); R = json.load(open(ST + 'readings33.json')); MS = json.load(open(ST + 'masses.json'))
LC = 'Per Dóminum nostrum Iesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.'
E = []
def add(fn, path, new, src, why, old=None, op='add'):
    e = {'file': fn, 'path': path, 'old': old, 'new': new, 'src': src, 'why': why}
    if op: e['op'] = op
    E.append(e)
def pr(la_body, mark, en_dm):
    la = la_body + mark + ' ' + LC
    en, fl = assemble(en_dm, la); assert not fl, (fl, en_dm)
    return [la, en]

# ---------------------------------------------------------------- 1. Missa in Anniversario Defunctorum (pp. 116*-118*, pdf 426-427)
A1 = {'src': 'Missale O.P. (1939), pp. 116*-118* (In Anniversario Defunctorum, pro uno, vel una tantum); English: St Dominic Missal 1959, pdf pp. 1320-1322',
 'or': pr('Deus indulgentiárum Dómine, da ánimæ fámuli tui vel (fámulæ tuæ), cuius anniversárium depositiónis diem commemorámus; refrigérii sedem, quiétis beatitúdinem, et lúminis claritátem', ':',
          'O God, the Lord of mercies, grant to the soul of Your servant (or Your handmaiden) N. whose anniversary we are keeping, a place of refreshment, the happiness of rest and the brightness of Your light: through our Lord.'),
 'se': pr('Propitiáre Dómine supplicatiónibus nostris pro ánima fámuli tui vel (fámulæ tuæ), cuius hódie ánnua dies ágitur, pro qua tibi offérimus sacrifícium laudis: ut eam Sanctórum tuórum consórtio sociáre dignéris', '.',
          'Listen favorably, O Lord, to our humble prayers for the soul of Your servant (or handmaiden) whose anniversary is this day commemorated, and for whom we offer up to You this sacrifice of praise; that You may be pleased to grant to it fellowship with Your saints: through our Lord.'),
 'pc': pr('Præsta, quǽsumus Dómine, ut ánima fámuli tui vel (fámulæ tuæ), cuius anniversárium depositiónis diem commemorámus; his purgáta sacrifíciis, indulgéntiam páriter, et réquiem cápiat sempitérnam', ':',
          'Grant, we beseech You, O Lord, that purified by this sacrifice, the soul of Your servant (or Your handmaiden) whose anniversary we keep, may obtain pardon and everlasting rest: through our Lord.'),
 'en_src': {'or': 'dm', 'se': 'dm', 'pc': 'dm'}}
A2 = copy.deepcopy(O['S1113']); A2['src'] = 'Missale O.P. (1939), pp. 116*-118* (In Anniversario Defunctorum, pro pluribus; = 13 Nov., S1113); English as S1113'
ANN_EN = ("In those days: The most valiant man Judas, making a gathering, sent twelve thousand drachms of silver to Jerusalem for sacrifice to be offered for the sins of the dead, "
          "thinking well and religiously concerning the resurrection, (For if he had not hoped that they that were slain should rise again, it would have seemed superfluous and vain to pray for the dead,) "
          "And because he considered that they who had fallen asleep with godliness, had great grace laid up for them. It is therefore a holy and wholesome thought to pray for the dead, that they may be loosed from sins.")
RA = copy.deepcopy(R['S1113']); RA[0]['en'] = ANN_EN; RA[0]['en_src'] = 'ai'
NOTE_A = ("Missale O.P. (1939), pp. 116*-118*: In Anniversario Defunctorum. %s The Sequence Dies irae (p. 115*) is said at sung and conventual Masses; at others it is at the priest's choice.")
MA1 = {'title': 'Missa pro Defunctis in Anniversario', 'en': 'Mass for the Dead on the Anniversary (for one)', 'page': '116*-118*', 'conf': 'missal',
       'note': NOTE_A % "Pro uno, vel una tantum: Responsorium Si ambulem and Tract Sicut cervus, with the prayers for one; for several see the next Mass (C114a2).",
       'parts': {'in': [{'id': 6527}], 'gr': [{'id': 6258}], 'tr': [{'id': 7107}], 'se': [{'id': 6704}], 'of': [{'id': 6575}], 'co': [{'id': 6519}]},
       'extras': [6001, 6367], 'introit': 'Requiem (Officium)', 'req': ['in', 'gr', 'tr', 'se', 'of', 'co'], 'jgabc': 'defunctorum',
       'readings': [{'type': 'Lesson', 'ref': 'Machabæorum 2 12: 43-46', 'm39': True}, {'type': 'Gospel', 'ref': 'Joannes 6: 37-40', 'm39': True}]}
MA2 = copy.deepcopy(MA1); MA2.update({'title': 'Missa pro Defunctis in Anniversario (pro pluribus)', 'en': 'Mass for the Dead on the Anniversary (for several)',
       'note': NOTE_A % "Si celebratur pro pluribus: Responsorium Requiem with V. Animae eorum and Tract Absolve, with the prayers for several (as 13 Nov., S1113).",
       'parts': {'in': [{'id': 6527}], 'gr': [{'id': 6001}], 'tr': [{'id': 6367}], 'se': [{'id': 6704}], 'of': [{'id': 6575}], 'co': [{'id': 6519}]}, 'extras': [6258, 7107]})
for k, m, o, why in (('C114a', MA1, A1, 'pro uno'), ('C114a2', MA2, A2, 'pro pluribus')):
    s = 'M39 pp. 116*-118* (pdf 426-427)'
    add('data/masses.js', ['masses', k], m, s, f"Missa in Anniversario Defunctorum ({why}), as the Missal prints it (chants by its cues: {'Si ambulem, Sicut cervus' if why == 'pro uno' else 'Requiem with Animae eorum, Absolve'}; Dies irae p. 115*)")
    add('data/orations.js', [k], o, s, f"the prayers {why} as printed (seen on the scan); English St Dominic Missal 1959" + ('' if why == 'pro uno' else ' (as S1113)'))
    add('data/readings33.js', [k], copy.deepcopy(RA), 'M39 p. 117* (pdf 426)', "Lesson 2 Macc. 12 and Gospel Joan. 6 as printed (= S1113's text, diffed with the page); Lesson English: Douay with the Missal's 'Vir fortíssimus Judas' (AI translation)")
add('data/readings33.js', ['S1113', 0, 'en'], ANN_EN, 'M39 p. 117* (pdf 426)', "English given the Missal's opening 'Vir fortíssimus Judas, facta collatióne' (Douay 'And making a gathering, he sent')", old=R['S1113'][0]['en'], op=None)
add('data/readings33.js', ['S1113', 0, 'en_src'], 'ai', 'M39 p. 117* (pdf 426)', 'label: AI translation (the Missal adds the name to the Vulgate)')

# ---------------------------------------------------------------- 2. Commune festorum B. Mariae Virg. (p. 1*, pdf 368)
OB = copy.deepcopy(O['S0805']); OB['src'] = 'Missale O.P. (1939), p. 1* (In festis B. Mariæ Virginis); orations as S0805/S0924 (checked on p. 1*); English after the St Dominic Missal (1959)'
RB = [copy.deepcopy(R['S0805'][0]), copy.deepcopy(R['S1121'][1])]
RB[1]['en'] = RB[1]['en'].replace(' (AI translation)', ''); RB[1]['en_src'] = 'ai'
MB = {'title': 'Commune festorum B. Mariæ Virg.', 'en': 'Common of Feasts of the Blessed Virgin Mary', 'page': '1*', 'conf': 'missal',
      'note': "Missale O.P. (1939), p. 1*: In festis B. Mariæ Virginis. Introit Gaudeamus 'sub honore beatae Mariae Virginis': the Missal's text (no Dominican book prints the melody with this name). Gradual, Alleluia Solemnitas, Offertory Felix namque and Communion Beata viscera as the Graduale O.P. (1950) gives them for the Masses of Our Lady from this Common (pp. 53*, 566-569; as S0805, S0924).",
      'parts': copy.deepcopy(MS['masses']['S0924']['parts']), 'extras': [], 'introit': 'Gaudeamus... beatae Mariae Virginis',
      'readings': [{'type': 'Lesson', 'ref': 'Ecclesiasticus 24: 14-16', 'm39': True}, {'type': 'Gospel', 'ref': 'Lucas 11: 27-28', 'm39': True}],
      'req': ['in', 'gr', 'al', 'of', 'co'], 'jgabc': None, 'pref': 'B. Maria Virgine'}
add('data/masses.js', ['masses', 'C1bvm'], MB, 'M39 p. 1* (pdf 368)', 'Commune festorum B. Mariae Virginis as printed (seen on the scan; = the Masses that use it, S0805/S0924/S1121, audited on p. 1*)')
add('data/orations.js', ['C1bvm'], OB, 'M39 p. 1* (pdf 368)', 'Collect, Secret, Postcommunion of p. 1* (= S0805, audited on the scan)')
add('data/readings33.js', ['C1bvm'], RB, 'M39 p. 1* (pdf 368)', "Lesson Eccli. 24 'Ab inítio' and Gospel Luc. 11: 27-28 as printed (= S0805/S1121, diffed with the page); Gospel English AI ('Loquente Jesu ad turbas')")

# ---------------------------------------------------------------- 3. Commune unius Martyris non Virginis (pp. 33*-34*, pdf 384-385)
O33 = {'src': 'Missale O.P. (1939), pp. 33*-34* (In festo unius Martyris non Virginis); English: St Dominic Missal 1959 (Collect, pdf p. 752); Secret and Postcommunion its wording for a virgin martyr adapted (AI)',
 'or': pr('Deus, qui inter cétera poténtiæ tuæ mirácula, étiam in sexu frágili victóriam martýrii contulísti: concéde propítius, ut qui beátæ N. Mártyris tuæ natalítia cólimus; per eius ad te exémpla gradiámur', ':',
          'O God, who among other marvels of Your power, have given even to the weaker sex the victory of martyrdom: mercifully grant, that we who keep the feast of blessed N., Your martyr, may through her example draw nearer to You: through our Lord.'),
 'se': pr('Súscipe, Dómine, múnera, quæ in beátæ N. Mártyris tuæ solemnitáte deférimus: cuius nos confídimus patrocínio liberári', '.',
          'Receive, O Lord, the gifts which we offer on this the feast day of blessed N., Your martyr, in whose patronage we place our hopes of deliverance: through our Lord.'),
 'pc': pr('Auxiliéntur nobis, Dómine, sumpta mystéria; et intercedénte beáta N. Mártyre tua, sempitérna fáciant protectióne gaudére', ':',
          'May the mysteries received, O Lord, be a help to us; and may they, through the pleading of blessed N., Your martyr, make us rejoice in unfailing protection: through our Lord.'),
 'en_src': {'or': 'dm', 'se': 'ai', 'pc': 'ai'}}
L33 = copy.deepcopy(R['C48s'][0]); L33['la'] = L33['la'].replace('Confitébor tibi Dómine rex', 'Confitébor tibi, Dómine rex'); assert 'tibi, Dómine rex' in L33['la']
L33['en'] = R['S0809v'][0]['en']; L33['en_src'] = 'ai'
G33 = copy.deepcopy(R['C55s'][1]); G33['la'] = G33['la'].replace('nova et vétera', 'nova, et vétera'); assert 'nova, et vétera' in G33['la']
M33 = {'title': 'Commune unius Martyris non Virginis', 'en': 'Common of a Martyr not a Virgin', 'page': '33*', 'conf': 'missal',
       'note': 'Missale O.P. (1939), pp. 33*-34*. Chants from the Graduale O.P. (1950): Officium Me exspectaverunt (48*), Responsorium Dilexisti (56*), Alleluia Specie tua (58*), Offertorium Diffusa est (57*), Communio Principes (59*); infra Septuag. Tractus Qui seminant (23*); Temp. Pasch. second Alleluia Surrexit Dominus et occurrens (205), Temp. Ascens. Ascendens Christus (240).',
       'parts': {'in': [{'id': 5273}], 'gr': [{'id': 'op-g50-dilexisti-gr'}], 'al': [{'id': 5114}], 'of': [{'id': 5009}], 'co': [{'id': 5442}]},
       'extras': [], 'introit': 'Me exspectaverunt',
       'readings': [{'type': 'Lesson', 'ref': 'Ecclesiasticus 51: 1-8, 12', 'm39': True}, {'type': 'Gospel', 'ref': 'Matthæus 13: 44-52', 'm39': True}],
       'req': ['in', 'gr', 'al', 'of', 'co'], 'jgabc': None,
       'season': {'lent': {'tr': [{'id': 4978}]}, 'pasch': {'al': [{'id': 5114}, {'id': 5130}]}, 'asc': {'al': [{'id': 5114}, {'id': 5526}]}}}
add('data/masses.js', ['masses', 'C33s'], M33, 'M39 pp. 33*-34* (pdf 384-385)', 'Commune unius Martyris non Virginis as printed (seen on the scan); chants: the Graduale O.P. 1950 pieces of these texts')
add('data/orations.js', ['C33s'], O33, 'M39 pp. 33*-34* (pdf 384-385)', 'orations as printed (seen on the scan)')
add('data/readings33.js', ['C33s'], [L33, G33], 'M39 pp. 33*-34* (pdf 384-385)',
    "Lesson Eccli. 51 (= C48s, p. 29*, but here 'CONFITEBOR tibi, Dómine rex') and Gospel Matth. 13: 44-52 (= C55s, p. 32*, but here 'nova, et vétera'), seen on the scan; Lesson English as S0809v (no 'A prayer of Jesus the son of Sirach', ends 'O Lord our God' as the Latin; AI)")

# ---------------------------------------------------------------- 4. Commune unius Mulieris nec Virg. nec Mart. (pp. 36*-38*, pdf 386-387)
O36 = {'src': 'Missale O.P. (1939), pp. 36*-38* (In festo unius S. Mulieris nec Virg. nec Mart.); English: St Dominic Missal 1959, pdf pp. 756-759 (Common No. 22)',
 'or': pr('Tuórum corda fidélium Deus miserátor illústra: et beátæ N. précibus gloriósis, fac nos próspera mundi despícere; et cælésti semper consolatióne gaudére', ':',
          'Enlighten the hearts of Your faithful, O God of mercy; and by the glorious pleadings of blessed N., make us scorn the good things of earth, and ever rejoice in heavenly consolation: through our Lord.'),
 'se': pr('Múnera, Dómine, nostræ devotiónis offérimus: ut tibi grata, et nobis salutária, beátæ N. pia supplicatióne reddántur', '.',
          'We offer to You, O Lord, the gifts of our devotion, that they may be made pleasing to You and helpful to us by the holy pleading of blessed N.: through our Lord.'),
 'pc': pr('Quǽsumus omnípotens Deus: ut quos salutáribus dignátus es erudíre mystériis; beátæ N. intercessióne gloriósa, cæléstibus refícias aliméntis', ':',
          'We beseech You, O almighty God, that You would, through the intercession of blessed N., refresh with heavenly foods those whom You have deigned to teach by these sacred mysteries: through, etc.'),
 'en_src': {'or': 'dm', 'se': 'dm', 'pc': 'dm'}}
M36 = {'title': 'Commune unius Mulieris nec Virginis nec Martyris', 'en': 'Common of a Holy Woman not a Virgin nor a Martyr', 'page': '36*', 'conf': 'missal',
       'note': 'Missale O.P. (1939), pp. 36*-38*. Chants from the Graduale O.P. (1950): Officium Gaudeamus ... beatae N. (51*), Responsorium Propter veritatem (53*), Alleluia Veni electa mea (54*), Offertorium Filiae regum (54*), Communio Diffusa est (55*); infra Septuag. Tractus Veni sponsa Christi (59*); Temp. Pasch. second Alleluia Surrexit Dominus et occurrens (205), Temp. Ascens. Ascendens Christus (240).',
       'parts': {'in': [{'id': 4291}], 'gr': [{'id': 6293}], 'al': [{'id': 5685}], 'of': [{'id': 5801}], 'co': [{'id': 6238}]},
       'extras': [], 'introit': 'Gaudeamus... beatae N.',
       'readings': [{'type': 'Lesson', 'ref': 'Proverbia 31: 10-31', 'm39': True}, {'type': 'Gospel', 'ref': 'Matthæus 13: 44-52', 'm39': True}],
       'req': ['in', 'gr', 'al', 'of', 'co'], 'jgabc': 'mass_holy_woman_not_martyr',
       'season': {'lent': {'tr': [{'id': 6032}]}, 'pasch': {'al': [{'id': 5685}, {'id': 5130}]}, 'asc': {'al': [{'id': 5685}, {'id': 5526}]}}}
add('data/masses.js', ['masses', 'C36s'], M36, 'M39 pp. 36*-38* (pdf 386-387)', 'Commune unius Mulieris nec Virginis nec Martyris as printed (seen on the scan); chants: the Graduale O.P. 1950 pieces of these texts')
add('data/orations.js', ['C36s'], O36, 'M39 pp. 36*-38* (pdf 386-387)', 'orations as printed (seen on the scan)')
add('data/readings33.js', ['C36s'], copy.deepcopy(R['S0103b']), 'M39 pp. 36*-38* (pdf 386-387)', 'Lesson Prov. 31 and Gospel Matth. 13: 44-52 of pp. 36*-38* (= S0103b, diffed with the page; p. 38* has no comma in "fletus et stridor")')

# ---------------------------------------------------------------- sections
secs = MS['sections']; ic = [s['id'] for s in secs].index('commune'); iv = [s['id'] for s in secs].index('votivae')
com = secs[ic]['items']; vot = secs[iv]['items']
add('data/masses.js', ['sections', ic, 'items'], ['C1bvm'] + com + ['C33s', 'C36s'], 'M39 Index Missarum Communis Sanctorum (p. 1*-36*)', 'the new Commons in the Missal\'s page order', old=com, op=None)
i = vot.index('C114o') + 1
add('data/masses.js', ['sections', iv, 'items'], vot[:i] + ['C114a', 'C114a2'] + vot[i:], 'M39 pp. 116*-118*', 'the Anniversary Masses after the Mass of the day of death (the Missal\'s order)', old=vot, op=None)
json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(E), 'entries')
