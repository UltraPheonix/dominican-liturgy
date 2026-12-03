#!/usr/bin/env python3
"""Accent a Latin OCR text from the 1924 Breviary with the accented spellings found in the site's Office and Missal data.
The page is the authority: the eye-check confirms every accent (the 1924 print accents words of three syllables and more,
has æ/œ without accent and no accent on a capital initial)."""
import json, glob, re, os, unicodedata, collections, pickle
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
CACHE = '/tmp/b24_accdict.pkl'
def bare(w):
    w = unicodedata.normalize('NFD', w); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return unicodedata.normalize('NFC', w)
def norm(w):   # key: lower, no accents, j->i, ǽ->æ
    return bare(w.replace('ǽ', 'æ').replace('Ǽ', 'Æ')).lower().replace('j', 'i')
def build():
    cnt = collections.defaultdict(collections.Counter)
    texts = []
    for f in glob.glob(REPO + '/data/office/20*/*.json') + [REPO + '/data/office/common.json']:
        d = json.load(open(f, encoding='utf-8'))
        texts += list((d.get('b') or d).values()) if isinstance(d, dict) else []
    for f in glob.glob(REPO + '/data/office/psalter/*.json'):
        j = json.load(open(f, encoding='utf-8'))
        texts += list(j.values()) if isinstance(j, dict) else [x for x in j if isinstance(x, str)]
    for t in texts:
        if not isinstance(t, str): continue
        for w in re.findall(r"[A-Za-zÀ-ÿæœǽÆŒ]+", re.sub(r'<[^>]+>', ' ', t)):
            if not re.search(r'[áéíóúýǽ]', w): 
                if len(w) > 3: cnt[norm(w)][w.lower()] += 1
                continue
            cnt[norm(w)][w.lower().replace('ǽ', 'æ')] += 1
    best = {}
    for k, c in cnt.items():
        acc = [(n, w) for w, n in c.items() if re.search(r'[áéíóúý]', w)]
        plain = sum(n for w, n in c.items() if not re.search(r'[áéíóúý]', w))
        if acc:
            n, w = max(acc)
            if n >= plain: best[k] = w
    pickle.dump(best, open(CACHE, 'wb'))
    return best
D = pickle.load(open(CACHE, 'rb')) if os.path.exists(CACHE) else build()
def accent_word(w):
    a = D.get(norm(w))
    if not a: return w
    # keep the OCR's letters (u/v, i/j, case) and only add the accent marks of the dictionary form
    out = []; ai = 0
    al = list(a)
    for i, ch in enumerate(w):
        if i < len(al) and bare(al[i]).lower().replace('j', 'i') == bare(ch).lower().replace('j', 'i') and al[i] != ch.lower() and re.match(r'[áéíóúý]', al[i]) and not (i == 0 and ch.isupper()):
            out.append(al[i] if ch.islower() else al[i].upper())
        else:
            out.append(ch)
    return ''.join(out)
def accent(t):
    return re.sub(r"[A-Za-zæœÆŒ]+", lambda m: accent_word(m.group(0)), t)
if __name__ == '__main__':
    import sys
    print(accent(sys.stdin.read()))
