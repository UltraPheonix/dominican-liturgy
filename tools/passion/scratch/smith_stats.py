import re,sys,collections
def parse(fn):
    g=open(fn).read().split('%%',1)[1]
    g=re.sub(r'<i>([NJSC]r?):</i>',lambda m:' @@'+m.group(1)+' ',g)
    g=re.sub(r'<[^>]+>','',g)
    voice='N'; out=[]  # list of (voice, syllables list, bar)
    cur=[]
    for tok in re.finditer(r'@@(\w+)|([^\s()]*)\(([^)]*)\)',g):
        if tok.group(1): voice=tok.group(1); continue
        t,n=tok.group(2),tok.group(3)
        if re.fullmatch(r'[,;:]+\d?|::|Z|z|c\d|cb\d|,_?\d?',n.strip()) or n.strip() in (',',';',':','::'):
            if n.strip() in ('Z','z') or re.fullmatch(r'c\d|cb\d',n.strip()): continue
            out.append((voice,cur,n.strip(),t)); cur=[]; continue
        if t=='' and n.strip()=='' : continue
        cur.append((t,n))
    return out
if __name__=="__main__":
 for fn in sys.argv[1:]:
    segs=parse(fn)
    # group into sentences: end at ':' or '::'
    sents=[];cur=[]
    for v,s,b,t in segs:
        cur.append((v,s,b))
        if b in (':','::'): sents.append(cur);cur=[]
    stat=collections.defaultdict(list)
    for se in sents:
        v=se[0][0]
        if v not in ('N','J'): continue
        tot=sum(len(s) for _,s,_ in se); nmed=sum(1 for _,_,b in se if b==';')
        mems=[]; m=0
        for _,s,b in se:
            m+=len(s)
            if b in (';',':','::'): mems.append(m); m=0
        stat[v].append((tot,nmed,mems))
    for v in stat:
        L=stat[v]
        nomed=sorted(t for t,n,_ in L if n==0); med=sorted(t for t,n,_ in L if n>0)
        allm=sorted(x for _,_,ms in L for x in ms)
        print(fn.split('/')[-1],v,'sentences',len(L),'| no-med lengths max',nomed[-8:],'| with-med lengths min',med[:8],'| longest members',allm[-6:])

print('--- by length bucket (Lk, Mk, Jn, Mt)')
import itertools
B=collections.defaultdict(lambda:[0,0])
if __name__=="__main__":
 for fn in sys.argv[1:]:
    segs=parse(fn); sents=[];cur=[]
    for v,s,b,t in segs:
        cur.append((v,s,b))
        if b in (':','::'): sents.append(cur);cur=[]
    for se in sents:
        v=se[0][0]
        if v not in ('N','J'): continue
        tot=sum(len(s) for _,s,_ in se); nmed=sum(1 for _,_,b in se if b==';')
        k=(tot//4)*4
        B[k][0]+=1; B[k][1]+= (nmed>0)
for k in sorted(B): print(f'{k:3d}-{k+3:3d}: {B[k][1]:3d}/{B[k][0]:3d} with mediation')
