# Where the reader and GregoBase disagree: for each piece found (best window), the kinds of difference, counted.
import json, re, difflib, collections
exec(open('omr_eval.py').read().split('rows = []')[0])
R = json.load(open('omr_eval.json'))
subs = collections.Counter(); ins = collections.Counter(); dels = collections.Counter(); ex = []
for r in R:
    if r['ok'] < 0.6 * r['n']: continue
    x = [x for x in GB if x['source'] == r['src'] and x['page'] == r['page'] and x['incipit'] == r['inc']][0]
    want = gbnotes(x['gabc']); i = int(r['page']) + r['off']
    pages = [(k, page_notes(r['src'], k)) for k in range(i - 1, i + 4)]
    page = ''.join(p for _, p in pages)
    m = difflib.SequenceMatcher(None, page, want, autojunk=False)
    bl = [b for b in m.get_matching_blocks() if b.size >= 5]
    if not bl: continue
    lo = max(0, bl[0].a - bl[0].b); hi = min(len(page), bl[-1].a + (len(want) - bl[-1].b))
    seg = page[lo:hi]
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, seg, want, autojunk=False).get_opcodes():
        if op == 'replace' and a2 - a1 == b2 - b1:
            for u, v in zip(seg[a1:a2], want[b1:b2]): subs[(u, v, ord(u) - ord(v))] += 1
        elif op == 'replace': ex.append((r['page'], r['inc'][:20], 'read', seg[a1:a2], 'book', want[b1:b2], want[max(0, b1 - 5):b1]))
        elif op == 'insert': dels[want[b1:b2] if len(want[b1:b2]) < 4 else 'long'] += 1; ex.append((r['page'], r['inc'][:20], 'missed', want[b1:b2], 'after', want[max(0, b1 - 5):b1]))
        elif op == 'delete': ins[seg[a1:a2] if a2 - a1 < 4 else 'long'] += 1; ex.append((r['page'], r['inc'][:20], 'extra', seg[a1:a2], 'after', want[max(0, b1 - 5):b1]))
off = collections.Counter(); [off.__setitem__(d, off[d] + n) for (u, v, d), n in subs.items()]
print('substitutions by step (read - book):', sorted(off.items()))
print('missed notes:', dels.most_common(10)); print('extra notes:', ins.most_common(10))
for e in ex[:40]: print(e)
