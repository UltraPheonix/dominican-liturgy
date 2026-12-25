#!/usr/bin/env python3
"""The texts of the Office where the page finds them fastest (25 Dec 2026).

data/office1909/common.json had grown to 18 MB (4.7 MB on the wire): whoever opened the Office of 1909 loaded every text of the year before
the first word stood on the page, and half of the texts no day used any more. Now a text that stands on up to K days lies in the files of those
days ('b'), as in the Office of 1954; common.json keeps what many days share.

    python3 tools/office/pack.py 1909 --unpack    all texts back into common.json: the form in which the tools of 1909 write (first step of after.sh 1909)
    python3 tools/office/pack.py 1909             the form of the site (last step of after.sh 1909)
    python3 tools/office/pack.py 1954             takes out of common.json and the psalter files what no day uses, and puts into common.json the texts
                                                  that stand on more than K54 days (25 Dec 2026: every day carried the endings, the Salve and the rubrics
                                                  of the Hours again, 45 KB a day; now 31). They are listed under "packed" in common.json
    python3 tools/office/pack.py 1954 --unpack    those texts back into the days: the form in which the tools of 1954 write (first step of after.sh 1954)
A text is found by its number in the day's own 'b' first, then in common.json (js/office.js blockText): nothing on the page changes.
--check COMMIT: every row of every day, resolved, against the same rows of COMMIT."""
import collections, glob, json, os, re, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); K = 12; K54 = 60
def dump(p, o): open(p, 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
ref = lambda x: re.sub(r'^@x:([^:]+):\w+$', r'\1', x) if isinstance(x, str) else x      # (a text said with another ending: js/office.js xform)
def ids(o):
    if isinstance(o, str): yield ref(o)
    elif isinstance(o, list):
        for x in o: yield from ids(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from ids(x)
def files(base): return sorted(glob.glob(base + '/202*/*.json'))
def used(d, known):
    """the numbers of the texts of a day: in its rows, and anywhere else in the file where a number of a text stands"""
    return {x for k, v in d.items() if k not in ('b', 'k') for x in ids(v) if x in known}
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = R + '/data/office' + ('1909' if rite == '1909' else ''); cp = base + '/common.json'
    C = json.load(open(cp, encoding='utf-8')); meta = {k: v for k, v in C.items() if not isinstance(v, str)}; T = {k: v for k, v in C.items() if isinstance(v, str)}
    if '--check' in sys.argv: return check(rite, base, sys.argv[sys.argv.index('--check') + 1])
    if rite == '1954' and '--unpack' in sys.argv:
        back = [x for x in meta.pop('packed', []) if x in T]; n = 0
        for f in files(base) if back else []:
            d = json.load(open(f, encoding='utf-8')); B = d.setdefault('b', {}); add = [x for x in back if x not in B and x in used(d, set(back))]
            if add: B.update({x: T[x] for x in add}); n += len(add); dump(f, d)
        dump(cp, {**meta, **{k: v for k, v in T.items() if k not in back}}); print('unpacked 1954: %d texts into the days (%d places)' % (len(back), n)); return
    if rite == '1954':
        meta.pop('packed', None); use = set(); psal = set()
        for f in files(base):
            d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; u = used(d, set(B) | set(T)); use |= {x for x in u if x not in B}
            for x in u: psal |= set(re.findall(r'^§([\w.]+)', B.get(x) or T[x], re.M))
        n = len(T); T = {k: v for k, v in T.items() if k in use}; m = k0 = 0
        D = {f: json.load(open(f, encoding='utf-8')) for f in files(base)}; cnt = collections.Counter(); txt = {}
        for d in D.values():
            B = d.get('b') or {}
            for x in used(d, set(B)): cnt[x] += 1; txt.setdefault(x, set()).add(B[x])
        many = sorted(x for x in cnt if cnt[x] > K54 and len(txt[x]) == 1 and T.get(x, next(iter(txt[x]))) in txt[x]); old = set(T)
        for f, d in D.items():
            B = d.get('b') or {}; cut = [x for x in many if x in B]
            if cut:
                for x in cut: del B[x]
                dump(f, d)
        T.update({x: next(iter(txt[x])) for x in many}); dump(cp, {**meta, 'packed': [x for x in many if x not in old], **T})
        for f in glob.glob(base + '/psalter/[0-9][0-9].json'):
            P = json.load(open(f, encoding='utf-8')); Q = {k: v for k, v in P.items() if k in psal}; k0 += len(P); m += len(Q)
            if len(Q) != len(P): dump(f, Q)
        print('pack 1954: common.json %d texts (of %d); psalter %d (of %d)' % (len(T), n, m, k0)); return
    D = {f: json.load(open(f, encoding='utf-8')) for f in files(base)}; new = dict(T)
    for d in D.values(): new.update(d.get('b') or {})
    if '--unpack' in sys.argv:
        for f, d in D.items():
            if d.get('b'): d['b'] = {}; dump(f, d)
        dump(cp, {**meta, **new}); print('unpacked: %d texts in common.json' % len(new)); return
    U = {f: used(d, new) for f, d in D.items()}; n = collections.Counter(x for u in U.values() for x in u)
    for f, d in D.items(): d['b'] = {x: new[x] for x in new if x in U[f] and n[x] <= K}; dump(f, d)
    top = {k: v for k, v in new.items() if n[k] > K}; dump(cp, {**meta, **top})
    print('packed: common.json %d texts, %d KB (of %d texts; %d no day uses)' % (len(top), os.path.getsize(cp) // 1024, len(new), sum(not n[k] for k in new)))
def check(rite, base, commit):
    rel = os.path.relpath(base, R); show = lambda p: json.loads(subprocess.run(['git', '-C', R, 'show', commit + ':' + p], capture_output=True).stdout)
    A = show(rel + '/common.json'); B = json.load(open(base + '/common.json', encoding='utf-8')); bad = n = 0; SA = {}; SB = {}
    def text(x, d, C, S, old):
        t = (d.get('b') or {}).get(ref(x)) or C.get(ref(x))
        if t is None: return ('none', x)
        def psalm(m):
            s = m[1].split('.')[0]
            if s not in S: S[s] = show(rel + '/psalter/' + s + '.json') if old else json.load(open(base + '/psalter/' + s + '.json', encoding='utf-8'))
            return str(S[s].get(m[1], 'NONE ' + m[1]))
        return re.sub(r'^§([\w.]+)', psalm, t, flags=re.M)
    for f in files(base):
        a = show(os.path.relpath(f, R)); b = json.load(open(f, encoding='utf-8'))
        for k in set(a) | set(b):
            if k not in ('b', 'k', 'h') and a.get(k) != b.get(k): bad += 1; print('differs', f[-15:], k)
        for h in a['h']:
            for r, s in zip(a['h'][h], b['h'][h]):
                n += 1
                if r != s or [text(x, a, A, SA, 1) for x in r if isinstance(x, str)] != [text(x, b, B, SB, 0) for x in s if isinstance(x, str)]: bad += 1; print('differs', f[-15:], h, r)
            if len(a['h'][h]) != len(b['h'][h]): bad += 1
    print('check %s against %s: %d rows, %d differ' % (rite, commit, n, bad)); sys.exit(1 if bad else 0)
main()
