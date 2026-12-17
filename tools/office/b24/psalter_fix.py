"""psalter_fix.py : the machine reading of the 1924 Psalter corrected against the page (17 Dec 2026).

Three witnesses were compared word by word: the machine reading (psalms24.json), the second reading (Vision) of the same page, and Divinum
Officium's psalter; every word that differed was then read on the page image. What the book prints is kept, also where it leaves an accent
out ("percussisti", "opera") or sets one too many ("óves", "vía"); a misprint of the book is corrected only with its note.

fix/psalter_words.json: [[part, verse index, reading, what the page prints, pdf page, (note)]]. The ids of the psalm parts do not change.
Run after psalter24.py (it changes nothing when the text is already right)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

def main():
    fp = os.path.join(HERE, 'psalms24.json')
    P = json.load(open(fp, encoding='utf-8')); n = same = 0; done = set()
    for x in json.load(open(os.path.join(HERE, 'fix', 'psalter_words.json'), encoding='utf-8')):
        key, i, a, b = x[:4]; v = P[key]['verses'][i]
        wd = ' † ' not in b          # a word is matched whole; a sign of the flex with some letters before and after it
        rx = re.compile((r'(?<![^\W\d_])' if wd and a[0].isalpha() else '') + re.escape(a) + (r'(?![^\W\d_])' if wd and a[-1].isalpha() else ''))
        if rx.search(v) and not (b in v and a in b): P[key]['verses'][i] = rx.sub(b, v); n += 1; done.add(key)
        elif b in v: same += 1
        else: raise SystemExit('%s verse %d: %r not found in %r' % (key, i, a, v))
    json.dump(P, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    d = os.path.join(REPO, 'data', 'office', 'psalter'); S = {}
    for key, r in P.items():
        if r.get('lines'): continue
        sh = r['la'][:2]
        if sh not in S: S[sh] = json.load(open(os.path.join(d, sh + '.json'), encoding='utf-8'))
        lab = lambda k: ('<n>%d:%d</n> ' % (r['psalm'], k)) if (k and r['psalm'] and not r['head'].startswith('Canticum')) else ''
        S[sh][r['la']] = '\n'.join(lab(k) + v for k, v in zip(r['nums'], r['verses']))
    for sh, m in S.items(): json.dump(m, open(os.path.join(d, sh + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('psalter_fix: %d corrections made, %d already there; %d parts' % (n, same, len(done)))

if __name__ == '__main__': main()
