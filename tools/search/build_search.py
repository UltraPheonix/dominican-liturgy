#!/usr/bin/env python3
"""Build data/search.js, the index the search box (js/shell.js) loads on first use.
Entries: [kind, title, subtitle, url]. Sources: the Masses (data/masses.js), the Kyriale chants, the rubrics and the
Caeremoniale (rubrics.html section heads and paragraphs, data/rubtext.js), the Processionarium and the prayers."""
import html, json, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def node_json(js):
    return json.loads(subprocess.check_output(['node', '-e', js], cwd=R))
masses = node_json("const fs=require('fs');var window={};eval(fs.readFileSync('data/masses.js','utf8'));var D=DOMINICAN;"
    "var sec={};D.sections.forEach(s=>s.items.forEach(k=>sec[k]=s.title));"
    "console.log(JSON.stringify({m:Object.keys(D.masses).map(k=>[k,D.masses[k].title||'',D.masses[k].en||'',sec[k]||'']),"
    "k:D.kyriale.filter(id=>D.chants[id]).map(id=>D.chants[id].i)}))")
# common English names, so that "candlemas" or "ash wednesday" finds its Mass
ALIAS = {'S0202': 'Candlemas Purification Presentation', 'Quad0w': 'Ash Wednesday', 'Quad6': 'Palm Sunday', 'Pasc0': 'Easter Sunday',
  'Dec25_1': 'Christmas Midnight', 'Dec25_2': 'Christmas Dawn', 'Dec25_3': 'Christmas Day', 'Epi': 'Epiphany', 'Asc': 'Ascension',
  'Pent0': 'Pentecost Whitsunday', 'Pent1': 'Trinity Sunday', 'CorpusChristi': 'Corpus Christi', 'SCJ': 'Sacred Heart',
  'ChristusRex': 'Christ the King', 'S0815': 'Assumption', 'S1208': 'Immaculate Conception', 'S1101': 'All Saints',
  'S1102': 'All Souls', 'S0804': 'St Dominic', 'S0307': 'St Thomas Aquinas', 'S0319': 'St Joseph', 'S0629': 'Sts Peter and Paul',
  'S0624': 'St John the Baptist Nativity', 'S0325': 'Annunciation', 'S1007': 'Rosary', 'Jan1': 'Circumcision New Year',
  'Dedicatio': 'Dedication of a church', 'Litaniis': 'Rogation days Greater Litanies', 'Dec24': 'Christmas Eve Vigil'}
out = []
for k, t, en, s in masses['m']:
    if not t: continue
    sub = (en if en and en != t else '') or s
    if k in ALIAS: sub = ALIAS[k] + ' · ' + sub
    out.append(['Mass', t, sub, 'index.html#' + k])
for name in sorted(set(masses['k'])):
    m = re.match(r'^(Kyrie|Gloria|Credo|Sanctus|Agnus|Ite|Benedicamus)\b.*?\b([IVX]+)$', name)
    if not m: continue
    if m.group(1) == 'Credo':
        out.append(['Kyriale', name, 'Graduale O.P. 1928', 'index.html#&credo=' + m.group(2)])
    else:
        out.append(['Kyriale', name, 'Missa ' + m.group(2) + ' · Graduale O.P. 1928', 'index.html#&ord=' + m.group(2)])
# the Rubrics of the Missal and the Cæremoniale, each on its page (rubrics.html, caeremoniale.html; tools/rubrics/build_rubrics.py)
def rubpage(pid): return ('caeremoniale.html#' if pid.startswith('caer') else 'rubrics.html#') + pid
for f in ('rubrics.html', 'caeremoniale.html'):
    rub = open(os.path.join(R, f), encoding='utf8').read()
    if f[0] == 'c':   # the Cæremoniale's chapters are files of their own, in the order of the page
        rub = '\n'.join(json.load(open(os.path.join(R, 'data/caer-ch', k + '.json'), encoding='utf8')) for k in re.findall(r'<article class="rb-ch"[^>]* data-src="([^"]+)"', rub))
    for m in re.finditer(r'<section class="rb-sec"[^>]*? id="([^"]+)"[^>]*><h3 class="rb-h3">(?:<span class="rb-n">([^<]*)</span>\s*)?(?:<span class="rb-h-la">)?([^<]*)(?:</span>)?(?:<span class="rb-h-en">([^<]*)</span>)?', rub):
        sid, n, la, en = m.groups()
        kind = 'Cæremoniale' if sid.startswith('caer') else 'Rubric'
        out.append([kind, ((n + ' ') if n else '') + la.strip(), (en or '').strip(), rubpage(sid)])
