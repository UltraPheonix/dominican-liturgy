"""Bars between the syllables of one word in every gabc of the site (gabc/, tools/proc/gabc/): a bar group with no space
before the next syllable, or a bar between two pieces that together make a word found elsewhere in the site's chant and
whose second piece is not a word by itself. usage: python3 tools/check/bar_in_word.py  (Mass helper C, 3 Dec 2026)"""
import re, glob, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
files = sorted(glob.glob(ROOT + '/gabc/*.gabc') + glob.glob(ROOT + '/tools/proc/gabc/*.gabc'))
BAR = r'\((?:[,;:]|::|;[1-8]|,[0-9]?|`)\)'
def words(body):
    toks = re.split(r'\s+', re.sub(r'<[^>]+>', '', body))
    out = []
    for t in toks:
        w = re.sub(r'\([^)]*\)', '', t); w = re.sub(r'[^A-Za-zÀ-ÿæœǽ]', '', w).lower()
        if w: out.append(w)
    return out
bodies = {}; W = collections.Counter()
for f in files:
    b = open(f, encoding='utf8').read().split('%%', 1)[-1]; bodies[f] = b; W.update(words(b))
hits = []
for f, b in bodies.items():
    for m in re.finditer(r'[A-Za-zÀ-ÿæœǽ]\([^)]*\)\s*' + BAR + r'(?=[A-Za-zÀ-ÿæœǽ])', b):   # bar glued to the next syllable
        hits.append((f, 'glued', b[max(0, m.start() - 30):m.end() + 20]))
    for m in re.finditer(r'([A-Za-zÀ-ÿæœǽ]+)\([^)]*\)\s+' + BAR + r'\s+([a-zà-ÿæœǽ]+)\(', b):
        a, c = m.group(1).lower(), m.group(2).lower()
        # a = the last syllable before the bar; the word it ends: scan back to the previous space
        s0 = b.rfind(' ', 0, m.start(1)); wa = re.sub(r'\([^)]*\)', '', b[s0 + 1:m.start(1)]) + a
        wa = re.sub(r'[^A-Za-zÀ-ÿæœǽ]', '', wa).lower()
        e1 = re.search(r'\s', b[m.end(2):]); wc = re.sub(r'\([^)]*\)', '', b[m.start(2):m.end(2) + (e1.start() if e1 else 0)])
        wc = re.sub(r'[^A-Za-zÀ-ÿæœǽ]', '', wc).lower()
        if (wa + wc) in W and W[wc] == 0 and not re.search(r'[,.;:!?]\(', b[m.start(1):m.end(1) + 3]):
            hits.append((f, wa + '|' + wc, b[max(0, m.start() - 30):m.end() + 20]))
for f, k, ctx in hits: print(os.path.relpath(f, ROOT), k, '::', ctx.replace('\n', ' '))
print(len(hits), 'suspects in', len(files), 'files')
