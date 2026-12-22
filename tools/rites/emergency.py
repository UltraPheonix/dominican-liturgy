#!/usr/bin/env python3
"""emergency.py: the twenty questions put to a dying lay person, whole and in the book's order, from data/rites/commendation.json (part "que", edition of 1930)
into emergency.html between the marks <!-- que --> and <!-- /que -->. Until 22 Dec 2026 the page had only five of them, by the maker's own choice: nothing is left out (RULINGS.md)."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def alt(s):
    """{friar|sister|man|woman}: the man's form, with the woman's after it"""
    def f(m):
        v = m[1].split('|'); a, b = v[2], v[3]
        return a if a == b else '%s <i class="em-or">(for a woman: %s)</i>' % (a, b)
    return re.sub(r'\{([^{}]*)\}', f, s)
def main():
    J = json.load(open(R + '/data/rites/commendation.json', encoding='utf-8')); P = next(p for p in J['editions']['1930']['parts'] if p['id'] == 'que')['lines']
    i0 = next(i for i, l in enumerate(P) if l['k'] == 'T'); T = [l for l in P[i0:] if l['k'] in 'TA']; o = []; q = None
    for l in T:                                                     # the first answer is printed as a text after "Respondeat Infirmus"
        if q is None: q = l; continue
        o.append('      <div class="em-q"><p class="em-en">%s <b>%s</b></p>\n        <p class="em-la" lang="la">%s <b>%s</b></p></div>' % (alt(q['en']), alt(l['en']), alt(q['la']), alt(l['la']))); q = None
    assert len(o) == 20 and q is None, len(o)
    p = R + '/emergency.html'; s = open(p, encoding='utf-8').read(); a, b = '<!-- que -->', '<!-- /que -->'; assert s.count(a) == s.count(b) == 1
    s2 = s[:s.index(a) + len(a)] + '\n' + '\n'.join(o) + '\n      ' + s[s.index(b):]
    if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    print('emergency.html: 20 questions')
if __name__ == '__main__': main()
