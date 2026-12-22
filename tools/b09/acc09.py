"""Words of the 1909 texts set right as the page has them, for texts that stand in other people's files: tables '_words' ([old, new, page], an exact phrase) and
'_accents' ({form without its accent: form}) of fix/r2_rules.json.  acc(t) is used by build.py (put), fill09.py, fills09.py and for the keys of en09.py.
The book accents every word of three syllables and more in its lessons, verses and hymns (the i-accents are hardly to be told from the dot in the scan, so the
reading often dropped them); it does not in headings and rubrics, nor in the Constitutions: a line is touched only when more of its long words bear an accent than do not."""
import json, os, re
_R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'r2_rules.json'), encoding='utf-8'))
WORDS = [(a, b) for a, b, *_ in _R.get('_words', []) if a]; ACC = {k: v for k, v in _R.get('_accents', {}).items() if k != '_about'}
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
