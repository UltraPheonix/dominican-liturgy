"""for each unpaired prayer: the 1959 English on its page (pageocr.py), chosen by type and by the order of the same-type Latin prayers"""
import json, sys, os, re, difflib, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import cur
NJ = json.load(open('/tmp/E1/none.json'))
TYP_E = {'or': r'Collect', 'se': r'Secret', 'pc': r'Post\s*comm\w*', 'sp': r'Prayer'}
TYP_L = {'or': r'Oratio', 'se': r'Secreta', 'pc': r'Post\s*comm\w*', 'sp': r'Oratio'}
def F(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z]', '', s.replace('æ', 'e').replace('œ', 'e').replace('ae', 'e').replace('oe', 'e')).replace('j', 'i').replace('v', 'u')
def segs(text, lab_any, lab):
    lines = [l for l in text.split('\n')]
    out = []; cur_ = None
    for l in lines:
        m = re.match(r'^\W{0,3}(' + lab_any + r')\b\W{0,3}', l)
        if m:
            cur_ = {'lab': m.group(1), 'lines': [l[m.end():]]}; out.append(cur_); continue
        if re.match(r'^\s*([A-Z][A-Z .,\-]{6,}|MEMORY|Office|Epistle|Gospel|Lesson|Gradual|Offertory|Communion|Let us pray|Alleluia|Tract)\b', l): cur_ = None; continue
        if cur_ is not None: cur_['lines'].append(l)
    return out
def join(lines):
    t = ''
    for l in lines:
        l = l.strip()
        if not l: continue
        if t.endswith('-'): t = t[:-1] + l
        else: t = (t + ' ' + l) if t else l
    return re.sub(r'\s+', ' ', t)
END = re.compile(r'(?:through\W*(?:our\s+Lord|the\s+same(?:\s+Lord)?|Christ our Lord|etc)\b\.?|who\s+lives?\s+and\s+reigns?[^.]*\.|through\.)')
res = {}
for k, best in NJ.items():
    if not best or best[0][1] < 0.18: continue
    p = best[0][0]; f = k.rsplit('|', 1)[1]
    try: en = open(f'/tmp/E1/pages/{p}.txt').read(); la = open(f'/tmp/E1/pages/{p}.la').read()
    except FileNotFoundError: continue
    LE = segs(en, r'Collect|Secret|Post\s*comm\w*|Prayer', None); LL = segs(la, r'Oratio|Secreta|Post\s*comm\w*', None)
    te = [s for s in LE if re.match(TYP_E[f], s['lab'])]; tl = [s for s in LL if re.match(TYP_L[f], s['lab'])]
    mylat = F(cur(k)[0])[:200]
    sc = [difflib.SequenceMatcher(None, mylat, F(join(s['lines']))[:200], autojunk=False).ratio() for s in tl]
    if not sc or not te: res[k] = {'p': p, 'flag': 'no-seg', 'n': (len(te), len(tl))}; continue
    o = max(range(len(sc)), key=lambda i: sc[i])
    flag = [] if len(te) == len(tl) else ['count %d/%d' % (len(te), len(tl))]
    if o >= len(te): res[k] = {'p': p, 'flag': 'ord'}; continue
    t = join(te[o]['lines'])
    if not END.search(t):
        try:
            nx = open(f'/tmp/E1/pages/{p + 1}.txt').read().split('\n'); cont = []
            for l in nx:
                if re.match(r'^\W{0,3}(Collect|Secret|Post\s*comm\w*|Prayer|Office|Epistle|Gospel|Lesson|Gradual|Offertory|Communion|MEMORY)\b', l): break
                cont.append(l)
            cont = [l for l in cont if not re.match(r'^\s*\d+\s|^\s*[A-Z ]{8,}\s*\d*\s*$', l)]
            t = join([t] + cont); flag.append('cont')
        except FileNotFoundError: flag.append('nocont')
    m = END.search(t)
    if m: t = t[:m.end()]
    else: flag.append('noend')
    res[k] = {'p': p, 'en': t, 'flag': flag, 'score': round(sc[o], 2), 'la': join(tl[o]['lines'])}
json.dump(res, open('/tmp/E1/picked.json', 'w'), ensure_ascii=False, indent=0)
for k, r in res.items(): print(k.split('|', 1)[1][:40], r['p'], r.get('flag'), r.get('score'), '|', (r.get('en') or '')[:150])
