import sqlite3,re,sys,unicodedata,datetime
from importlib.machinery import SourceFileLoader
v=SourceFileLoader('v','/tmp/qc/out/rev54b/v.py').load_module()
DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True)
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('j','i')
    return ' '.join(re.findall('[a-z]+',s))
B=[(p,na(t)) for p,t in DB.execute("select p,t from n where b='1924'")]
al=' '.join(t for p,t in B)
seen={}
d=datetime.date(2027,3,27)
while d<=datetime.date(2027,5,31):
    R=v.day(str(d))
    for h in R['h']:
        for r in R['h'][h]:
            for l in R['b'].get(r[0],'').split('\n'):
                if re.match(r'<r>(Ant\.|℟\.|℣\.)',l) and re.search(r'(allelúia)\W',l,re.I):
                    seen.setdefault(l,[]).append((str(d),h))
    d+=datetime.timedelta(1)
for l,w in seen.items():
    x=na(re.sub('<[^>]+>','',l)); n=0; y=x
    while y.endswith('alleluia'): y=y[:-8].rstrip(); n+=1
    if len(y.split())<3 or n==0: continue
    k=[m.end() for m in re.finditer(re.escape(y[-45:]),al)]
    cnt=set()
    for e in k:
        t=al[e:].lstrip()[:60]; c=0
        while t.startswith('alleluia'): t=t[8:].lstrip(); c+=1
        cnt.add(c)
    if cnt and n not in cnt: print(n,cnt,l[:200],w[:4],len(w))
