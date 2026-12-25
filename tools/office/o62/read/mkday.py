"""mkday.py VOLUME RANGE NAME KEY [-w]: a day of the book as slots of the Office -> props62.json under KEY (mmdd or yyyy-mm-dd). Prints it for the reader."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day, props
from day import CL, fold, nf, W
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'props62.json')
HO = {'ad i vesperas': 'V1', 'ad h vesperas': 'V2', 'ad ii vesperas': 'V2', 'ad vesperas': 'V2', 'ad matutinum': 'M', 'ad laudes': 'L', 'ad pretiosa': 'Q', 'ad primam': 'P', 'ad tertiam': 'T', 'ad sextam': 'S', 'ad nonam': 'N', 'ad horas': 'H', 'ad completorium': 'C'}
def split_vr(tk):
    """a piece cut at its red ℣ and ℟: [(mark, words)]"""
    out = [['', []]]
    for t in tk: out[-1][1].append(t)
    return out
def make(P):
    S = {}; ho = '?'; noc = 0; lec = None; note = []; ttl = []
    def put(k, la, en, no, pg):
        if k in S: k2 = k + '+'; note.append('twice ' + k); k = k2
        S[k] = [la, en, pg]; no and note.append('%s: %s' % (k, ' ; '.join(no)))
    for i, (k, n, t, pg, tk) in enumerate(P):
        tx = CL(t)
        if k == 'hora': ho = HO.get(re.sub(r'\W+$', '', fold(re.sub(r' ℟.*', '', n))).strip(), '?' + n); lec = None; continue
        if k == 'noct': noc += 1; continue
        if k in ('rub', 'psi', 'ps', 'mem'):
            if k == 'mem': ho = ho.rstrip('m') + 'm'
            note.append('[%s] %s %s' % (ho, n, tx[:160])) if tx or n else None; continue
        if k == 'title': ttl.append(CL(n)); continue
        if k == 'txt' and not W.search(tx): continue
        base = {'or': 'or', 'magn': 'magn', 'bened': 'bened', 'nunc': 'nunc', 'inv': 'inv', 'antps': 'ant'}.get(k)
        # the versicle at the end of a piece
        body, *vr = re.split(r' ?(?=℣\.)', tx) if k not in ('resp', 'lec') else [tx]
        if k == 'hym':
            h, no = props.hymn([x for x in tk], t); S[ho + '.hym'] = [h, None, pg]; no and note.append('%s.hym: %s' % (ho, ' ; '.join(no)[:300])); continue
        la, en, no, p = props.ready(tk, t)
        if k == 'lec':
            S['lec' + n.split(' ')[0]] = [[x for x in ttl], ' '.join(n.split(' ')[1:]), la, en, pg]; ttl = []; lec = n; no and note.append('lec%s: %s' % (n, ' ; '.join(no)[:400])); continue
        put(ho + '.' + (base or k) + (n if k in ('ant', 'resp') else ''), la if k != 'resp' else [tx, la], en, no, pg)
    return S, note
if __name__ == '__main__':
    v, rng, name, key = sys.argv[1:5]
    for n, pg, P in day.sections(v, rng):
        if fold(name) not in fold(n): continue
        S, note = make(P); print('##', n, pg)
        for k, v2 in S.items(): print('%s = %s' % (k, json.dumps(v2, ensure_ascii=False)[:1400]))
        print('--\n' + '\n'.join(note))
