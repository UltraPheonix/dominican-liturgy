from vmodel3 import *
def memo(x,h):
    o=[]
    for hd,ls in blocks(x,h):
        if hd.startswith('Memoria'):
            a=[l for f,l in ls if l.startswith('<r>Ant.')]; v=[l for f,l in ls if l.startswith('<r>℣')]; r=[l for f,l in ls if l.startswith('<r>℟') and nk(l) not in('r amen','amen')]
            c=[l for f,l in ls if not l.startswith(('<r>','<n>')) and nk(l) not in('oremus','')]
            o.append((hd,a,v,r,c,ls))
    return o
if __name__=='__main__':
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        for h in('Laudes','Vespera'):
            for hd,a,v,r,c,ls in memo(x,h):
                if norm_site(hd,d)=='feria': print(d,h[:4],hd,'|',' / '.join(re.sub('<.*?>','',q)[:70] for q in a),'|',' / '.join(re.sub('<.*?>','',q)[:50] for q in v),'|',' // '.join(q[:60] for q in c))
