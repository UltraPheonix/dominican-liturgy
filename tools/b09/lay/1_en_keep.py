"""1_en_keep.py TREE REF [FROM TO] [--write]: after laying day files over a tree, the English that REF (the tree before, whose English the second readers have approved) has for the same Latin line is put
back, so that no older English returns; the Martyrology too, line by line. REF: a copy of the tree or an export of the commit before. Only where REF has one single English for that line under that heading; a day of REF itself is never changed by it. A second run changes nothing."""
import json,sys,re,hashlib,glob,collections
A=[a for a in sys.argv[1:] if a[0]!='-']; T,Z=[x+'/data/office1909' for x in A[:2]]; LO,HI=(A[2:4]+['2027-07-01','2027-12-31'])[:2] if len(A)>3 else ('2027-07-01','2027-12-31'); W='--write' in sys.argv
def rows(b):
    C=json.load(open(b+'/common.json'))
    for f in sorted(glob.glob(b+'/20??/*.json')):
        s=open(f).read(); X=json.loads(s); c=X.get('b') or {}; yield f,s,X,[(h,r,c.get(r[0],C.get(r[0],'')),c.get(r[1],C.get(r[1],'')) if len(r)>1 and r[1] else '') for h,rs in X['h'].items() for r in rs]
key=lambda l,h: (h,re.sub('</?c>','',l).replace(',*',', *'))
V=collections.defaultdict(collections.Counter); G=collections.defaultdict(collections.Counter)      # single lines; whole pieces
for f,s,X,L in rows(Z):
    for h,r,la,en in L:
        x,y=la.split('\n'),en.split('\n')
        if len(x)!=len(y): continue
        if 'n preparation' not in en and '' not in y and all(re.findall('^(?:⟦.⟧)*(<.>|)',p)==re.findall('^(?:⟦.⟧)*(<.>|)',q) for p,q in zip(x,y)): G[la][en]+=1      # line for line: a piece whose English is shifted (26 Nov. 2027: a note twice, the answer lost) is not taken
        for p,q in zip(x,y):
            if q.strip() and 'n preparation' not in q and not p.startswith('§'): V[key(p,re.sub('<[^>]+>| .*','',x[0]))][q]+=1
n=nd=0; ex=collections.Counter()
for f,s,X,L in rows(T):
    d=f[-15:-5].replace('/','-')
    if not LO<=d<=HI: continue
    b=X.setdefault('b',{}); m=0
    for h,r,la,en in L:
        x,y=la.split('\n'),en.split('\n')
        if h=='Defunctorum' or not la.strip(): continue
        if len(x)!=len(y): y=['']*len(x)      # lines lost: each taken from REF, or left empty and seen by the check
        if la.startswith('<h>Martyrologium') and la in G:      # the whole piece as REF has it
            t=G[la].most_common(1)[0][0]
            if t!=en: k=hashlib.sha1(('en'+t).encode()).hexdigest()[:10]; b[k]=t; r[1]=k; m+=1
            continue
        z=[]
        for p,q in zip(x,y):
            v=V.get(key(p,re.sub('<[^>]+>| .*','',x[0]))); 
            if v and q not in v and len(v)==1: z.append(next(iter(v))); ex[(p[:200],q[:200],z[-1][:200])]+=1
            else: z.append(q)
        t='\n'.join(z)
        if t!=en: k=hashlib.sha1(('en'+t).encode()).hexdigest()[:10]; b[k]=t; r[1]=k; m+=1
    if m:
        n+=m; nd+=1; use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
        if W: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(n,'pieces on',nd,'days take the approved English back;',len(ex),'different lines')
if '-v' in sys.argv:
    for (p,q,z),c in ex.most_common(): print(c,p,'\n   -',q,'\n   +',z)
