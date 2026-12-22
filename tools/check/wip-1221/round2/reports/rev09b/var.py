# variants of the variable parts of a given Hour over all days: Prima brevia, versicles, capitulum, Preces, Quicumque, Compline parts
import datetime,re,collections,sys
from s import Day
h,pat=sys.argv[1],sys.argv[2]; w=int(sys.argv[3]); G=collections.OrderedDict(); d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); o=[]
    for r in N.D['h'][h]:
        t=N.g(r[0])
        if re.search(pat,t):
            o.append(' / '.join(re.sub('<.*?>','',l) for l in t.split('\n') if '<n>' not in l)[:w])
    G.setdefault(' ## '.join(o) or '-',[]).append(str(d)[5:]); d+=datetime.timedelta(1)
def rng(v):
    out=[];s=p=None
    ds=[datetime.date(2027,int(x[:2]),int(x[3:])) for x in v]
    for x in ds:
        if s is None: s=p=x
        elif (x-p).days==1: p=x
        else: out.append((s,p)); s=p=x
    out.append((s,p)); return ' '.join(a.strftime('%m-%d')+('' if a==b else '..'+b.strftime('%m-%d')) for a,b in out)
for k,v in G.items(): print(len(v),rng(v),'\n    ',k)
