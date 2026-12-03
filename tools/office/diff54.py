"""Days whose 1954 data (data/office, built from Divinum Officium's 1962 calendar) keep another Office than the pre-1955 calendar
(js/orank.js): the days whose text must be rebuilt. Writes tools/office/diff54.json and prints a summary.
usage: python3 tools/office/diff54.py [--list]"""
import json, os, re, subprocess, sys, unicodedata, glob
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STOP = set('sancti sanctae sanctorum beati beatae ss bb conf confessoris confessorum virg virginis virginum mart martyris martyrum ep episcopi '
           'et ac papae ordinis praedicatorum op o p in de die octava infra octavam classis duplex totum semiduplex simplex abbatis viduae '
           'doctoris ecclesiae eccl doct ap apostoli apostolorum evangelistae dupl matronae soc sociorum mm cc vv regis imperatoris '
           'commemoratio festum feria dominica hebdomadam post'.split())
def toks(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', (s or '').lower()) if not unicodedata.combining(c)).replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')
    s = re.sub(r'~.*$', '', s)
    return {w[:5] for w in re.findall(r'[a-z]{3,}', s) if w not in STOP}
out = {}
for y in (2026, 2027):
    E = json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True).stdout)
    for r in E:
        f = os.path.join(REPO, 'data/office', r['date'][:4], r['date'][5:] + '.json')
        if not os.path.exists(f): continue
        t = (json.load(open(f, encoding='utf-8')).get('t') or [''])[0]
        a, b = toks(t), toks(r['title'])
        temporal = r['kind'] in ('temporal', 'bvmSat') or r['cls'] in ('FER', 'FERM', 'SUN', 'SUN1', 'SUN2', 'FERP', 'VIG', 'BVM')
        same = bool(a & b) if (a and b) else (temporal and re.match(r'(Feria|Dominica|Sabbato|Hebdomada|Sanct.e Mari)', t) is not None)
        if temporal and not r['title'] and re.match(r'(Feria|Dominica|Sabbato|Hebdomada|Die |Diei |In |Feria)', t): same = True
        if r['cls'] == 'BVM': same = bool(re.match(r'Sanct.e Mari.e Sabbato', t))
        if not same: out[r['date']] = {'data': t, '1954': r['title'] or r['rank'], 'rank': r['rank'], 'cls': r['cls']}
json.dump(out, open(os.path.join(REPO, 'tools/office/diff54.json'), 'w'), ensure_ascii=False, indent=0)
print(len(out), 'days keep another Office than 1954')
if '--list' in sys.argv:
    for k, v in sorted(out.items()): print(k, '| data:', v['data'][:55], '| 1954:', v['1954'][:45], '(%s)' % v['rank'])