try:
    T = json.loads(re.search(r'window\.RUBTEXT\s*=\s*(\{.*\})\s*;?\s*$', open(os.path.join(R, 'data/rubtext.js'), encoding='utf8').read(), re.S).group(1))
    for f in sorted(os.listdir(os.path.join(R, 'data/caer')), key=lambda x: int(x[:-5])): T.update(json.load(open(os.path.join(R, 'data/caer', f), encoding='utf8')))
    for pid, v in T.items():
        head, body = (v[0], v[1]) if isinstance(v, list) and len(v) > 1 else ('', v if isinstance(v, str) else '')
        txt = re.sub(r'<[^>]+>', '', body)[:140]
        kind = 'Cæremoniale' if pid.startswith('caer') else 'Rubric'
        num = pid.split('-')[-1]
        out.append([kind, (head + ' ' + num).strip(), txt, rubpage(pid)])
except Exception as e:
    print('rubtext skipped:', e)
def processions():   # each procession, with its name in English, and what is folded in it under a name of its own (a Saint, an antiphon)
    s, r = html.unescape(re.sub(r'<script.*?</script>', '', open(os.path.join(R, 'processions.html'), encoding='utf8').read(), flags=re.S)), []
    for x in re.split(r'(?=<section class="pc-sec")', s)[1:]:
        name, i, la = re.match(r'<section class="pc-sec" data-name="([^"]*)">\s*<h2 class="pr-ph" id="([^"]+)">([^<]*)', x).groups()
        r.append(['Procession', la.strip(), name, 'processions.html#' + i])
        for j, l, e in re.findall(r'<details class="rt-fold pc-fold"><summary><h3 class="pc-h" id="([^"]+)"><span class="pr-h-la" lang="la">([^<]*)</span>(?:<span class="pr-h-en">([^<]*))?', x):
            if i != 'lauretanae' and j != 'nomen-10': r.append(['Procession', l.strip(), re.sub(r' (· |\()pp?\. .*$', '', e) + (' · ' + name if i == 'bmv' else ''), 'processions.html#' + j])
    return r
out += processions()
for m in re.finditer(r'<h2 class="pr-ph" id="([^"]+)">([^<]*)', open(os.path.join(R, 'prayers.html'), encoding='utf8').read()):
    out.append(['Prayers', m.group(2).strip(), '', 'prayers.html#' + m.group(1)])
for k, la, en, dn, pt in json.load(open(os.path.join(R, 'data/medulla/index.json'), encoding='utf8')):   # the meditations of the Medulla (tools/medulla/build.py)
    out.append(['Meditation', en.replace("'", '’'), la + ' · ' + dn, 'meditation.html#k=' + k])
# the rites and the blessings, by the names of their own page (js/rites.js HOME and NAME58), with the Latin titles of the books
try:
    J = open(os.path.join(R, 'js/rites.js'), encoding='utf8').read()
    home = J[J.index('  var HOME = [') + 13:J.index(']];\n', J.index('  var HOME = [')) + 2]
    names = J[J.index('  var NAME58 = {') + 15:J.index('};', J.index('  var NAME58 = {')) + 1]
    X = node_json("console.log(JSON.stringify([%s,%s]))" % (home, names))
    lat = {}
    for f in sorted(os.listdir(os.path.join(R, 'data/rites'))):
        D = json.load(open(os.path.join(R, 'data/rites', f), encoding='utf8'))
        if isinstance(D, dict) and isinstance(D.get('title'), dict): lat[D['id']] = D['title']['la']
        elif isinstance(D, dict) and D.get('id') and D.get('editions'): lat[D['id']] = next(iter(D['editions'].values())).get('la', '')
    for g in X[0]:      # (a group: its name, its rows, its address, its picture)
        for r in g[1]:
            i = r[0].lstrip('#'); l = lat.get({'veil': 'veiling'}.get(i, i), '')
            out.append(['Rite', r[1], ' · '.join(x for x in (l, r[2]) if x), r[0] if r[0][0] != '#' else 'rites.html' + r[0]])
    B = json.load(open(os.path.join(R, 'data/rites/blessings.json'), encoding='utf8')); seen = set()
    for E in B['editions'].values():
        for q in E['parts']:
            if q['id'] in seen: continue
            seen.add(q['id']); n = X[1].get(q['id']) or q['en']
            out.append(['Blessing', n, ' · '.join([q['la']] + ([q['en']] if q['en'] != n else [])), 'rites.html#blessings-' + q['id']])
except Exception as e:
    raise SystemExit('the rites could not be read from js/rites.js (HOME, NAME58): %r' % e)      # (never a search without them)
for t, u in (('Office', 'office.html'), ('Holy Week', 'holyweek.html'), ('Booklets', 'booklet.html'), ('Sacraments + Rites', 'rites.html'), ('Blessings', 'rites.html#blessings'), ('Emergency: absolution, anointing, baptism', 'emergency.html'), ('About this site', 'about.html')):
    out.append(['Page', t, '', u])
open(os.path.join(R, 'data/search.js'), 'w', encoding='utf8').write(
    '/* Search index for the search box; built by tools/search/build_search.py. */\nwindow.SEARCH = ' + json.dumps([[re.sub(r'\[([^\[\]]{1,140})\]', r'\1', x) if isinstance(x, str) else x for x in o] for o in out], ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(out), 'entries')
