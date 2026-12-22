import sys,glob,re,json,collections
from s import Day
import s
src=sys.argv[1]; lo,hi=sys.argv[2:4]
import datetime
class DL(Day):
    def __init__(x,d): 
        x.D=json.load(open('/tmp/qc/out/r09a/D2p1/data_live/office1909/%s/%s.json'%(d[:4],d[5:])))
def inv(D):
    for r in D.D['h'].get('Matutinum') or []:
        t=D.g(r[0])
        if t.startswith('<h>Invitatorium'): return t,D.g(r[1])
    return None,None
if __name__=='__main__':
    d=datetime.date.fromisoformat(lo); G=collections.OrderedDict()
    while d<=datetime.date.fromisoformat(hi):
        try: D=DL(str(d)) if src=='dl' else Day(src,str(d))
        except FileNotFoundError: d+=datetime.timedelta(1); continue
        t,e=inv(D); 
        if t is None: G.setdefault('NONE',[]).append(str(d))
        else:
            L=t.split('\n'); k='\n'.join(x[:int(sys.argv[4])] for x in L); G.setdefault(k,[]).append(str(d))
        d+=datetime.timedelta(1)
    for k,v in G.items(): print(len(v),' '.join(x[5:] for x in v)); print(k); print()
