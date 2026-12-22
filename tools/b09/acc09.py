"""Words of the 1909 texts set right as the page has them, for texts that stand in other people's files: tables '_words' ([old, new, page], an exact phrase) and
'_accents' ({form without its accent: form}) of fix/r2_rules.json.  acc(t) is used by build.py (put), fill09.py, fills09.py and for the keys of en09.py.
The book accents every word of three syllables and more in its lessons, verses and hymns (the i-accents are hardly to be told from the dot in the scan, so the
reading often dropped them); it does not in headings and rubrics, nor in the Constitutions: a line is touched only when more of its long words bear an accent than do not.
The phrases of the texts said every day (Te Deum, Glória Patri, the Invitatory ...) are in 'texts' of fix/psalter_words09.json, with their pages.
  python3 tools/b09/acc09.py     the exact phrases put into the finished days (tools/office/after.sh 1909; a second run changes nothing)"""
import glob, hashlib, json, os, re
_R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'r2_rules.json'), encoding='utf-8'))
WORDS = [(a, b) for a, b, *_ in _R.get('_words', []) + json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'psalter_words09.json'), encoding='utf-8'))['texts'] if a]; ACC = {k: v for k, v in _R.get('_accents', {}).items() if k != '_about'}
_RX = re.compile(r'(?<![\wáéíóúýǽ])(%s)(?![\wáéíóúýǽ])' % '|'.join(sorted(map(re.escape, ACC), key=len, reverse=True))) if ACC else None
_CAP = [(re.compile(r'<c>%s</c>%s(?![\wáéíóúýǽ])' % (k[0], k[1:])), '<c>%s</c>%s' % (v[0], v[1:])) for k, v in ACC.items() if k[0].isupper()]      # the first word of a piece, its initial large
_TAG = re.compile(r'(<[nr]>.*?</[nr]>|<h>[^<]{2,}</h>)')
def _line(x):
    if x.startswith('<c>') or '⟧<c>' in x:
        for a, b in _CAP: x = a.sub(b, x)
    if not _RX or not _RX.search(x): return x
    P = _TAG.split(x); T = ' '.join(re.sub(r'<[^>]+>', '', p) for p in P[::2]); W = re.findall(r'[a-zæœáéíóúýǽ]{5,}', T)
    y = sum(bool(re.search('[áéíóúýǽ]', w)) for w in W); n = sum(len(re.findall('[aeiouyæœ]+', w)) >= 3 and not re.search('[áéíóúýǽæœ]', w) for w in W)
    if y <= n - len(_RX.findall(T)): return x
    return ''.join(p if i % 2 else _RX.sub(lambda m: ACC[m.group(1)], p) for i, p in enumerate(P))
def acc(t):
    if not t: return t
    for a, b in WORDS:
        if a in t: t = t.replace(a, b)
    return '\n'.join(_line(x) for x in t.split('\n')) if _RX else t
def main():
    base = os.environ.get('D9') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'office1909'); cp = base + '/common.json'
    C = json.load(open(cp, encoding='utf-8')); new = {}; use = set(); n = days = 0; done = {}      # new: {id that stood in common.json: the id now}
    for f in sorted(glob.glob(base + '/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = {}
        for rows in d['h'].values():
            for r in rows:
                a = B.get(r[0]) or C.get(r[0], ''); w = done.get(a)
                if w is None:
                    w = a
                    for x, y in WORDS: w = w.replace(x, y) if x in w else w
                    done[a] = w
                if w != a:
                    i = hashlib.sha1(w.encode('utf-8')).hexdigest()[:10]; ch[r[0]] = i; n += 1
                    if r[0] not in B: new[r[0]] = i; C[i] = w
                    else: B[i] = w
                    if len(r) > 1 and r[1] == r[0]: r[1] = i
                    r[0] = i
        ids = {x for rows in d['h'].values() for r in rows for x in r if x}; use |= ids
        if ch:
            for k in ch:
                if k in B and k not in ids: del B[k]
            days += 1; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if new:
        for k in new:
            if k not in use: C.pop(k, None)
        json.dump(C, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('acc09: %d pieces, %d days' % (n, days))
if __name__ == '__main__': main()
