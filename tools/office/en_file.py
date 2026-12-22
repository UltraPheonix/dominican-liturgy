#!/usr/bin/env python3
"""New English filed and old English corrected, both read by a second reader:
    python3 tools/office/en_file.py NEW.json FIXES.json BATCH       (then tools/office/en_in.py 1954 and 1909)
NEW: [{la, la_book?, en, kind: "published"|"AI", part, i}]: filed in tools/office/b24/en24.json under the Latin of the BOOK (la_book where the site's Latin is still damaged: the English
appears when the Latin is corrected). FIXES: [{la, old, new, why, kind}]: the filed entry and every line of both Offices that shows OLD beside that Latin. A second run changes nothing."""
import collections, glob, hashlib, json, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R + '/tools/office/b24')
import finish24 as F
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
bare = lambda s: re.sub(r'^(?:⟦\w*⟧)*(?:<r>[^<]*</r> (?=.))?', '', re.sub(r'\s*⟨\w+⟩', '', s)).strip()
def key(la):
    kind, x = F._e24body(re.sub(r' ⟨\w+⟩', '', la))
    return kind + '|' + re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
def body(la, en):
    """the English without the marks of the line (en_in.dress puts them back)"""
    e = re.sub(r'^(?:⟦\w*⟧)*', '', en); m = re.match(r'^<([hn])>(.*)</\1>$', e, re.S)
    if m: e = m.group(2)
    elif re.match(r'^<r>[^<]*</r>$', e): e = e[3:-4]
    else: e = re.sub(r'^<r>[^<]*</r> ?', '', e)
    return re.sub(r'\s*⟨\w+⟩$', '', e).strip()
def main(a):
    p = R + '/tools/office/b24/en24.json'; J = json.load(open(p, encoding='utf-8')); L = J['lines']; N = json.load(open(a[0], encoding='utf-8')); X = json.load(open(a[1], encoding='utf-8')); batch = a[2]
    st = collections.Counter()
    for r in N:
        la = r.get('la_book') or r['la']; k = key(la); en = body(la, r['en']); st['rows'] += 1
        if not en or k.endswith('|'): st['no key'] += 1; print('no key', r['part'], r['i'], la[:80]); continue
        o = L.get(k)
        if o and o['en'] == en: st['as filed'] += 1; continue
        if o and o.get('batch') != batch: st['replaced'] += 1; print('replaces', r['part'], r['i'], '|', la[:70], '|', o['en'][:70], '->', en[:70])
        elif o: st['twice'] += 1; print('two English for one Latin', r['part'], r['i'], '|', la[:60], '|', o['en'][:60], '//', en[:60]); continue
        L[k] = {'batch': batch, 'en': en, 'first': r.get('day', ''), 'kind': r['kind'], 'la': la, 'n': 1, 'src': ('published translation' if r['kind'] == 'published' else 'AI translation') + ', read by a second reader (22 Dec 2026)'}; st['filed'] += 1
    M = collections.defaultdict(dict)
    for x in X:
        k = key(x['la']); M[bare(x['la'])][body(x['la'], x['old'])] = body(x['la'], x['new']); o = L.get(k)
        if o and o['en'] == body(x['la'], x['old']): o['en'] = body(x['la'], x['new']); st['filed entry corrected'] += 1
        elif not o: L[k] = {'batch': batch, 'en': body(x['la'], x['new']), 'first': '', 'kind': x.get('kind', 'AI'), 'la': x['la'], 'n': 1, 'src': 'AI translation, corrected (22 Dec 2026)'}; st['correction filed'] += 1
        elif o['en'] != body(x['la'], x['new']): st['fix: other English filed'] += 1; print('fix, but filed otherwise:', x['la'][:60], '|', o['en'][:80])
    json.dump(J, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=False)
    # the lines of the days
    for rite in ('office', 'office1909'):
        cp = R + '/data/%s/common.json' % rite; C = json.load(open(cp, encoding='utf-8')); n = 0; days = 0
        for f in sorted(glob.glob(R + '/data/%s/20??/*.json' % rite)):
            d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = False
            for rows in d['h'].values():
                for r in rows:
                    if len(r) < 2 or not r[1]: continue
                    A = (B.get(r[0]) or C.get(r[0], '')).split('\n'); E = (B.get(r[1]) or C.get(r[1], '')).split('\n')
                    if len(A) != len(E): continue
                    G = [y.replace(body(x, y), M[bare(x)][body(x, y)], 1) if bare(x) in M and body(x, y) in M[bare(x)] else y for x, y in zip(A, E)]
                    if G != E: t = '\n'.join(G); j = hid('en' + t); r[1] = j; (C if rite == 'office1909' else B)[j] = t; n += sum(p != q for p, q in zip(G, E)); ch = True
            if ch:
                days += 1
                if rite == 'office': use = {x for rows in d['h'].values() for r in rows for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}
                json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        if n and rite == 'office1909': json.dump(C, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(rite, 'lines corrected', n, 'on', days, 'days')
    print(dict(st))
main(sys.argv[1:])
