#!/usr/bin/env python3
"""Duet's English into the finished days: python3 tools/office/en_in.py 1954|1909 [OLD_en24.json]   (a second run changes nothing)
Only the English column is touched: a line "English in preparation" takes the English filed in tools/office/b24/en24.json for the same Latin
line; a line whose filed English was changed since OLD takes the new one. What is still without English is written, one entry for each
distinct line, the commonest first, to tools/office/en_todo.json: the work list for the next pull request."""
import collections, glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R + '/tools/office/b24')
import finish24 as F
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; PREP = F.PREP
PRE = re.compile(r'^(?:⟦\w*⟧)*(?:<n>(?=.)|<h>(?=.)|<r>[^<]*</r> (?=.)|<r>(?=.))?')
def key(la):
    b = re.sub(r'⟦\w*⟧', '', la); kind = 'h' if b.startswith('<h>') else 'n' if b.startswith('<n>') else 'r' if re.match(r'^<r>[^<]*</r>$', b) else 't'
    if kind == 't': b = re.sub(r'^<r>[^<]*</r> ?', '', b)
    return kind, re.sub(r'\s+', ' ', re.sub(r'<br> ?', ' ', re.sub(r'\s*⟨\w+⟩|</?[nhrc]>', '', b))).strip()
def dress(la, en):
    """the marks of the Latin line round the English"""
    f = re.match(r'^(?:⟦\w*⟧)*', la).group(0); b = la[len(f):]; n = re.search(r' ⟨\w+⟩(?=</n>$)', b); n = n.group(0) if n else ''
    for t in 'hn':
        if b.startswith('<%s>' % t): return '%s<%s>%s%s</%s>' % (f, t, en, n, t)
    if re.match(r'^<r>[^<]*</r>$', b): return f + '<r>%s</r>' % en
    m = re.match(r'^<r>[^<]*</r> ', b); return f + (m.group(0) if m else '') + en
