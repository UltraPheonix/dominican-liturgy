import sys,json,glob,re
sys.path.insert(0,'/tmp/wt-f54/tools/office/b24'); import importlib, hymn24
exec(open('/tmp/f54/newsplit.py').read())
W='/tmp/wt-f54/data/office/'; C=json.load(open(W+'common.json')); T={}
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}
    for h,rs in D['h'].items():
        for r in rs:
            t=B.get(r[0]) or C.get(r[0]) or ''
            if t.startswith('<h>Hymnus'): T.setdefault(t,f[-15:-5]+' '+h)
print(len(T)); n=0
for t,w in T.items():
    L=[x for x in t.split('\n')[1:] if x.strip() and not re.match(r'^(?:⟦\w*⟧)?<n>',x)]
    full=' '.join(re.sub(r'<br> ?',' ',x) for x in L)
    a=hymn24.split(full); b=new(full)
    if a!=b and (a and b): 
        A=[' / '.join(s) for s in a[0]]; Bb=[' / '.join(s) for s in b[0]]
        n+=1; print(w,a[1:],b[1:]); [print('   -',x,'\n   +',y) for x,y in zip(A,Bb) if x!=y][:3]
print(n)
