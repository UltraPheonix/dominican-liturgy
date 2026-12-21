# compare the site's Latin lines with the machine text of the 1924 book: list lines whose word sequence isn't in the book text
import json,re,sys,glob,unicodedata
W='/tmp/wt-qc'
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('ë','e')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.findall(r'[a-z]+',s.replace('j','j'))
pages={}
sys.path.insert(0,'/tmp/qc/t')
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
import os,pickle
pk='/tmp/qc/out/xmas54/w/book.pkl'
if os.path.exists(pk): G=pickle.load(open(pk,'rb'))
else:
    T=[]
    for n in range(75,2193):
        p='/home/claude/b1924/breviarium_1924/p%04d.json'%n
        if not os.path.exists(p): continue
        t=' '.join((x.get('text') or '') for x in lj(p) if 'Page' not in (x.get('category') or ''))
        t=re.sub(r'(\w)-\s*\n\s*(\w)',r'\1\2',t); t=re.sub(r'(\w)- (\w)',r'\1\2',t)
        T+=na(t)+['#%d'%n]
    N=5; G=set()
    U=[w for w in T if w[0]!='#']
    for i in range(len(U)-N+1): G.add(' '.join(U[i:i+N]))
    pickle.dump(G,open(pk,'wb'))
N=5
C=json.load(open(W+'/data/office/common.json'))
seen=set()
for d in sys.argv[1:]:
    D=json.load(open('%s/data/office/%s/%s.json'%(W,d[:4],d[5:]))); B=D.get('b') or {}; P=D.get('p') or {}
    for h,rows in D['h'].items():
        for i,r in enumerate(rows):
            t=B.get(r[0]) or P.get(r[0]) or C.get(r[0]) or ''
            if '<h>Martyrologium' in t: continue
            for x in t.split('\n'):
                if '§' in x or '⟨' in x or x in seen: continue
                seen.add(x)
                x2=re.sub(r'<r>[^<]*</r>',' ',x) if len(re.sub(r'<r>[^<]*</r>',' ',x).strip())>0 else x
                w=na(re.sub(r'<[^>]+>|⟦\w+⟧',' ',x2))
                if len(w)<N: continue
                bad=[k for k in range(len(w)-N+1) if ' '.join(w[k:k+N]) not in G]
                if bad:
                    # find uncovered words
                    cov=[False]*len(w)
                    for k in range(len(w)-N+1):
                        if k not in bad:
                            for q in range(k,k+N): cov[q]=True
                    out=' '.join(('**%s**'%a if not c else a) for a,c in zip(w,cov))
                    if all(cov):
                        j=' '.join(w[bad[0]:bad[-1]+N])
                        if re.search(r'tu autem domine|qui vivis|qui tecum vivit|per (eumdem )?(dominum|christum)',j): continue
                        print(d,h[:4],i,'| (join)',j[:200]); continue
                    segs=[];k=0
                    while k<len(w):
                        if not cov[k]:
                            e=k
                            while e<len(w) and not cov[e]: e+=1
                            segs.append(' '.join(w[max(0,k-2):k])+' **'+' '.join(w[k:e])+'** '+' '.join(w[e:e+2])); k=e
                        else: k+=1
                    print(d,h[:4],i,'|',' // '.join(segs)[:600])
