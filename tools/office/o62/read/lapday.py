"""lapday.py DATE1 DATE2: does a day have words that the book prints only on another saint's day? (so was found the wrong prayer of S. Ignatius, 1 February). Every occurrence counts."""
import sys,re,collections,datetime,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); A=sys.argv[1:3]; sys.argv=['x']; import lapfit as L, lap
MON=['ianuarii','februarii','martii','aprilis','maii','iunii','iulii','augusti','septembris','octobris','novembris','decembris']
from rapidfuzz import process,fuzz
def heads(v,a,b):
    cur=None; M={}
    for p,l in lap.text(v,a,b):
        t=L.fold(l.replace(' ','~')); m=re.match(r'^\W*(?:Die|DIE)\s+([\dIlO]+)\s+([A-Za-z]+)\.?$',l.strip('\u2194 '))
        if m:
            n=m[1].replace('I','1').replace('l','1').replace('O','0'); w=process.extractOne(L.fold(m[2]),MON,scorer=fuzz.ratio)
            if n.isdigit() and w[1]>70: cur='%02d-%02d'%(MON.index(w[0])+1,int(n))
        M.setdefault(p,[]).append(cur)
    return M
R={'prior':(444,580),'altera':(299,514)}
# the word stream of the proper of saints, each word with its day
D={v:[] for v in R}
for v,(a,b) in R.items():
    cur=None; w=[]; carry=None
    for p,l in lap.text(v,a,b):
        m=re.match(r'^\W*(?:Die|DIE)\s+([\dIlO]+)\s+([A-Za-z]+)\.?$',l.strip('\u2194 '))
        if m:
            n=m[1].replace('I','1').replace('l','1').replace('O','0'); q=process.extractOne(L.fold(m[2]),MON,scorer=fuzz.ratio)
            if n.isdigit() and q[1]>70: cur='%02d-%02d'%(MON.index(q[0])+1,int(n))
        ws=re.sub(r'[|•\u2194]',' ',l).split()
        if not ws: continue
        if carry: ws[0]=carry+ws[0]; carry=None
        if re.search('[%s]-$'%L.L_,ws[-1]): carry=ws.pop()[:-1]
        w+=[(L.fold(x),cur,p) for x in ws if L.fold(x)]
    D[v]=w
T={v:' '+' '.join(x[0] for x in D[v])+' ' for v in D}; O={}
for v in D:
    k=1; O[v]=[]
    for x in D[v]: O[v].append(k); k+=len(x[0])+1
import bisect
rest=' '.join(x[1] for v in L.S for x in L.S[v] if not (R[v][0]<=int(x[2].split('_')[0])<=R[v][1])); rest=' '+rest+' '
n=0
for l,(d,h) in L.lines('/tmp/w62/draft',*A).items():
    F=[L.fold(x[2]) for x in L.words(l)]
    if len(F)<5: continue
    W=[' '.join(F[i:i+5]) for i in range(0,len(F)-4,3)]; days=collections.Counter(); inrest=0
    for q in W:
        q=' '+q+' '
        if q in rest: inrest+=1; continue
        s=set()
        for v in T:
            i=T[v].find(q)
            while i>=0: s.add(D[v][bisect.bisect_right(O[v],i+1)-1][1]); i=T[v].find(q,i+1)
        for x in s: days[x]+=1
        if s: days['n']+=1
    if days['n']>=1 and days[d[5:]]==0 and days['n']>=.5*(len(W)-inrest): n+=1; print(d[5:],h[:3],[k for k in days if k!='n'][:5],L.TAG.sub('',l)[:110])
print(n)
