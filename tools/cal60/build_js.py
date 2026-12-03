#!/usr/bin/env python3
"""Write data/kalendar60.js: the 1960 Dominican Kalendarium (from the Ordos, kal60.json after keys60.py), the provincial
Blesseds and the province list (from the latest Ordo), and the Ordos' own day lists (for the years we have them), which the
1960 engine follows where they speak (Joseph, 29 Nov: "Ordo for all it says").

window.KAL60 = {
  days: {MMDD: [[title, class 'I'|'II'|'III'|'' (Memoria), site key|null, flags]]},
      flags: p = provincial (S.F.A.S., the Province of the Holy Name, USA), op = feast of the Order (Tabella n. 84: 12, 19, 23),
             lord = feast of the Lord (n. 84: 14), vig = vigil, c = [Common key, name, M39 page] when the feast has no Mass
  beati: [[MMDD, title, [province numbers]]],   provinces: {number: name},
  ordo: {YYYY: {MMDD: [title, class, [memoriae], [notes]]}}   (the printed Ordo, for comparison and display)
}"""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
s = open(os.path.join(ROOT, 'data/masses.js')).read(); M = json.loads(s[s.index('{'):s.rindex('}') + 1])['masses']
kal = json.load(open(os.path.join(HERE, 'kal60.json')))
s = open(os.path.join(ROOT, 'data/memoriae.js')).read(); MEM = json.loads(s[s.index('{'):s.rindex('}') + 1])
sys.path.insert(0, HERE)
from kal60 import tokens
def memo_key(md, title):
    tk = tokens(title)
    for k, v in MEM.items():
        if v['md'] == md and tk and len(tk & tokens(v['la'])) >= min(2, len(tk), len(tokens(v['la']))): return k
    return None
LORD = re.compile(r'Transfiguratio|Exaltatio S\. Crucis|Dedicatio Archibasilic|Coronæ spineæ|Baptismatis|PRETIOSISSIMI SANGUINIS|Inventio', re.I)
OP = re.compile(r'O\.\s?P\.|DOMINICI, CONF|P\. N\. Dominici|A ROSARIO|AQUINATIS|Omnium Sanctorum O\.P|Ioannæ de Aza|Patrocinii B\. Mariæ', re.I)
days = {}
for md, es in sorted(kal.items()):
    out = []
    for e in es:
        f = {}
        if e['title'] == 'S. Prudentianæ, V.': continue          # a misprint of S. Pudentianæ, 19 May (C18-C20)
        if re.search(r'non cele[b]?ratur', e['title']):         # "S. Britii E. C. non celebratur" (in S.F.A.S.)
            e['title'] = re.sub(r'\s*non cele[b]?ratur', '', e['title']); f['notIn'] = 'SFAS'; e['prov'] = False
        if e['prov']: f['p'] = 'SFAS'
        if OP.search(e['title']) or (e.get('key') in M and M[e['key']].get('op')): f['op'] = 1
        if LORD.search(e['title']): f['lord'] = 1
        # the Purification on a Sunday: kept, with a Memoria of the Sunday, as the Ordo of 2020 (2 Feb.); the Ordo of 2025
        # did the reverse (Joseph, 29 Nov. 2026: "Let's follow 2020")
        if e['title'].startswith('Purificatio'): f['overSunday'] = 1
        if e['title'].startswith('Vigilia'): f['vig'] = 1
        if not (e.get('key') in M):
            x = memo_key(md, e['title'])
            if x: f['x'] = x        # the prayers of a Memoria (data/memoriae.js)
        if e.get('common'): f['c'] = [e['common']['key'], e['common']['name'], e['common']['m39']]
        key = e.get('key') if e.get('key') in M else None
        out.append([e['title'], e['cls'], key, f])
    # feasts before Memoriae, then by class
    out.sort(key=lambda r: (r[1] == '', {'I': 0, 'II': 1, 'III': 2, '': 3}[r[1]]))
    days[md] = out
