from memfer import *
from collections import defaultdict
E=defaultdict(list)
def ending(c):
    t=re.sub('<.*?>','',c); 
    ms=[m.start() for m in re.finditer(r'(Per (eúmdem )?(Dóminum|Christum)|Qui (tecum|vivis|cum (eódem )?Deo|vivit|cum Patre)|[Cc]um quo vivit|Per eúmdem)',t)]
    return t[ms[-1]:] if ms else 'NONE:'+t[-50:]
if __name__=='__main__':
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        for h in HRS:
            for hd,ls in blocks(x,h):
                for f,l in ls:
                    if l.startswith(('<r>','<n>','<h>')): continue
                    if re.search(r'(sæcula sæculórum|Dóminum nostrum|Christum\.|sæcula)\.?\s*(Amen\.?)?$',re.sub('<.*?>','',l)) and not re.search(r'Sicut erat|Capit|^Glória',l) and len(l)>60:
                        E[(h[:4] if h in('Completorium','Prima') else '*','Mem' if hd.startswith('Memoria') else hd[:18],ending(l))].append((str(d)[2:],h[:4],l[:40]))
    for k,v in sorted(E.items(),key=lambda q:(q[0][0],q[0][1],-len(q[1]))): print(k,len(v),v[:2])
