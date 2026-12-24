import pickle,sys,collections,re
W='/tmp/wt-push2/'; A=pickle.load(open('/tmp/qc/g28/mb28.pkl','rb')); w='write' in sys.argv; c=collections.Counter(); F=set(); left=[]
notes=lambda b: re.sub(r'::|:|;\d?|,\d?|`','|',b); S={';',';3',';4',';1',';6',';2',';5'}
for f,q,o,_ in A:
    if q is None: print('no page',f); continue
    n=f[5:-5]; h,m,b=open(W+f,encoding='utf-8').read().partition('%%'); 
    if '\n%%' in b: i=b.rindex('\n%%')+3; h,m,b=h+m+b[:i],'',b[i:]; off=i
    else: off=0
    E=[]; o=list(o)
    # the same stroke counted one or two notes away
    used=set()
    for i,(k,x,y,ctx,ps,p) in enumerate(o):
        if len(x)==1 and x[0][0] in ';,' and not y:
            for j,(k2,x2,y2,c2,_,_) in enumerate(o):
                if j not in used and abs(k2-k)<=2 and not x2 and len(y2)==1 and y2[0][0] in S: o[i]=(k,x,y2,ctx,ps,p); used.add(j); break
    for i,(k,x,y,ctx,ps,p) in enumerate(o):
        if i in used: continue
        if q>=.93 and len(x)==1 and len(y)==1 and (x[0]+'|'+y[0][0] in {':|;',';|:',':|::',';|::'} or x[0][0] in ';,' and y[0][0] in S) and x[0]!=y[0][0]:
            E.append((ps[0]-off,x[0],y[0][0])); c[x[0]+'|'+y[0][0]]+=1
        elif x!=[z[0] for z in y] and not (x==['::'] and (not y or '?' in ''.join(z[0] for z in y))) and x+[z[0] for z in y]!=['::']: left.append((n,round(q,2),k,''.join(x) or '-',''.join(z[0] for z in y) or '-',ctx))
    z=b
    for p,a,t in sorted(E,reverse=True):
        assert z[p:p+len(a)]==a,(n,p,a,z[p-5:p+5]); z=z[:p]+t+z[p+len(a):]
    assert notes(z)==notes(b),n
    if E: F.add(n)
    if E and w: open(W+f,'w',encoding='utf-8').write(h+m+z)
print(len(F),sum(c.values()),c.most_common())
for l in left: print(*l,sep=' | ')
