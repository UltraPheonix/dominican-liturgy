import s,datetime,re,collections,json
d=datetime.date(2027,1,1);L=collections.defaultdict(list);N=collections.defaultdict(list)
import subprocess
while d.year==2027:
    a=s.load('live',str(d));b=s.load('new',str(d))
    for t,D in((a,L),(b,N)):
        for x in (t.get('t') or [])[:1]:
            D[re.sub(r' ?\(translatum\)','',x)].append(str(d)[5:])
    d+=datetime.timedelta(1)
print('only live:',{k:v for k,v in L.items() if k not in N})
print('only new:',{k:v for k,v in N.items() if k not in L})
print('dups new:',{k:v for k,v in N.items() if len(v)>1})
print('moved:',{k:(L[k],N[k]) for k in N if k in L and L[k]!=N[k]})
