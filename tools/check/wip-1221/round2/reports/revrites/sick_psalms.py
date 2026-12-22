# The psalms which the Processionals of 1913 and 1930 only name in the rites of the sick and the dying, whole (read by viaticum.py and commendation.py).
# The words are in psalms_sick.txt: for 1913 from the Breviary of 1909, for 1930 from the Breviary of 1924, every verse compared with the page image.
import os
D = os.path.dirname(os.path.abspath(__file__))
PS = {}   # (edition, psalm) -> (source, note, [[verse, Latin, English]])
for _l in open(os.path.join(D, 'psalms_sick.txt'), encoding='utf-8'):
    _l = _l.rstrip('\n')
    if not _l or _l[0] == '#': continue
    if _l[0] == '=':
        _a, _s, _n = [x.strip() for x in _l[1:].split('|')]; _e, _p = _a.split(); _k = (_e, int(_p)); PS[_k] = (_s, _n, [])
    else: PS[_k][2].append(_l.split('\t'))
def star(s): return s.replace(' * ', ' ⁎ ')
def psalm(ed, n, fold, note=''):
    """the lines of one psalm: its number, then verse by verse"""
    src, slip, V = PS[(ed, n)]; q = dict(src=src, help=1, fold=fold); nt = ' '.join(x for x in (note, slip) if x)
    out = [dict(k='H2', la='Psalmus %d' % n, en='Psalm %d' % n, **dict(q, **({'note': nt} if nt else {})))]
    for v, la, en in V:
        out.append(dict(q, k='T', la=star(la), en=en, ve=1, v=v))
    return out
