import datetime,re,collections
from s import Day
from corp import norm
d=datetime.date(2027,3,28); D2={}; 
def chk(w):
    res=collections.OrderedDict(); d=datetime.date(2027,3,28)
    while d<=datetime.date(2027,6,30):
        N=Day(w,str(d))
        for h,R in N.D['h'].items():
            seen=[]
            for r in R:
                t=N.g(r[0])
                if '<h>Hymnus' in t:
                    st=[norm(re.sub('<.*?>','',x)) for x in re.split(r'\n\s*\n',t)]
                    st=[x for x in st if len(x)>30]
                    for x in set(st):
                        if st.count(x)>1: res.setdefault((h,x[:30]),[]).append(str(d)[5:])
                k=r[0]
                if k in seen and len(t)>60 and not t.startswith('Glória') : res.setdefault((h,'ROW TWICE '+t[:60]),[]).append(str(d)[5:])
                seen.append(k)
        d+=datetime.timedelta(1)
    return res
for w in('new','live'):
    print(w)
    for k,v in chk(w).items(): print('  ',k,len(v),v)
