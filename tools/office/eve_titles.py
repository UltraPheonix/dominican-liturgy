#!/usr/bin/env python3
"""The Office of Vespers and Compline: when Vespers are the first Vespers of the next day's Office, the day file says so in 'tv' (the title
and rank which the page shows at Vespers and Compline, and by which the melodies of Benedicámus and Te lucis are chosen).
1909: by the page's own text: the prayer of Vespers is that of the next day's Lauds and not of the day's (or neither's, the feast of the
next day having a prayer of its own at first Vespers). 1954: js/orank.js (vesperae.of), checked with the prayers.
Usage: eve_titles.py 1909|1954 [--check]"""
import json, glob, re, datetime, sys, os, subprocess
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
RITE = sys.argv[1]; BASE = W + 'data/' + ('office1909/' if RITE == '1909' else 'office/')
C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C)
F = {}
for f in sorted(glob.glob(BASE + '20*/*.json')):
    F[f[-15:-11] + '-' + f[-10:-5]] = (f, json.load(open(f, encoding='utf-8')))
nz = lambda s: re.sub(r'[^a-zæœ]', '', re.sub(r'<[^>]*>|⟦[^⟧]*⟧|⟨[^⟩]*⟩', '', s.lower().replace('ǽ', 'æ')))
def oratio(D, h):
    for r in D['h'].get(h, []):
        m = re.search(r'<h>Oratio</h>(.*)', D.get('b', {}).get(r[0]) or C.get(r[0]) or '', re.S)
        if m:
            x = nz(' '.join(l for l in m[1].split('\n') if l.strip() and not re.match(r'\s*(<n>|⟦|<r>|<h>)|Dóminus vobíscum|Et cum|Orémus', l)))
            if len(x) > 40: return x[:90]
def by_prayer(A, B):
    if re.search(r'Cena D|Parasc|Sabbato Sancto', A['t'][0] + B['t'][0]): return 'cur'          # the Triduum: no first Vespers of the next day
    if re.search(r'Vigilia (Nativitatis Domini|Epiphani|Pentecostes)', A['t'][0]): return 'next'   # the prayer is the same, the Office is the feast's
    v, a, b = oratio(A, 'Vespera'), oratio(A, 'Laudes'), oratio(B, 'Laudes')
    if not v: return None
    if v == a: return 'cur'
    if v == b: return 'next'
    return 'next' if re.search(r'~ Totum', B['t'][0]) else 'cur'
rk = {}
if RITE == '1954':
    js = """const fs=require('fs');global.window=global;eval(fs.readFileSync('%sdata/kalendar39.js','utf8').replace(/^var /mg,'global.'));
const R=require('%sjs/orank.js')(global.KAL39,require('%sjs/mrank.js'));const o={};for(const k of JSON.parse(fs.readFileSync(0,'utf8'))){const p=k.split('-');const r=R.day(new Date(+p[0],p[1]-1,+p[2]));o[k]=r.vesperae.of}console.log(JSON.stringify(o))""" % (W, W, W)
    rk = json.loads(subprocess.run(['node', '-e', js], input=json.dumps(sorted(F)), capture_output=True, text=True, check=True).stdout)
n = ch = 0; dis = []
for k in sorted(F):
    f, D = F[k]; nk = (datetime.date.fromisoformat(k) + datetime.timedelta(1)).isoformat()
    if nk not in F: continue
    N = F[nk][1]; p = by_prayer(D, N); of = rk.get(k) or p
    if RITE == '1954' and p and p != of: dis.append((k, 'orank ' + of, 'prayer ' + p, D['t'][0][:40], N['t'][0][:40]))
    tv = N['t'][:1] if of == 'next' else D['t'][:1] if RITE == '1954' else []
    n += of == 'next'
    if D.get('tv') != tv:
        ch += 1
        if '--check' not in sys.argv:
            D['tv'] = tv; json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('eve_titles', RITE, 'first Vespers of the next day:', n, 'changed:', ch, 'disagree:', len(dis))
for x in dis: print('  ', *x)
