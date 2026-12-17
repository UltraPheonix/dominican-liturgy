#!/usr/bin/env python3
"""The reading of the Martyrology of 1925 set against another edition's text, as a check of the reading only (no text comes from it): where the
two readers' word is unknown and the other edition has the same word but for a letter or a sign, that is the printed word; what is left goes on the
list to be read by eye on the page: python3 check25.py -> /tmp/m25/days2.json, /tmp/m25/eye.json"""
import collections, difflib, glob, json, os, re, sys
sys.argv = [sys.argv[0], '/tmp/m25/vision_martyrologium_1925', '/tmp/m25/t', 'x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import read25 as S
R = S.R; D = json.load(open('/tmp/m25/days.json')); A = {}
import datetime
for f in sorted(glob.glob(R + '/tools/office/b24/orig/20??/*.json')):
    d = json.load(open(f)); B = d.get('b') or {}; k = (datetime.date.fromisoformat(f[-15:-5].replace('/', '-')) + datetime.timedelta(1)).strftime('%m-%d')
    for r in d['h'].get('Prima', []):
        a = B.get(r[0], '')
        if a.startswith('<h>Martyrologium'): A[k] = re.sub(r'<h>(.)</h>|<c>(.)</c>', lambda m: m.group(1) or m.group(2), a.split('\n', 2)[2])
j2 = lambda w: w.lower().replace('j', 'i').replace('v', 'u')
bare = lambda w: re.sub('[^a-z]', '', S.nfd(j2(w).replace('æ', 'e').replace('ǽ', 'e').replace('œ', 'e')))
def jspell(o, w):
    """the other edition's i written j where this book writes it"""
    o = re.sub(r'\bI(?=[aeouáéóúæǽ])', 'J', re.sub(r'\bi(?=[aeouáéóúæǽ])', 'j', o)); return re.sub(r'(?<=[aeiouáéíóúæǽ])i(?=[aeouáéóúæǽ])', 'j', re.sub(r'(?<=[bdn])i(?=[aeouáéóúæǽ])(?=\w+)', lambda m: 'j' if m.group(0) and 'j' in w else 'i', o))
L = lambda w: S.LEX[w.lower().replace('ǽ', 'æ')]
lev = lambda a, b: sum(max(i2 - i1, j2_ - j1) for op, i1, i2, j1, j2_ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal')
eye, fixed, out = [], collections.Counter(), {}
for k, e in D.items():
    paras = []; mine = []
    for pi, p in enumerate(e['paras']): mine += [(pi, w) for w in p.split()]
    W = [re.sub(r'^\W+|\W+$', '', w) for _, w in mine]; O_ = re.findall(r'[^\W\d_]+', re.sub(r'<[^>]+>|\n', ' ', A.get(k, ''))); res = list(W)
    sm = difflib.SequenceMatcher(None, [bare(w) for w in W], [bare(w) for w in O_], autojunk=False); n = 0
    for op, i1, i2, j1, j2_ in sm.get_opcodes():
        n += (i2 - i1) if op == 'equal' else 0
        if op == 'insert' and i1 not in (0, len(W)) and j2_ - j1 < 4: eye.append([k, 'missing?', ' '.join(W[max(0, i1 - 3):i1]), ' '.join(O_[j1:j2_]), ' '.join(W[i1:i1 + 3])])
        for x in range(i1, i2):
            w = W[x]; o = None
            if op == 'equal': o = O_[j1 + x - i1]
            elif op == 'replace' and i2 - i1 == j2_ - j1: o = O_[j1 + x - i1]
            if not w: continue
            if o:
                o2 = jspell(o, w); o2 = o2[0].upper() + o2[1:] if w[0].isupper() else o2
                if o2.replace('j', 'i') == w.replace('j', 'i'): continue
                if op == 'equal' and not L(w) or op == 'equal' and ('æ' in o2 or 'ǽ' in o2 or 'œ' in o2) and not re.search('[æǽœ]', w): res[x] = o2; fixed['signs'] += 1; continue
                if op != 'equal' and not L(w) and lev(bare(w), bare(o)) <= 2 and len(w) > 4: res[x] = o2; fixed['letters %s>%s' % (w, o2)] += 1; continue
            if op == 'equal': continue
            if not L(w) and not (w[0].isupper() and re.search('[áéíóúýæǽ]', w) and not re.search(r'[^\wÀ-ž]', w)): eye.append([k, w, ' '.join(W[max(0, x - 3):x]), o or '', ' '.join(W[x + 1:x + 4])])
    cur = {}
    for (pi, raw), w, r in zip(mine, W, res): cur.setdefault(pi, []).append(raw.replace(w, r, 1) if w else raw)
    out[k] = dict(e, paras=[' '.join(v) for v in cur.values()], share=round(n / max(1, len(W)), 2))
json.dump(out, open('/tmp/m25/days2.json', 'w'), ensure_ascii=False, indent=0); json.dump(eye, open('/tmp/m25/eye.json', 'w'), ensure_ascii=False)
print('signs', fixed.pop('signs', 0), 'letters', sum(fixed.values()), 'to read by eye', len(eye)); print(list(fixed)[:80])
print(sorted((v['share'], k) for k, v in out.items())[:25])
import random; random.seed(2); print(random.sample(eye, 50))