LA_W = re.compile(r'\b(et|est|quod|sunt|cum|nobis|Dómin\w*|Deus|autem|enim|tuam|tuum|meus|super|ejus|qui|quæ|ad|de)\b')
EN_W = re.compile(r'\b(the|and|of|to|thy|thee|our|is|in|with|for|unto|he|his)\b')
def latin_en(la, en):
    """a line of the English column that is Latin: a text line of the Latin cell's kind, with Latin words and almost no English ones"""
    if en == la and False: return False
    if PREP in en or en.lstrip('⟦').startswith(('<n>', '<h>')) or re.match(r'^(?:⟦\w*⟧)*<n>', en): return False
    t = re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩|§\S+', '', en).strip()
    if len(t) < 25 or la.lstrip('⟦').startswith('<n>'): return False
    return len(LA_W.findall(t)) >= 3 and len(EN_W.findall(t)) <= 1
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = R + '/data/office' + ('1909' if rite == '1909' else ''); cp = base + '/common.json'
    old = json.load(open(sys.argv[2], encoding='utf-8'))['lines'] if len(sys.argv) > 2 else {}; F.en24('x'); NEW = F.E24
    chg = {old[k]['en']: NEW[k]['en'] for k in old if k in NEW and old[k]['en'] != NEW[k]['en']}; C = json.load(open(cp, encoding='utf-8')) if rite == '1909' else {}
    new = dict(C); n = c = r_ = 0; nl = set(); left = {}; N = collections.Counter(); files = sorted(glob.glob(base + '/20??/*.json')); EDGE = re.compile(r'^((?:⟦\w*⟧)*(?:<[nhr]>(?:(?:[℣℟]|Ant)\.</r> )?)?)(.*?)(</[nhr]>)?$')
    for f in files:
        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = False
        if rite == '1954' and not d.get('fin'): continue
        for h, rows in d['h'].items():
            for r in rows:
                if len(r) < 2 or not r[1]: continue
                la, en = B.get(r[0]) or C.get(r[0], ''), B.get(r[1]) or C.get(r[1], ''); A, E = la.split('\n'), en.split('\n')
                if len(A) != len(E): continue
                G = list(E)
                for i, (x, y) in enumerate(zip(A, E)):
                    if latin_en(x, y): y = G[i] = dress(x, PREP)          # Latin left in the English column (Joseph 18 Dec 2026): filled below, or "in preparation"
                    if PREP in y:
                        e = F.en24(re.sub(r' ⟨\w+⟩', '', x))
                        if e: G[i] = F.put_star(x, dress(x, re.sub(r'^<r>(?:[℣℟]|Ant)\.</r> ', '', e))); n += 1
                        elif re.search(r'\d', x) and F.en24(re.sub(r' ⟨\w+⟩', '', x), False): nl.add(key(x))
                    elif re.search(r'\d', x) and F.en24(re.sub(r' ⟨\w+⟩', '', x)) != F.en24(re.sub(r' ⟨\w+⟩', '', x), False) and \
                            y == F.put_star(x, dress(x, re.sub(r'^<r>(?:[℣℟]|Ant)\.</r> ', '', F.en24(re.sub(r' ⟨\w+⟩', '', x), False)))):
                        # filled before the numbers were carried (finish24.renumber): the same English with this line's own numbers
                        e = F.en24(re.sub(r' ⟨\w+⟩', '', x)); r_ += 1                    # none if its numbers cannot be carried: back on the work list
                        G[i] = F.put_star(x, dress(x, re.sub(r'^<r>(?:[℣℟]|Ant)\.</r> ', '', e))) if e else dress(x, PREP)
                    elif chg:
                        m = EDGE.match(y)
                        if m and m.group(2) in chg: G[i] = m.group(1) + chg[m.group(2)] + (m.group(3) or ''); c += G[i] != y
                if any(PREP in y for y in G) and any('℟.' in x for x in A): G = [e for _, e in F.en_resp(list(zip(A, G)))]
                for i, (x, y) in enumerate(zip(A, G)):                                     # no star the Latin has not; a label stays a label
                    if PREP in y or not x.startswith(('<r>', '⟦')): continue
                    if ' * ' in x and '*' not in y and x.startswith('<r>Ant.'): G[i] = F.put_star(x, y)
                    elif ' * ' in y and '*' not in x: G[i] = y.replace(' * ', ' ', 1)
                    elif re.match(r'^<r>[^<]*</r>$', x) and re.match(r'^[^<>]+$', y): G[i] = '<r>%s</r>' % y
                for x, y in zip(A, G):
                    if PREP in y:
                        k = key(x); N[k] += 1
                        if k not in left or f < left[k][0]: left[k] = (f, h)
                if G != E: t = '\n'.join(G); j = hid('en' + t); r[1] = j; (new if rite == '1909' else B)[j] = t; ch = True
        if ch:
            if rite == '1954': use = {x for rows in d['h'].values() for r in rows for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909':
        use = {'_fin'}
        for f in files:
            for rows in json.load(open(f, encoding='utf-8'))['h'].values(): use |= {x for r in rows for x in r if x}
        json.dump({k: v for k, v in new.items() if k in use}, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    p = R + '/tools/office/en_todo.json'; T = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    T[rite] = [{'kind': k[0], 'la': k[1], 'n': N[k], 'first': left[k][0][-15:-5].replace('/', '-') if left[k][0][-15:-11].isdigit() else left[k][0][-10:-5], 'hour': left[k][1]} for k in sorted(N, key=lambda k: (-N[k], k))]
    json.dump(T, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('en_in %s: %d lines filled, %d changed, %d corrected for their numbers; still without English: %d distinct lines, %d places' % (rite, n, c, r_, len(N), sum(N.values())))
    if nl: print('  %d of them have English filed under Latin with other numbers, which cannot be carried over: they need English of their own' % len(nl))
if __name__ == '__main__': main()
