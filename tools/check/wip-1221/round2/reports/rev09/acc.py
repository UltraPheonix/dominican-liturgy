# accents: new site lines against the raw machine text
import sys,re,glob,json,unicodedata,bisect
sys.path.insert(0,'/tmp/qc/out/rev09')
import s
W='/tmp/w09/breviarium_1909_v%s/p%04d.json'
def lj(p):
    t=open(p).read()
    try: return json.loads(t,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',t)]
def ch(t):
    # list of (base, accented?, isfirstletterofword)
    t=t.replace('ǽ','ae\u0301').replace('æ','ae').replace('œ́','oe\u0301').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('&','et')
    t=re.sub(r'-\s+','',unicodedata.normalize('NFD',t)); o=[];st=True
    for c in t:
        if unicodedata.combining(c):
            if o and c in'\u0301\u0301': o[-1][1]=1
            continue
        if c.isalpha():
            c=c.lower(); c={'j':'i','v':'u'}.get(c,c)
            if c.isascii(): o.append([c,0,st]); st=False
        else: st=True
    return o
import os
RAW=[];PG=[]
for v in(1,2):
    n=1
    while n<1600:
        p=W%(v,n)
        if os.path.exists(p):
            PG.append((len(RAW),v,n)); RAW+=ch(' '.join((x.get('text') or '') for x in lj(p)))+[]
        n+=1
T=''.join(x[0] for x in RAW)
def pg(i):
    k=bisect.bisect_right([p[0] for p in PG],i)-1; return PG[k][1:]
from loc import clean
seen=set()
def words(o):
    w=[];cur=[]
    for x in o:
        if x[2] and cur: w.append(cur);cur=[]
        cur.append(x)
    if cur: w.append(cur)
    return w
rep={}
for d in sys.argv[1:]:
    A=s.load('live','2027-'+d);B=s.load('new','2027-'+d)
    for h in s.HS:
        old=set(s.lines(A,h))
        for l in s.lines(B,h):
            if l in old or '<n>' in l or l.startswith('<h>') or l.startswith('§') or l in seen: continue
            seen.add(l)
            for y in re.split(r'(?<=[.:;?!*])\s+|\*',clean(l)):
                o=ch(y); n=''.join(x[0] for x in o)
                if len(n)<8: continue
                i=T.find(n)
                if i<0: continue
                k=0
                for w in words(o):
                    r=RAW[i+k:i+k+len(w)]; k+=len(w)
                    a=[q for q,x in enumerate(w) if x[1]]; b=[q for q,x in enumerate(r) if x[1]]
                    if a!=b:
                        ww=''.join(x[0]+("'" if x[1] else '') for x in w); rr=''.join(x[0]+("'" if x[1] else '') for x in r)
                        rep.setdefault((ww,rr),[]).append((d,h[:4],pg(i+k)))
for (a,b),v in sorted(rep.items(),key=lambda x:x[1][0]): print(a,'| book-ocr:',b,'|',v[0],len(v))
