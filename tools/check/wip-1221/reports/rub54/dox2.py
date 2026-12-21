from dox import *
def code(x,h):
    s=last(x,h)
    if s is None: return '--'
    t,_,q=s.partition(' '); q=nk(q)
    c='ord' if q.startswith(('deo patri sit gloria eius','praesta pater')) else 'NAT' if 'natus es' in q else 'EPIh' if 'apparuisti hodie' in q else 'EPI' if 'apparuisti' in q else 'PAS' if 'surrexisti' in q else 'ASC' if 'scandis' in q else q[:26]
    return t+c
runs=[]
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    k=tuple(code(x,h) for h in('Prima','Tertia','Sexta','Nona','Completorium'))
    if runs and runs[-1][0]==k and runs[-1][2]+T1==d: runs[-1][2]=d
    else: runs.append([k,d,d])
for k,a,b in runs: print(str(a)[2:],str(b)[5:],day(a).title[:30],'|',' '.join(k))
