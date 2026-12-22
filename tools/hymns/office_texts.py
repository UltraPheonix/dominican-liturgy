#!/usr/bin/env python3
"""office_texts.py: the words of the hymns as the two Offices of this site have them (the Breviaries of 1924 and 1909), for tools/hymns/build_full.py.
{first words: [[book, [[line, ...] of each strophe]], ...]}, 1924 before 1909. Every form a book has stands here, the one said most often first (other last strophes in a season; Iste Conféssor on the day of the death and on another day).
(22 Dec 2026: the later strophes had come from Divinum Officium, with Roman or monastic words in 28 of 53 hymns.)"""
import json, re, glob, os, collections, unicodedata
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)); return s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace("'", '')
def key(s): return ' '.join(re.findall(r'[a-z]+', norm(s))[:4])
out = {}
for rite, book in (('office', 'Breviarium O.P. 1924, as in the 1954 Office of this site'), ('office1909', 'Breviarium O.P. 1909, as in the 1909 Office of this site')):
    C = json.load(open(W + 'data/%s/common.json' % rite, encoding='utf-8')); N = {}
    for f in sorted(glob.glob(W + 'data/%s/20*/*.json' % rite)):
        D = json.load(open(f, encoding='utf-8')); B = D.get('b', {})
        for h in D['h'].values():
            for r in h:
                t = B.get(r[0]) or C.get(r[0]) or ''
                if not re.match(r'(⟦[^⟧]*⟧)?<h>[^<]*Hymnus', t): continue
                ls = [l for l in t.split('\n') if '<n>' not in l and not l.startswith('<h>') and not l.startswith('<r>')]
                st = [[re.sub(r'<[^>]+>|⟦[^⟧]*⟧', '', x).strip() for x in s.replace('\n', '<br>').split('<br>')] for s in re.split(r'\n\s*\n', '\n'.join(ls))]
                st = [[x for x in s if x and not re.fullmatch(r'Amen\.?', x)] for s in st]; st = [s for s in st if s]
                if len(st) < 2 or 'præparatione' in t: continue
                N.setdefault(key(' '.join(st[0])), collections.Counter())[json.dumps(st, ensure_ascii=False)] += 1
    for k, c in N.items():
        for v, n in c.most_common(): out.setdefault(k, []).append([book, json.loads(v)])
json.dump(out, open(W + 'tools/hymns/office_texts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print(len(out), 'hymns')
