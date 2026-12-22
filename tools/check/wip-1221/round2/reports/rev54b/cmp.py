import json,os,sys,difflib,re,glob,collections
L='/tmp/wt-push2/data/office'; D='/tmp/qc/out/r54/D2p1/data/office'
C=json.load(open(L+'/common.json')) if os.path.exists(L+'/common.json') else {}
def exp(R,rs,col):
    out=[]
    for r in rs:
        if col<len(r) and isinstance(r[col],str):
            t=R['b'].get(r[col], C.get(r[col]) if isinstance(C,dict) else None)
            if t is None: t='!!MISSING '+r[col]
            out+=t.split('\n')
        else: out.append('!!NO %d %r'%(col,r))
    return out
def cit(R,rs):
    k=R.get('k',{}); return [json.dumps(k.get(r[0]),ensure_ascii=False)+'|'+json.dumps(r[2:],ensure_ascii=False) for r in rs]
TR=[('Et laudamus nomen tuum','Et laudámus nomen tuum','LAUDAMUS'),('Luc. I','Luc. 1','LUC1'),('Lucæ I','Lucæ 1','LUCAE1')]
res=collections.Counter(); 
for f in sorted(glob.glob(D+'/20*/*.json')):
    d=f[-12:-5]; 
    d=f.split('/')[-2]+'-'+f.split('/')[-1][:-5]
    a=json.load(open(L+f[len(D):])); b=json.load(open(f))
    for k in set(a)|set(b):
        if k not in('h','b','k') and a.get(k)!=b.get(k): print(d,'HEADER',k,a.get(k),b.get(k))
    if list(a['h'])!=list(b['h']): print(d,'HOURS',list(a['h']),list(b['h']))
    miss=[r for h in b['h'] for r in b['h'][h] for x in r[:2] if isinstance(x,str) and x not in b['b'] and x not in C]
    if miss: print(d,'MISSING IDS',miss[:3])
    for h in b['h']:
        for col,nm in((0,'LA'),(1,'EN')):
            x=exp(a,a['h'].get(h,[]),col); y=exp(b,b['h'][h],col)
            if x==y: continue
            for tag,i,j,m,n in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
                if tag=='equal': continue
                P=x[i:j];Q=y[m:n]
                if len(P)==len(Q):
                    p2=[];q2=[]
                    for p,q in zip(P,Q):
                        for s,t,name in TR:
                            if p!=q and p.replace(s,t)==q:
                                res[(name,h,nm)]+=1; break
                        else: p2.append(p); q2.append(q)
                    P,Q=p2,q2
                if P or Q:
                    print('=====',d,h,nm)
                    for p in P: print('  - '+p)
                    for q in Q: print('  + '+q)
        x=cit(a,a['h'].get(h,[]));y=cit(b,b['h'][h])
        if x!=y:
            for tag,i,j,m,n in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
                if tag=='equal': continue
                P=x[i:j];Q=y[m:n]
                sig=re.sub(r'\d+','#',str((P,Q)))
                res[('CIT',h)]+=1
                print('CIT',d,h); 
                for p in P: print('  c- '+p)
                for q in Q: print('  c+ '+q)
for k,v in sorted(res.items(),key=str): print(k,v)
