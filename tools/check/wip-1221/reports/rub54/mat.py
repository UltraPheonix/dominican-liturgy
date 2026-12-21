from vmodel3 import *
from collections import Counter,defaultdict
def lessons(x):
    """list of (label, lines) for Lectio blocks ; resp blocks"""
    L=[];R=[]
    for hd,ls in blocks(x,'Matutinum'):
        if hd.startswith('Lectio'): L.append((hd,ls))
        elif hd.startswith('Responsorium'): R.append((hd,ls))
    return L,R
def psalmlabels(x,h):
    return [re.sub('<.*?>','',l) for r in x.h[h] for f,l in lines(r) if re.match(r'<r>(Psalmus|Canticum|Cant)',l)]
if __name__=='__main__':
    pat=defaultdict(list)
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        L,R=lessons(x); t=txt(x,'Matutinum')
        n=len(psalmlabels(x,'Matutinum'))-(1 if 'Psalmus 94' in t else 0)
        noc=sum(1 for hd,_ in blocks(x,'Matutinum') if 'Nocturno' in hd)
        td=any(hd=='Te Deum' or hd.startswith('Canticum Te Deum') for hd,_ in blocks(x,'Matutinum'))
        ants=[l for r in x.h['Matutinum'] for f,l in lines(r) if l.startswith('<r>Ant.')]
        vv=sum(1 for r in x.h['Matutinum'] for f,l in lines(r) if l.startswith('<r>℣') and 'Et ne nos' in l)
        c=cls(d); s=season(d)
        nine={'TD1','TD2','TD','D','SD','S','OCTSO','OCTSI','OCTPR','OCTCC','OCTPS'}
        exp=9 if (c in nine or c.startswith('SUN') or c=='DEF' or fe(d) in(-3,-2,-1)) and not 0<=fe(d)<56 else 3
        expn=3 if exp==9 else 1; expp=9 if not 0<=fe(d)<56 else 3
        # Te Deum
        if c=='DEF' or -46<=fe(d)<0 and c.startswith('SUN') : pass
        key=(c,s,len(L),len(R),noc,n,td,vv)
        pat[key].append(d)
        if len(L)!=exp or n!=expp or (noc or 1)!=expn: print('COUNT',d,x.title,c,'les',len(L),'resp',len(R),'noc',noc,'ps',n,'exp',exp,expp)
    for k,v in sorted(pat.items(),key=lambda q:str(q[0])): print(k,len(v),[str(q) for q in v[:3]])