# the days the Ordo prints in its own way: All Souls (R. 84 n. 8; Ordo "COMMEMORATIO OMNIUM FIDELIUM DEFUNCTORUM I cl."), and
# the Anniversary of all the brethren and sisters of the Order, 13 Nov. (R. 84 n. 21bis; Ordo "II cl."); the Commemoration of
# the Baptism, 13 Jan., is a day of the Proper of the Time (js/mrank60.js)
days['1102'] = [r for r in days.get('1102', []) if not re.search(r'Defunctorum', r[0])]
days['1102'].insert(0, ['Commemoratio Omnium Fidelium Defunctorum', 'I', 'S1102', {}])
days['1113'] = [r for r in days.get('1113', []) if not re.search(r'Anniversarium', r[0])]
days['1113'].insert(0, ['Anniversarium Omnium Fratrum et Sororum Defunctorum O.P.', 'II', 'S1113', {'op': 1, 'anniv': 1}])
# the Anniversaries of the parents (6 Feb.), of those buried in our cemeteries (6 Jul.) and of the benefactors (5 Sept.): a
# line under the day in the Ordos (2027 alone prints them "III cl."); R. 262: the conventual Mass is of the Anniversary
for md, t in (('0206', 'Anniversarium Patrum et Matrum O.P.'), ('0706', 'Anniversarium sepultorum in cœmeteriis nostris'), ('0905', 'Anniversarium Familiarium et Benefactorum O.P.')):
    days[md] = [r for r in days.get(md, []) if not re.search(r'Anniversarium', r[0])]
    days[md].insert(0, [t, '', 'S1113', {'op': 1, 'anniv': 1}])
days['0113'] = [r for r in days.get('0113', []) if not re.search(r'Baptism', r[0])]
if not days['0113']: del days['0113']
last = json.load(open(os.path.join(HERE, 'years', '2027.json')))
prov = {int(k): v for k, v in last['sigla'].items()}
beati = []
for b in last['beati']:
    ps = []
    for p in b['provinces']:
        if p in prov: ps.append(p)
        else:   # '520' (25 Feb, B. Constantius of Fabriano): the province number run into a footnote mark
            for n in (2, 1):
                if int(str(p)[:n]) in prov: ps.append(int(str(p)[:n])); break
    t = re.sub(r'\s*\*\s*Indica.*$', '', b['title']).strip()
    beati.append(['%02d%02d' % (b['month'], b['day']), t, ps])
# the Blesseds' Masses (coordinator, 3 Dec. 2026: "map the pre-1939 ones to their existing keys"): a Blessed whose Mass the
# Missal of 1939 prints (its prayers are on the site, data/orations.js, read from M39) gets that key, beati[i][3]; one added
# after 1939 gets the Common the Ordo cites (beati[i][4] = [key, name, M39 page]; Joseph, 3 Dec.: "use the Common the Ordo
# cites for each one"). The Elencus Beatorum cites none; only B. Hyacinthus Cormier has a citation, under his convent
# (Ordo 2026, 21 May: "M33: 18*2; M39: 22*2; M65: [18]2" -> M39 22*, the Common of a Confessor not a Bishop)
from keys60 import COMMON_M39
s = open(os.path.join(ROOT, "data/orations.js")).read(); ORA = json.loads(s[s.index('{'):s.rindex('}') + 1])
MONA = ['Ian', 'Feb', 'Mart', 'Apr', 'Maii', 'Iun', 'Iul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']
def beatus_key(md, t):
    tk = tokens(t) - {'beati', 'beata', 'beatu', 'beato'}
    best, bs = None, 0
    for k, m in M.items():
        if not re.match(r'S\d{4}', k) or k not in ORA: continue
        mt = re.sub(r'^.*?— ', '', m.get('title', ''))
        n = len(tk & tokens(mt))
        same_day = m.get('title', '').startswith('%d %s.' % (int(md[2:]), MONA[int(md[:2]) - 1])) or m.get('title', '').startswith('%d %s ' % (int(md[2:]), MONA[int(md[:2]) - 1]))
        sc = n + (1 if same_day else 0)
        if n and sc > bs: best, bs = k, sc
    return best if bs >= 2 else None
