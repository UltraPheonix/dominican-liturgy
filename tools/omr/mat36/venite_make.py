"""venite_make.py: Psalm 94 in its tones -> data/chant/op/Venite-<tone>.gabc.
I, II, IV A, V, VII: Matutinum O.P. 1936, Toni communes, pp. 3-17 (read36.py/asm.py, checked by eye); IV B: the same book, In Nativitate Domini, pp. 21-24;
III, VI A, VI B: Antiphonarium O.P. 1862 (Jandel), tome I, pp. 6-8 and 15-19 (ven6.py). Each verse ends with its double bar."""
import json,re,sys
import ven6,asm
from ven_join import join
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/wt-push2/data/chant/op'
def K(s): return asm.nfd(re.sub(r'\([^)]*\)','',s))
VT=[x.strip() for x in asm.VEN.split('\n') if x.strip()]
def rep(v,i,a,b,n=1):
    assert v[i].count(a)==n,(i+1,a,v[i].count(a)); v[i]=v[i].replace(a,b)
T={}
c,v=join('I'); rep(v,2,'Quó(i)ni(ik/ixdhi/h)am(h)','Quó(ixdhi)ni(h)am(h)'); rep(v,4,'Qua(h)dra(ik/c)gín(d/ixdhi)ta(h)','Qua(c)dra(d)gín(ixdhi)ta(h)'); rep(v,2,'ster;(eD)','ster;(eDC)'); T['1']=(c,v)
c,v=join('II'); rep(v,2,'co(h)ram(h) De(h)um,(h) qui(i)','co(h)ram(h) Dó(h)mi(h)no,(h) qui(i)'); rep(v,5,'Gló(h/hgi/f)','Gló(f)'); T['2']=(c,v)
c,v=join('IVA'); v=[x.replace('e/df','edf').replace('fEd','fED').replace('gFEd','gFED') for x in v]; T['4a']=(c,v)
c,v=join('V'); rep(v,0,'De(i)o,(h) (;) sa','De(i)o,(h) sa'); rep(v,2,'(fhhEDefED)','(fhhEDeffED)'); rep(v,5,'Gló(h/h/gi/h)','Gló(h)'); T['5']=(c,v)
c,v=join('VII'); rep(v,0,'no(ihG)','no(iHG)'); rep(v,1,'(iHGhGfEfe)','(iHGhGFEfe)'); rep(v,2,'(i/HGhGFEfe)','(iHGhGFEfe)'); rep(v,3,'Hó(i/gi/ijki)','Hó(ijki)'); rep(v,3,'ve(ihG)','ve(iHG)'); T['7']=(c,v)
# IV B: the refrains between the verses are cut out
L=json.load(open('/tmp/omr36/V_IVB.json')); g=''
for x in L: g+=(' ' if x['first'] and g else '')+x['g']
g=re.sub(r'me\(h/ghg/fe\) \(::\) ?a\.\(de\) Ve\(fg\)','me(hghg)a.(fe) (::) Ve(defg)',g); assert 'me(hghg)a.(fe) (::) Ve(defg)' in g
for a,b in (('h/ghg','hghg'),('ixidfhi','ixdfhi'),('hgixihij','hg/ixhij'),('se(h)cún(hj)dum','se(h)cún(h)dum'),('ixdfhi','ixdf/hi')): assert a in g,a; g=g.replace(a,b)
P=[p.strip() for p in g.split('(::)')]; v=[]
for t in VT:
    z=[p for p in P if K(p)==K(t)]; assert len(z)==1,(t[:20],len(z)); v.append(z[0])
T['4b']=('(c4)',v)
T['6a']=('(cb4)',ven6.build(ven6.A)); T['6b']=('(cb4)',ven6.build(ven6.B)); T['3']=('(c4)',ven6.build(ven6.C))
for n,(c,v) in sorted(T.items()):
    v=[re.sub(r'\s*\((::?|;)\)\s*$','',x.strip()) for x in v]; assert len(v)==6
    for x,t in zip(v,VT):
        if K(x)!=K(t): print('TEXT',n,[ (K(x)[i-10:i+10],K(t)[i-10:i+10]) for i in range(len(K(t))) if K(x)[i:i+1]!=K(t)[i:i+1]][:1])
        bad=re.findall(r'\((?!::?\)|;\)|,\)|[a-mA-Mx/]+\))[^)]*\)',x)
        if bad: print('BAD',n,bad)
    open('%s/Venite-%s.gabc'%(OUT,n),'w').write(c+' '+' (::) '.join(v)+' (::)\n')
print(sorted(T), len(''.join(K(t) for t in VT)))
