import sys,re,glob,json,collections,pickle,os
from importlib.machinery import SourceFileLoader
v=SourceFileLoader('v','/tmp/qc/out/rev54b/v.py').load_module()
P='/tmp/qc/out/rev54b/freq.pkl'
def lines(R,h,c=0):
    return [l for r in R['h'][h] for l in R['b'].get(r[c],v.C.get(r[c],'!!')).split('\n')]
if not os.path.exists(P):
    F=collections.defaultdict(collections.Counter)
    for f in glob.glob(v.L+'/2027/*.json')+glob.glob(v.L+'/2026/*.json'):
        d=f.split('/')[-2]+'-'+f.split('/')[-1][:-5]
        R=v.day(d)
        for h in R['h']:
            for l in set(lines(R,h)): F[h][l]+=1
    pickle.dump(dict(F),open(P,'wb'))
F=pickle.load(open(P,'rb'))
d=sys.argv[1]; hs=sys.argv[2].split(',') if len(sys.argv)>2 else None
R=v.day(d); print(d,R['t'],R.get('tv'))
for h in R['h']:
    if hs and h not in hs: continue
    print('######',h); buf=[]
    for l in lines(R,h):
        if re.match(r'^⟦\w*c\w*⟧<n>',l) or l.startswith('⟦f⟧<n>') and F[h][l]>=40: continue
        if not l.strip(): continue
        if F[h][l]>=40:
            s=re.sub('<[^>]*>','',l)
            if l.startswith('<h>'): s='#'+s
            if l.startswith('Glória Patri, et Fílio, * et') : s='GP'
            if l.startswith('Sicut erat in princípio, et nunc, et semper, *'): s=''
            if '§' in l: s=l[:12]
            buf.append(s[:26] if not l.startswith('<h>') else s)
        else:
            if buf: print('  ~ '+' | '.join(x for x in buf if x)); buf=[]
            l=l.replace('<br>',' /')
            if '§' in l:
                k=l.split('§')[1].split()[0]; p=v.ps(k)
                l='§ %s ... (%d)'%(p.split('\n')[0][:60],len(p.split('\n')))
            print(l)
    if buf: print('  ~ '+' | '.join(x for x in buf if x))