# The Blesseds beatified after 1939 (the Elencus cites no Common for them): "the 1939 Missal's Common for their category
# (martyr, confessor, virgin ...), as for the convent Titles" (Joseph, 3 Dec. 2026), i.e. the first Mass of the category in
# the Missal's "I - Index Missarum Communis Sanctorum" (M39 p. 442), as the convent Titles were given (Cormier 22*, Sixtus 5*):
# Plurimorum Martyrum 13*; Unius Confessoris Pontificis 17*; Unius Confessoris non Pontificis 22*; Unius Virginis non
# Martyris 30*; Unius Mulieris nec Virginis nec Martyris 36*. Martyris non Pontificis: the first Mass (9*, Laetabitur, Adesto)
# is not on the site, so its "alia Missa" (10*, In virtute, C18s; R. 272 b: "electio fit ad libitum sacerdotis").
# By the Ordo's title: "Mm." / "Martyrum" several martyrs; "M." one martyr; "Ep." a bishop confessor; "C." a confessor;
# "Vid." a widow; "V." a virgin. B. Pius Albertus del Corona: the Ordo prints no title; a bishop (of San Miniato), so a
# Confessor Bishop (17*): flagged for Joseph in tools/handoff/state/blesseds.md.
CAT39 = [(r'\bMm\.|Martyrum in', ('C21s', 'Commune plurimorum Martyrum (Salus autem)', '13*')),
         (r'\bM\.', ('C18s', 'Commune unius Martyris non Pontificis, alia Missa (In virtute)', '10*')),
         (r'\bEp\.|del Corona', ('C30s', 'Commune Confessoris Pontificis (Sacerdotes tui)', '17*')),
         (r'\bC\.', ('C39s', 'Commune Confessoris non Pontificis (Iustus ut palma)', '22*')),
         (r'\bVid\.', ('C36s', 'Commune unius Mulieris nec Virginis nec Martyris', '36*')),
         (r'\bV\.', ('C51s', 'Commune unius Virginis non Martyris (Gaudeamus)', '30*'))]
for b in beati:
    k = beatus_key(b[0], b[1])
    if k: b.append(k)
    elif re.search(r'Cormier', b[1]): b += [None, [COMMON_M39['22'][0], COMMON_M39['22'][1], '22*']]
    else:
        c = next((list(v) for rx, v in CAT39 if re.search(rx, b[1])), None)
        if c: b += [None, c + ['cat']]     # 'cat': chosen by category, not cited by the Ordo
        else: print('Blessed with no category:', b[1])
