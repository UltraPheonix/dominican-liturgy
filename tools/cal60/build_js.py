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
last = json.load(open(os.path.join(HERE, 'years', '2026.json')))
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
      'window.KAL60 = ' + json.dumps({'days': days, 'beati': beati, 'provinces': prov, 'ordo': ordo}, ensure_ascii=False, separators=(',', ':')) + ';\n')
open(os.path.join(ROOT, 'data/kalendar60.js'), 'w').write(js)
print('memoriae with prayers', sum(1 for v in days.values() for r in v if r[3].get('x')), 'without', sum(1 for v in days.values() for r in v if not r[2] and not r[3].get('x') and not r[3].get('c')))
print('kalendar60.js', len(js) // 1024, 'KB;', len(days), 'days;', len(beati), 'beati;', len(ordo), 'Ordo years')
