"""Helper of tools/build_all.sh: expand tools/office/b24/built_days.txt.
usage: build_all_days.py FILE runs   -> one line per run: BUILDER<TAB>arg arg ...   (ranges expanded)
       build_all_days.py FILE dates  -> every built date (no 'v' evenings), in order, one per line, no duplicates"""
import sys, datetime
def expand(tok):
    if '..' in tok:
        a, b = tok.split('..'); d = datetime.date.fromisoformat(a); e = datetime.date.fromisoformat(b); out = []
        while d <= e: out.append(d.isoformat()); d += datetime.timedelta(days=1)
        return out
    return [tok]
runs = []
for ln in open(sys.argv[1], encoding='utf-8'):
    ln = ln.split('#')[0].split()
    if not ln: continue
    args = []
    for t in ln[1:]: args += expand(t)
    runs.append((ln[0], args))
if sys.argv[2] == 'runs':
    for b, a in runs: print('%s\t%s' % (b, ' '.join(a)))
else:
    seen = []
    for b, a in runs:
        for t in a:
            if not t.endswith('v') and t not in seen: seen.append(t)
    print('\n'.join(seen))