# the particular calendars of the dioceses of the Province of the Holy Name (the latest Ordo's "Festivitates particulares in
# dioecesibus"): fixed days only; the feasts of a single house ("[In conventu ...]") and the movable days are left out
MON = {'Ian': 1, 'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'Mai': 5, 'May': 5, 'Iun': 6, 'Jun': 6, 'Iul': 7, 'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12}
from keys60 import COMMON_M39, score as kscore, mtitle
USP = {'NOMINIS': 'SN', 'IOSEPHI': 'SI', 'ALBERTI': 'SA', 'MARTINI': 'SM'}
usprov = {c: {'ubique': [], 'dioceses': {}} for c in USP.values()}
dioc = {}
for p in last['particular']:
    code = next((v for k, v in USP.items() if k in (p.get('province') or '')), 'SN')
    m = re.match(r'([A-Z][a-z]{2})[a-z]*[.,]?\s*(\d{1,2})$', p['when'].strip())
    t = p['title']; refs = p['refs']
    # a feast kept only in one house: "[In conventu S. Dominici] S. DOMINICI, ..., TIT. ECCL. I cl." (shown when that house is chosen)
    conv = re.match(r'\[\s*In conventu\s+([^\],]+)(?:,[^\]]*)?\]\s*', t)
    if conv: t = t[conv.end():]
    t = re.sub(r'^\[?\s*in Eccl\.? Cathedralis\]\s*', '', t, flags=re.I)
    # a movable feast of the place, kept on a day of the Proper of the Time: known by the feast it names
    mov = None
    if not m:
        for rx, k in ((r'FAMILI', 'Epi1'), (r'CORPORIS CHRISTI', 'CorpusChristi'), (r'CORDIS IESU', 'SCJ'), (r'PENTECOSTES', 'Pent0')):
            if re.search(rx, t): mov = k; break
        if not mov: continue
        md = 'mov'
    else:
        if m.group(1) not in MON: continue
        md = '%02d%02d' % (MON[m.group(1)], int(m.group(2)))
    mm = re.search(r'\(?\s*l?M\s?\.?\s?33.*$', t)
    if mm and not refs: refs = mm.group(0); t = t[:mm.start()]
    # the Ordo's misprint (C26, C27, Detroit): "Mar. 18: S. ANNÆ, PATRON. ARCHIDIŒCESIS I cl. (M33: 465; M39: 507; M65: 487)", printed
    # under the date of the archbishop's installation, while the Mass it cites, M39 p. 507, is St Anne's of 26 July (Joseph, 2 Dec.:
    # "fix the date and use the Mass the Ordo cites")
    if md == '0318' and re.search(r'S\. ANN', t) and re.search(r'M39:?\s*507\b', refs or ''): md = '0726'
    t = re.sub(r'\]\s*\(\s*M\s?33.*$', '', t)   # an entry joined to the next bracketed note (Mexicali, 22 Mar.)
    t = re.sub(r'\bc\(l\b', 'cl', t); t = re.sub(r'\s+(\d+|R)$', '', t.strip()).strip(' []')
    f = {}
    if re.search(r'installationis', t):
        f['proEp'] = 1; cls = ''
    else:
        c = re.search(r'\b(I{1,3}|IV)\.?\s*c(l|$)', t); cls = c.group(1) if c and not re.match(r'\[?\s*Memoria', t) else ''
        t = re.sub(r',?\s*\b(I{1,3}|IV)\.?\s*c(l\.?.*)?$', '', t).strip(' ,[]')
    key = None
    if re.search(r'DEDICATIO', t, re.I): key = 'Dedicatio'
    else:
        best = (0, None)
        for k in M:
            if k.startswith('S' + md):
                if re.search(r'Archang', mtitle(k), re.I) and not re.search(r'Archang', t, re.I): continue   # St Raphael Guizar is not the Archangel
                sc = kscore(t, mtitle(k))
                if sc > best[0]: best = (sc, k)
        if best[0] >= .5: key = best[1]
        if not key and re.match(r'S\. RAPHA[EË]LIS, PATRON', t): key = 'S1024'   # Madison's patron is the Archangel (C2, 2 Dec.: kept as built before)
    if not key:     # the saint of the day in the Kalendarium, raised to a patron's rank (S. Francisci, co-patron, 4 Oct.)
        for r in days.get(md, []):
            if r[2] and tokens(t) and tokens(r[0]) and sorted(tokens(t))[0:1] and (set(list(tokens(t))[:1]) & tokens(r[0]) or (tokens(t) & tokens(r[0]) and len(tokens(t) & tokens(r[0])) >= 1 and next(iter(sorted(tokens(t) & tokens(r[0])))) == sorted(tokens(r[0]))[0])):
                key = r[2]; break
    if not key and not f.get('proEp'):
        pg = re.search(r'M39:?\s*(\d+)\*', refs or '')
        if pg and pg.group(1) in COMMON_M39: f['c'] = [COMMON_M39[pg.group(1)][0], COMMON_M39[pg.group(1)][1], pg.group(1) + '*']
    f['op'] = 1    # particular (R. 84: proper feasts of the place)
    if conv: f['conv'] = conv.group(1).strip()
    if not key and re.search(r'A ROSARIO', t): key = 'S1007'     # Our Lady of the Rosary, title of a church (7 Oct.)
    # Titles for which the Ordo cites no Mass: "the usual Common" (Joseph, 2 Dec. 2026), by the 1939 Missal's index of Commons
    # (M39, I - Index Missarum Communis Sanctorum: Unius Martyris et Pontificis 5*; Unius Doctoris 20*; Unius Confessoris non Pontificis 22*; Unius
    # Martyris non Virginis 33*)
    if not key and not f.get('c'):
        for rx, pg in ((r'XYSTI', '5'), (r'Newman', '20'), (r'Cormier', '22')):
            if re.search(rx, t, re.I) and pg in COMMON_M39: f['c'] = [COMMON_M39[pg][0], COMMON_M39[pg][1], pg + '*']
        if re.search(r'SABIN', t): f['c'] = [COMMON_M39['33'][0], COMMON_M39['33'][1], '33*']
    if not key and not f.get('c') and not mov and not f.get('proEp'):
        # the same person or mystery kept on another day of the calendar (B. Ioannis de Fiesole, 18 Feb.; the Rosary, 7 Oct.)
        T = tokens(re.sub(r'\b(TIT|CO-TIT|ECCL|PRIORIALIS|PATRON|O\.P|CONF|C|D|E|M|V)\b\.?', ' ', t, flags=re.I))
        for dd, rows in sorted(days.items()):
            for r in rows:
                if (r[2] or (r[3] or {}).get('c')) and T and T <= tokens(r[0]) | {'mariae', 'virg'} and len(T) >= 2:
                    key = r[2]
                    if not key: f['c'] = r[3]['c']
                    break
            if key or f.get('c'): break
    if mov: f['mov'] = mov; key = mov
    if not key and re.search(r'IOSEPHI\s*,\s*PATRON', t): key = 'S0319'     # St Joseph, patron of the Province of St Joseph (24 Mar.)
    NAT = {'TORONT': 'IN CANADA (UBIQUE)', 'MEXICAL': 'IN REPUBLICA MEXICANA (UBIQUE)', 'LAUSANN': 'IN CONFŒDERATIONE HELVETICA (UBIQUE)'}
    nat = next((v for k, v in NAT.items() if k in p['place']), None)
    if nat and re.match(r'\s*\[(?!In |in )', p['title']) and not re.search(r'DEDICATIO|installationis', t, re.I):
        usprov[code]['dioceses'].setdefault(nat, []).append([md, t, cls, key, dict(f)])
    if p['place'] == 'IN PROVINCIA UBIQUE':
        usprov[code]['ubique'].append([md, t, cls, key, f]); continue
    place = re.sub(r'^IN\s+', '', p['place']).replace('. ', ' ')
    usprov[code]['dioceses'].setdefault(place, []).append([md, t, cls, key, f])
