"""The figures of the roadmap (status.html), worked out from the repository at every push (tools/push_files.sh).
Joseph, 16 Dec 2026: "Every push update the percentages". Writes data/status.json.
What cannot be counted from the repository (work on the laptop: the 1924 eye-check, label accuracy) is kept in
tools/status/manual.json, dated, and updated by hand when it changes. Never fails a push: on any error the old file stays."""
import json, os, re, glob, collections, datetime, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def P(*a): return os.path.join(R, *a)
def load(p, d=None):
    try: return json.load(open(P(p), encoding='utf-8'))
    except Exception: return d
def text(p):
    try: return open(P(p), encoding='utf-8').read()
    except Exception: return ''
M = {}
# ---- the 1954 Office: which days are built from the 1924 Breviary (src 'b24a'), partly ('b24'), or still the 1962 text
days = collections.Counter(); pieces = collections.Counter()
for f in sorted(glob.glob(P('data/office/20[0-9][0-9]/*.json'))):
    d = load(f, {}) or {}
    s = d.get('src') or 'dicampo'; days[s] += 1
    if s == 'b24a':
        for k, c in (d.get('k') or {}).items():
            b = (d.get('b') or {}).get(k, '')
            if 'in præparatione' in b: pieces['missing'] += 1
            elif 'machine reading' in c: pieces['machine'] += 1
            else: pieces['eye'] += 1
M['o54_days'] = {'b24a': days['b24a'], 'b24': days['b24'], 'old': sum(days.values()) - days['b24a'] - days['b24'], 'total': sum(days.values())}
M['o54_built_pieces'] = dict(pieces)
# ---- the engine audit against the Rubricae generales (tools/check/office_rubric_audit_1954.md, 'Counts' paragraph)
t = text('tools/check/office_rubric_audit_1954.md')
m = re.search(r'Counts \((\d+) rows.*?OK (\d+)\*\*.*?WRONG \(fixed\) (\d+)\*\*.*?WRONG \(open\) (\d+)\*\*.*?NOT IMPL\. (\d+)\*\*.*?N\.A\. (\d+)', t, re.S)
if m: M['o54_audit'] = dict(zip(['rows', 'ok', 'fixed', 'open', 'notimpl', 'na'], map(int, m.groups())))
m = re.search(r'total failures (\d+)', text('tools/check/out/orank_rules54.txt'))
if m: M['o54_probe_failures'] = int(m.group(1))
# ---- day by day against the Ordo of 1944 (tools/check/out/office54_days.json)
od = load('tools/check/out/office54_days.json', [])
if od:
    dis = collections.Counter(); tot = collections.Counter(); ok = 0
    for x in od:
        good = True
        for k, v in (x.get('checks') or {}).items():
            if v.get('agree') is None: continue
            tot[k] += 1
            if not v['agree']: dis[k] += 1; good = False
        ok += good
    M['o54_ordo'] = {'days': len(od), 'agree': ok, 'disagree': dict(dis), 'compared': dict(tot)}
# ---- rulings for the built days (tools/office/b24/questions.json)
q = load('tools/office/b24/questions.json', []) or []
M['o54_questions'] = dict(collections.Counter(x.get('status', 'open') for x in q))
# ---- the 1909 Office: parts of the Hours still "in præparatione"
C = load('data/office1909/common.json', {}) or {}
rows = ph = 0; dph = 0; n09 = 0
for f in glob.glob(P('data/office1909/20[0-9][0-9]/*.json')):
    d = load(f, {}) or {}; B = d.get('b') or {}; hit = 0; n09 += 1
    for h, rs in (d.get('h') or {}).items():
        for r in rs:
            k = r[0] if isinstance(r, list) else r
            rows += 1
            if 'præparatione' in (B.get(k) or C.get(k) or ''): ph += 1; hit = 1
    dph += hit
M['o09_parts'] = {'rows': rows, 'placeholder': ph, 'days': n09, 'days_with_placeholder': dph}
t = text('tools/check/office_rubric_audit_1909.md')
a9 = {}
for v, k in re.findall(r'^\|\s*([A-Za-z][^|]*?)\s*\|\s*(\d+)', t, re.M):   # the Summary table: | OK | 51 |, | WRONG, fixed in this pass | 23 |
    v = v.lower()
    key = 'fixed' if 'fixed in' in v else 'open' if 'not fixed' in v else 'notimpl' if 'impl' in v else 'na' if 'applicable' in v or v.startswith('n.a') else 'question' if 'question' in v or 'open' in v else 'ok' if v == 'ok' else None
    if key and key not in a9: a9[key] = int(k)
if 'ok' in a9 and 'fixed' in a9: M['o09_audit'] = a9
# ---- the Mass: Masses still without their prayers (tools/orat39/MISSING.md heading "(26)")
m = re.search(r'without orations \((\d+)\)', text('tools/orat39/MISSING.md'))
if m: M['mass_missing_prayers'] = int(m.group(1))
# ---- the blessings, counted in their book (28 Dec 2026: the page said 58 here and 61 there, both written by hand)
b = load('data/rites/blessings.json', {})
if b: M['blessings'] = len({p['id'] for e in b['editions'].values() for p in e['parts']})
# ---- the master list
t = text('TODO.md')
M['todo'] = {'done': len(re.findall(r'^\s*- \[x\]', t, re.M)), 'open': len(re.findall(r'^\s*- \[ \]', t, re.M))}
M['manual'] = load('tools/status/manual.json', {})
m = re.search(r'propria-v(\d+)', text('sw.js'))
M['version'] = int(m.group(1)) if m else None
M['updated'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
out = P('data/status.json'); tmp = out + '.tmp'
json.dump(M, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(tmp, out)
if '-v' in sys.argv: print(json.dumps(M, ensure_ascii=False)[:1500])
