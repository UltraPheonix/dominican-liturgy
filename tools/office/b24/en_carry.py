#!/usr/bin/env python3
"""After a correction of the Latin: the English filed in en24.json under the old reading is filed under the corrected line too, and the day
files are filled from it (17 Dec 2026).
    python3 tools/office/b24/en_carry.py [--dry]
A line "English in preparation" takes the English of the en24.json entry whose Latin is the same but for a corrected letter or two; the new entry says "from" which key it was carried. Only the English column is written."""
import json, os, re, sys, glob, difflib, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.join(HERE, '..', '..', '..')
import assemble24 as A
def parts(l):
    """(kind, label, body) as assemble24.english() splits a line"""
    m = re.match(r'^(<r>[^<]*</r> ?)?(.*)$', l); pre, body = m.group(1) or '', m.group(2)
    if body.startswith('<h>'): return 'h', '', body
    if not A.plainl(body): return ('r', '', l) if pre else (None, '', l)
    return ('n' if body.startswith('<n>') else 't'), pre, body
key = lambda k, b: k + '|' + A.plainl(re.sub(r'</?c>', '', b))
def near(a, b, caps):
    """1 when the two lines are word for word the same but for a letter or two in a word (or the space between two words); 0 otherwise. A
    name must be the same: the English of "beáti Mauri" is never that of "beáti Romuáldi" """
    for o, i, j, u, v in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if o == 'equal': continue
        x, y = a[i:j], b[u:v]
        if ''.join(x) == ''.join(y): continue
        if o != 'replace' or len(x) != len(y): return 0
        for p, q in zip(x, y):
            if difflib.SequenceMatcher(None, p, q, False).ratio() < 0.75 or abs(len(p) - len(q)) > 2: return 0
            if q in caps: return 0
    return 1
def main(a):
    J = json.load(open(A.EN24, encoding='utf-8')); L = J['lines']; ix = collections.defaultdict(list)
    sq = lambda k: k[:2] + re.sub(r'[^a-z]', '', k[2:])
    for k in L:
        s = sq(k); ix[s[:14]].append(k); ix['>' + s[:2] + s[-12:]].append(k)
    new = {}; miss = collections.Counter(); filled = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'data/office/202[67]/*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        if d.get('src') != 'b24a': continue
        ch = {}
        for h in d['h']:
            for r in d['h'][h]:
                if len(r) < 2 or r[1] in ch: continue
                la, en = d['b'].get(r[0], '').split('\n'), d['b'].get(r[1], '').split('\n')
                if len(la) != len(en): continue
                out = list(en)
                for i, (p, q) in enumerate(zip(la, en)):
                    if 'English in preparation' not in q: continue
                    kd, pre, body = parts(p)
                    if not kd: continue
                    k = key(kd, body)
                    if k not in L and k not in new:
                        caps = {A.plainl(w) for w in re.findall(r'(?<=[a-zæœáéíóúýǽ,] )[A-ZÆŒ]\w+', body)}
                        s = sq(k); c = [x for x in set(ix.get(s[:14], []) + ix.get('>' + s[:2] + s[-12:], [])) if abs(len(x) - len(k)) <= max(2, len(k) * 0.04)]
                        b = max(((near(x[2:].split(), k[2:].split(), caps), x) for x in c), default=(0, ''))
                        if b[0] >= 0.96 and len(s) > 14: new[k] = dict(L[b[1]], la=p, **{'from': b[1]})
                    e = L.get(k) or new.get(k)
                    if not e: miss[k] += 1; continue
                    t = e['en']; m = re.match(r'^<c>(.)</c>', body)
                    if kd == 't' and m and t[:1].isalpha(): t = '<c>%s</c>%s' % (t[0], t[1:])
                    out[i] = {'h': '<h>%s</h>', 'r': '<r>%s</r>', 'n': '<n>%s</n>', 't': '%s'}[kd] % t if kd != 't' else pre + t
                    if kd == 'n': out[i] = pre + out[i]
                    filled += 1
                if out != en: ch[r[1]] = '\n'.join(out)
        if ch and '--dry' not in a:
            d['b'].update(ch); open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    print('%d places filled; %d lines carried to the corrected Latin; %d lines still without English (%d places)' % (filled, len(new), len(miss), sum(miss.values())))
    if '-v' in a:
        for k, e in list(new.items())[:40]: print(k[:90], '<-', e['from'][:90])
    if new and '--dry' not in a: L.update(new); json.dump(J, open(A.EN24, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__': main(sys.argv[1:])
