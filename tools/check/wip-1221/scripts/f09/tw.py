# three-way take-over of a rebuild: for each Hour where the new build FA differs from the old build FB, the same change is made in the live
# day (its hand fills kept).  python3 tw.py FB FA [--write] [--hours=..] [--dates=file]     reports conflicts
import json,glob,os,sys,difflib,hashlib,re,collections
R='/tmp/wt-f09/data/office1909/'
FB,FA=sys.argv[1:3]; W='--write' in sys.argv
hid=lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]
def load(p): return json.load(open(p,encoding='utf-8'))
Cb,Ca,Cl=load(FB+'/common.json'),load(FA+'/common.json'),load(R+'common.json')
def look(D,C,i): return (D.get('b') or {}).get(i) or C.get(i) or ''
SEP='\x00ROW'
def lines(D,C,h):
    """[(la,en)] with a marker before every row"""
    out=[]
    for r in D['h'].get(h,[]):
        la,en=look(D,C,r[0]).split('\n'),(look(D,C,r[1]) if len(r)>1 and r[1] else '').split('\n')
        if len(la)!=len(en): en=en+['']*(len(la)-len(en)) if len(en)<len(la) else en[:len(la)-1]+['\n'.join(en[len(la)-1:])]
        out.append((SEP,'')); out+=list(zip(la,en))
    return out
def rowsof(L):
    rows=[]
    for a,e in L:
        if a==SEP: rows.append([]); continue
        rows[-1].append((a,e))
    return [r for r in rows if r]
PO=re.compile(r'^⟦[acfnsl]*f[a-z]*⟧<n>.*⟨\w+⟩</n>$|^⟦c⟧<n>.*⟨\w+⟩</n>$')
conf=collections.Counter(); ch=[]
PREP='English in preparation'
EN=collections.defaultdict(collections.Counter)      # the English the live days already give the same Latin line
def filldict():
    for f in glob.glob(R+'20*/*.json'):
        D=load(f)
        for rows in D['h'].values():
            for r in rows:
                if len(r)<2 or r[0]==r[1]: continue
                a,b=look(D,Cl,r[0]).split('\n'),look(D,Cl,r[1]).split('\n')
                if len(a)==len(b):
                    for x,y in zip(a,b):
                        if y.strip() and PREP not in y and x!=y: EN[x][y]+=1
filldict()
def fill(a,e):
    if a.strip() and (PREP in e or e==a or not e.strip()) and EN.get(a): return EN[a].most_common(1)[0][0]
    return e
norm=lambda a: re.sub(r'\s+',' ',a)
dates=None
for x in sys.argv:
    if x.startswith('--dates='): dates=set(open(x[8:]).read().split())
for f in sorted(glob.glob(FA+'/20*/*.json')):
    k=f[-15:-5]; ds=k.replace('/','-')
    if dates is not None and ds not in dates: continue
    A,B=load(f),load(FB+'/'+k+'.json'); L=load(R+k+'.json'); did=False
    for h in A['h']:
        la,lb=lines(A,Ca,h),lines(B,Cb,h)
        if h=='Prima' and k[5:]=='12-25' and any(x[0].startswith('⟦c⟧<r>Secúndum Lucam') for x in lines(L,Cl,h)):
            ll0=lines(L,Cl,h); i0=next(i for i,x in enumerate(ll0) if x[0].startswith('⟦c⟧<r>Secúndum Lucam')); g=next(i for i,x in enumerate(la) if x[0].startswith('⟦c⟧<r>Secúndum'))
            j0=next(i for i,x in enumerate(lb) if 'Lectio de Evangelio (in præparatione)' in x[0]); lb=lb[:j0]+ll0[i0:i0+3]+lb[j0+1:]
        if [x[0] for x in la]==[x[0] for x in lb]: continue
        ll=lines(L,Cl,h)
        a,b,l=[norm(x[0]) for x in la],[norm(x[0]) for x in lb],[norm(x[0]) for x in ll]
        if h=='Prima' and '2027-01-07'<=ds<='2027-01-13' and ds not in ('2027-01-10','2027-01-11') and '--rows' in sys.argv:      # whole rows (Confiteor -> Preces, Gospel -> Constitutions): the bearing is set again by posture.py
            RA,RB,RL=rowsof(la),rowsof(lb),rowsof(ll); assert len(RA)==len(RB)==len(RL)
            ix=[i for i in range(len(RA)) if [x[0] for x in RA[i]]!=[x[0] for x in RB[i]]]; print('ROWS',ds,h,ix)
            if ds!='2027-01-10':
                rows=[]
                for i,r in enumerate(RL):
                    q=[(x,fill(x,y)) for x,y in RA[i]] if i in ix else r
                    x,y='\n'.join(p for p,_ in q),'\n'.join(z for _,z in q); i1,j1=hid(x),hid('en'+y)
                    if x==y: j1=i1
                    L.setdefault('b',{})[i1]=x; L['b'][j1]=y; rows.append([i1,j1])
                L['h'][h]=rows; did=True; ch.append(ds+' '+h); continue
        # map base index -> live index
        m={}
        for t in difflib.SequenceMatcher(None,b,l,autojunk=False).get_matching_blocks():
            for i in range(t.size): m[t.a+i]=t.b+i
        ops=[o for o in difflib.SequenceMatcher(None,b,a,autojunk=False).get_opcodes() if o[0]!='equal']
        new=list(ll); bad=False
        for tag,i1,i2,j1,j2 in reversed(ops):
            if i1<i2:
                if not all(i in m for i in range(i1,i2)):
                    bad=True; print('CONFLICT',ds,h,tag,[b[i][:90] for i in range(i1,i2) if i not in m][:3]); continue
                p,q=m[i1],m[i2-1]+1
            else:
                p=q=(m[i1-1]+1) if i1-1 in m else m.get(i1)
                if p is None: bad=True; print('CONFLICT',ds,h,'insert',a[j1][:90]); continue
                if i1 in m and i1-1 not in m: p=q=m[i1]
            keep=[x for z,x in enumerate(new[p:q],p) if PO.match(x[0])] if False else []
            new[p:q]=[(x,fill(x,y) if x!=SEP else y) for x,y in la[j1:j2]]
        if bad: conf[ds+' '+h]+=1
        if new==ll: continue
        did=True; ch.append(ds+' '+h)
        rows=[]
        for r in rowsof(new):
            while len(r)>1 and not r[-1][0].strip(): r.pop()
            x,y='\n'.join(p for p,_ in r),'\n'.join(q for _,q in r); i,j=hid(x),hid('en'+y)
            if x==y: j=i
            L.setdefault('b',{})[i]=x; L['b'][j]=y; rows.append([i,j])
        L['h'][h]=rows
    if A['t']!=B['t']: print('TITLE',ds,B['t'],'->',A['t'],'live',L['t']); L['t']=A['t'] if L['t']==B['t'] else L['t']; did=True
    if did and W:
        use={x for rows in L['h'].values() for r in rows for x in r if x}; L['b']={i:v for i,v in (L.get('b') or {}).items() if i in use}
        json.dump(L,open(R+k+'.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(ch),'Hours changed;',len(conf),'Hours with a conflict',dict(conf) if len(conf)<60 else '')
