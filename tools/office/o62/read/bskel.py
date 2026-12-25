"""bskel.py VOLUME RANGE [NAME]: the book in short, piece by piece, rubrics in full"""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day
from day import CL, fold
N = int(os.environ.get('N', 90))
for n, pg, P in day.sections(sys.argv[1], sys.argv[2]):
    if len(sys.argv) > 3 and fold(sys.argv[3]) not in fold(n): continue
    print('##', n, pg); o = ''
    for k, a, t, g, q in P:
        t = CL(t).strip(); a = CL(a)
        if k == 'txt' and len(re.findall(r'[^\W\d_]{4,}', t)) < 2: continue
        x = t if k in ('rub',) else t if len(t) < N * 1.6 else t[:N] + ' … ' + t[-int(N * .5):]
        if k == 'hora': print(o); o = '=== ' + a + ' ' + x; continue
        o += ' @%s%s %s' % (k, ' ' + a if a else '', x)
    print(o)
