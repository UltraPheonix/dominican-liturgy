"""unknown.py: the words of one Office that no other text of the site knows (letters only, j = i): the other Office, the Vulgate (bible/la), the Missal, the Rites, the processions, the Cæremoniale, the rubrics, the Martyrologies;
then those of them that stand one letter from a known word, which are the first to look at on the page (crop.py). 25 Dec 2026: 1954 eight finds in 1,520 words, 1909 none in 3,060.   python3 tools/check/words/unknown.py [OUTDIR]"""
import json,glob,re,unicodedata,collections,sys
W=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../..')+'/'; OUT=(sys.argv[1] if len(sys.argv)>1 else '/tmp')+'/'
def f(t): return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe')) if not unicodedata.combining(c)).replace('j','i'))
WD=re.compile(r"[^\W\d_]+(?:[\u0300-\u036f][^\W\d_]*)*")
def latin(base):
    C=json.load(open(W+'data/%s/common.json'%base)); C=C.get('b',C); out=collections.defaultdict(set)
    for g in sorted(glob.glob(W+'data/%s/202*/*.json'%base)):
        D=json.load(open(g)); B=D.get('b') or {}
        for h,R in D['h'].items():
            for r in R:
                t=B.get(r[0]) or C.get(r[0]) or ''
                out[t].add(g[-15:-5]+' '+h)
    return out
T={b:latin(b) for b in ('office','office1909')}
V=collections.Counter()
for g in glob.glob(W+'bible/la/*.txt')+glob.glob(W+'data/masses.js')+glob.glob(W+'data/rites/*.json')+glob.glob(W+'data/caer-ch/*.json')+glob.glob(W+'rubrics.html')+glob.glob(W+'breviary-rubrics.html')+glob.glob(W+'processions.html')+glob.glob(W+'tools/office/mart25/*.json')+glob.glob(W+'data/holyweek*.js'):
    for w in WD.findall(open(g,errors='ignore').read()): V[f(w)]+=1
for me,other in (('office','office1909'),('office1909','office')):
    O=collections.Counter(f(w) for t in T[other] for w in WD.findall(re.sub(r'<[^>]*>','',t)))
    mine=collections.Counter(); where={}
    for t,ds in T[me].items():
        s=re.sub(r'<n>.*?</n>','',t); s=re.sub(r'<[^>]*>|⟨[^⟩]*⟩|⟦[^⟧]*⟧|§[\w.]+','',s)
        for m in WD.finditer(s):
            k=f(m.group(0))
            if len(k)<4 or k in O or k in V: continue
            mine[k]+=1; where.setdefault(k,(m.group(0),sorted(ds)[0],s[max(0,m.start()-30):m.end()+30].replace('\n',' / ')))
    print('##',me,len(mine)); json.dump({k:(mine[k],)+where[k] for k in mine},open(OUT+'unkb_%s.json'%me,'w'),ensure_ascii=False)
import pickle
A=collections.Counter(V)
for b in T:
    for t in T[b]:
        for w in WD.findall(re.sub(r'<[^>]*>','',t)): A[f(w)]+=1
def nb(w): return {w}|{w[:i]+w[i+1:] for i in range(len(w))}
IDX=collections.defaultdict(set)
for w,n in A.items():
    if len(w)>=4 and n>=2:
        for x in nb(w): IDX[x].add(w)
for me in ('office','office1909'):
    U=json.load(open(OUT+'unkb_%s.json'%me)); out=[]
    for k,(n,w,d,c) in U.items():
        c_={y for x in nb(k) for y in IDX.get(x,()) if y!=k and abs(len(y)-len(k))<=1}
        if c_: out.append((k,n,w,d,c,sorted(c_,key=lambda y:-A[y])[:3]))
    json.dump(out,open(OUT+'unk3_%s.json'%me,'w'),ensure_ascii=False); print(me,len(out))