ordo = {}
for f in sorted(os.listdir(os.path.join(HERE, 'years'))):
    y = json.load(open(os.path.join(HERE, 'years', f)))
    od = {}
    for x in y['days']:
        od[x['date'][5:7] + x['date'][8:10]] = [x['title'], x['class'], [m['title'] for m in x['memoriae']] + [a['title'] for a in x.get('also', [])],
                                               [n['text'] for n in x['notes']]] + ([x['refs']] if x['refs'] else [])
    ordo[str(y['year'])] = od
js = ('// The 1960 Dominican Kalendarium (Calendarium Ord. Praed. reformatum, S.R.C. Prot. N. O.126/960), read from the yearly\n'
      '// Ordos of media.churchmusicassociation.org/dominican (C11, C18-C27). Built by tools/cal60/build_js.py; do not edit.\n'
      'window.KAL60 = ' + json.dumps({'days': days, 'beati': beati, 'provinces': prov, 'usprov': usprov, 'ordo': ordo}, ensure_ascii=False, separators=(',', ':')) + ';\n')
js = re.sub(r'\bB\.(?=Mari)', 'B. ', js); js = re.sub(r'(Virg)\.\.(?= )', r'\1.', js)   # the Ordo's misprint "Virg.. de Guadalupe"
open(os.path.join(ROOT, 'data/kalendar60.js'), 'w').write(js)
# the bishops of the dioceses, as the Ordo names them on the day of their installation ("Die installationis Pauli D. Etienne,
# Archep."), for naming the local bishop where the liturgy has "N." (Joseph, 2 Dec. 2026)
bish = {}
for code, P in usprov.items():
    for dn, L in P['dioceses'].items():
        for r in L:
            m = re.match(r'Die installationis\s+(.+?),?\s+(O\.P\.,?\s+)?(Archi?e?p|Ep)\.?', r[1])
            if m and 'P.P.' not in r[1]:
                bish[dn] = {'gen': m.group(1).replace('Card,', '').strip(' ,'), 'arch': m.group(3).startswith('Arch'), 'op': bool(m.group(2))}
open(os.path.join(ROOT, 'data/bishops.js'), 'w').write('// The local bishops, as the Ordo names them (genitive). Built by tools/cal60/build_js.py; do not edit.\nwindow.BISHOPS = ' + json.dumps(bish, ensure_ascii=False) + ';\n')
print('memoriae with prayers', sum(1 for v in days.values() for r in v if r[3].get('x')), 'without', sum(1 for v in days.values() for r in v if not r[2] and not r[3].get('x') and not r[3].get('c')))
print('kalendar60.js', len(js) // 1024, 'KB;', len(days), 'days;', len(beati), 'beati;', len(ordo), 'Ordo years')
