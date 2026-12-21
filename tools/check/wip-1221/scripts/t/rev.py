"""rev.py WT BASE RITE FROM TO [la|en]: every changed line between BASE commit and the working files, grouped by (old,new) with the days."""
import json,subprocess,sys,collections,difflib,re
wt,base,rite,a,b=sys.argv[1:6]; lang=1 if len(sys.argv)>6 and sys.argv[6]=='en' else 0
P='data/office1909' if rite=='1909' else 'data/office'
def old(p):
    r=subprocess.run(['git','-C',wt,'show','%s:%s'%(base,p)],capture_output=True); return json.loads(r.stdout) if r.returncode==0 else None
fs=subprocess.run(['git','-C',wt,'diff','--name-only',base,'--',P],capture_output=True,text=True).stdout.split()
CO=old(P+'/common.json') or {}; CO=CO.get('b',CO); CN=json.load(open(wt+'/'+P+'/common.json')); CN=CN.get('b',CN)
G=collections.defaultdict(list)
import glob,os
days=[f for f in fs if re.search(r'/20\d\d/\d\d-\d\d\.json$',f)]
if P+'/common.json' in fs: days=sorted(set(days)|{P+x[len(wt+'/'+P):] for x in glob.glob(wt+'/'+P+'/20*/*.json')})
for f in days:
    d=f[-15:-5].replace('/','-')
    if not a<=d<=b: continue
    O,N=old(f),json.load(open(wt+'/'+f))
    if not O: continue
    for h in sorted(set(O['h'])|set(N['h'])):
        def L(D,C): return [x for r in D['h'].get(h,[]) if len(r)>lang for x in ((D['b'].get(r[lang]) or C.get(r[lang]) or '?').split('\n'))]
        x,y=L(O,CO),L(N,CN)
        if x==y: continue
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
            if op=='equal': continue
            if i2-i1==j2-j1:
                for p,q in zip(x[i1:i2],y[j1:j2]): G[(p,q)].append(d+' '+h[:4])
            else: G[('\n'.join(x[i1:i2]),'\n'.join(y[j1:j2]))].append(d+' '+h[:4])
def short(p,q):
    m=difflib.SequenceMatcher(None,p,q,autojunk=False); o=[]
    for op,i1,i2,j1,j2 in m.get_opcodes():
        if op!='equal': o.append('«%s»→«%s»'%(p[max(0,i1-22):i2+12],q[max(0,j1-22):j2+12]))
    return ' … '.join(o)[:420]
print(len(G),'kinds,',sum(map(len,G.values())),'places')
for (p,q),v in sorted(G.items(),key=lambda x:(-len(x[1]),x[1][0])): print(len(v),v[0],(v[1] if len(v)>1 else ''),'|',short(p,q).replace('\n','⏎'))
