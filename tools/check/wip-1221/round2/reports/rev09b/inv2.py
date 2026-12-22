import sys,datetime,re,collections,os
from inv import DL,inv
from s import Day
src,lo,hi=sys.argv[1:4]
d=datetime.date.fromisoformat(lo); V=[collections.Counter() for _ in range(6)]; bad=collections.OrderedDict(); none=[]; ants=collections.OrderedDict(); VV={}
en=collections.OrderedDict()
while d<=datetime.date.fromisoformat(hi):
    try: D=DL(str(d)) if src=='dl' else Day(src,str(d))
    except FileNotFoundError: d+=datetime.timedelta(1); continue
    x=str(d)[5:]; t,e=inv(D); d+=datetime.timedelta(1)
    if t is None: none.append(x); continue
    f=lambda t:[re.sub(r'^⟦\w+⟧','',l) for l in t.split('\n') if not re.search(r'^(⟦\w+⟧)?<n>',l) and not l.startswith('<h>')]
    L=f(t);E=f(e)
    a=[l.replace('<r>Ant.</r> ','') for l in L if l.startswith('<r>Ant.')]; v=[l for l in L if not l.startswith('<r>Ant.')]
    seq=''.join('A' if l.startswith('<r>Ant.') else 'V' for l in L)
    full=a[0]; h=full.split('*')[-1].strip() if '*' in full else ''
    norm=lambda s:re.sub(r'\W','',s).lower()
    kinds=''.join('F' if norm(q)==norm(full) else 'h' if norm(q)==norm(h) else '?' for q in a)
    key=(seq,kinds)
    if key!=('AVAVAVAVAVAVAA','FFhFhFhF'): bad.setdefault(key,[]).append(x)
    ants.setdefault(full,[]).append(x)
    ea=[l for l in E if l.startswith('<r>Ant.')]
    if len(E)!=len(L) or ea[0]!=ea[1] or ea[-1]!=ea[0]: bad.setdefault(('EN',len(E),len(L),str(ea[:2])),[]).append(x)
    en.setdefault((full,ea[0]),[]).append(x)
    for i,q in enumerate(v): VV.setdefault((i,q),[]).append(x)
print('none',none); 
for k,v in bad.items(): print('BAD',k,v)
print()
for (k,e),v in en.items(): print(len(v),v[0],v[-1],'|',k,'|',e)
print()
for (i,q),v in sorted(VV.items(),key=lambda z:(z[0][0],-len(z[1]))): print(i,len(v),v[:12],q[:330])
