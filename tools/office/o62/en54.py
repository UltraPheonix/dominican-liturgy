"""en54.py: the English of a Latin line from the checked Offices of 1954 and 1909 (data/office, data/office1909), and their hymns by the first words.
of(latin) -> English or ''; hymn(first words) -> [(strophe, English)] in the spelling of 1962."""
import json, glob, os, re, unicodedata, pickle, collections
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); CACHE = '/tmp/w62/en54.pkl'; T = None; H = None
def f(t): return re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'<[^>]*>|⟦\w*⟧|⟨\w+⟩', '', t).lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')) if not unicodedata.combining(c)).replace('j', 'i').replace('y', 'i'))
def strip(t): return re.sub(r'^(\s|⟦\w*⟧|<r>[^<]*</r>|\* |℣\.|℟\.)+', '', t).strip()
def load():
    global T, H
    if T is not None: return
    src = [p for o in ('office', 'office1909') for p in [ROOT + '/data/%s/common.json' % o] + sorted(glob.glob(ROOT + '/data/%s/202*/*.json' % o))]
    if os.path.exists(CACHE) and os.path.getmtime(CACHE) > max(os.path.getmtime(p) for p in src): T, H = pickle.load(open(CACHE, 'rb')); return
    T, H = {}, collections.OrderedDict(); C = {}
    for p in src:
        J = json.load(open(p, encoding='utf-8'))
        if p.endswith('common.json'): C = J.get('b', J); continue
        B = J.get('b') or {}; seen = set()
        for R in J['h'].values():
            for r in R:
                if len(r) < 2 or r[0] in seen: continue
                seen.add(r[0]); A, E = (B.get(r[0]) or C.get(r[0]) or '').split('\n'), (B.get(r[1]) or C.get(r[1]) or '').split('\n')
                if len(A) != len(E): continue
                for a, e in zip(A, E):
                    k = f(strip(a))
                    if len(k) > 5 and strip(e) and f(strip(e)) != k: T.setdefault(k, strip(e)); T.setdefault(re.sub('allelu(i)?a+$', '', k) if 0 else k, strip(e))
                for a, e in zip(A, E):   # a lesson without "Tu autem"
                    if re.search(r'Tu autem,? Dómine,? miserére nostri\.?$', a): T.setdefault(f(re.sub(r'\s*Tu autem,? Dómine,? miserére nostri\.?$', '', strip(a))), re.sub(r'\s*But thou, O Lord, have mercy (up)?on us\.?$', '', strip(e)))
                for a, e in zip(A, E):   # a prayer without its conclusion
                    m = re.match(r'^(.{60,}?[.:]) (Per (eúndem )?(Christum|Dóminum)|Qui (tecum )?viv)', strip(a)); q = re.match(r'^(.{60,})(?:[.:;,]) (Through (the same |our |Christ|him)|[Ww]ho (with thee )?liv)', strip(e))
                    if m and q: T.setdefault(f(m[1]), q[1] + '.')
                for a, e in zip(A, E):   # the halves at the star
                    if a.count(' * ') == 1 and e.count(' * ') == 1 and '§' not in a:
                        for x, y in zip(strip(a).split(' * '), strip(e).split(' * ')):
                            if len(f(x)) > 5: T.setdefault(f(x), y[:1].upper() + y[1:])
                if A[0].startswith('<h>Hymnus'):
                    S = [(strip(a), strip(e)) for a, e in zip(A[1:], E[1:]) if '<br>' in a]
                    if S: H.setdefault(f(S[0][0])[:26], S)
    os.makedirs('/tmp/w62', exist_ok=True); pickle.dump((T, H), open(CACHE, 'wb'))
def of(la):
    load(); return T.get(f(strip(la)), '')
def hymn(first, i62=lambda t: t):
    load(); k = f(first); q = [v for x, v in H.items() if x.startswith(k[:26])]
    if not q: raise SystemExit('no hymn: ' + first)
    return [(i62(a), e) for a, e in q[0]]
def strophe(la, lim=.7):
    """a strophe whose words differ a little in the older Offices: the nearest one that begins alike"""
    import difflib
    load(); k = f(la)
    if k in T: return T[k]
    best = max(((difflib.SequenceMatcher(None, k, q, autojunk=False).ratio(), q) for q in T if q[:7] == k[:7] and abs(len(q) - len(k)) < .3 * len(k)), default=(0, ''))
    if best[0] < lim: return ''
    NEAR[la] = (round(best[0], 2), T[best[1]]); return T[best[1]]
NEAR = {}
