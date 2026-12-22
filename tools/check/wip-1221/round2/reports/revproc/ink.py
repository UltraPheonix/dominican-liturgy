"""ink.py [-30] PAGES GABC[,GABC]: strict test. For every note of ours: is there a head at that very height, in order, on the page? For every head the reader saw: have we a note there?
Prints NOTE (ours, no ink at its height) and HEAD (on the page, not ours). GDIR = folder of the gabc."""
import sys,io,contextlib,os
av=sys.argv[1:]; sys.argv=['x']
src=open('/tmp/qc/out/revproc/ov.py').read().rsplit('run(sys.argv',1)[0].replace("    F=ImageFont","    return want,pos,crops,got\n    F=ImageFont",1); exec(src)
if av[0]=='-30': ED='30'; av=av[1:]
def lines_at(g,L,x):
    xa=max(0,int(x)-70); xb=min(g.shape[1],int(x)+70); out=[]
    for y in L:
        a0=max(0,int(y)-9); seg=(g[a0:a0+19,xa:xb]<128).mean(1); out.append(a0+int(np.argmax(seg)) if seg.max()>.3 else y)
    return out
def blob(D,x,y,s):
    r=s*.17; a=D[max(0,int(y-r)):int(y+r)+1,max(0,int(x-r)):int(x+r)+1]
    return a.mean() if a.size else 0
def check(pages,specs):
    with contextlib.redirect_stdout(io.StringIO()): want,pos,crops,got=run('x',pages,specs)
    order=[i for i,t in enumerate(want) if t[0] in('n','bar')]; cache={}
    # strict: 'equal' notes are sure; the others are searched between their sure neighbours
    sure={i:pos[i] for i in order if i in pos and pos[i][2] and want[i][0]=='n'}
    used=set((c,int(x)) for c,x,ok in sure.values()); bad=[]; piece=''; syl=''
    keys=sorted(sure)
    import bisect
    found={}
    for i,t in enumerate(want):
        if t[0]=='piece': piece=t[1]; continue
        if t[2]: syl=t[2].strip()
        if t[0]!='n' or i in sure: continue
        k=bisect.bisect(keys,i); lo=sure[keys[k-1]] if k else None; hi=sure[keys[k]] if k<len(keys) else None
        spans=[]
        def geo(c):
            if c not in cache:
                g0=page(crops[c][4]); L=crops[c][1]; cache[c]=(g0,L,(L[3]-L[0])/3)
            return cache[c]
        if lo and hi and lo[0]==hi[0]: spans=[(lo[0],lo[1]-3,hi[1]+3)]
        else:
            if lo: spans.append((lo[0],lo[1]-3,10**6))
            if hi: spans.append((hi[0],0,hi[1]+3))
            if lo and hi:
                for c in range(lo[0]+1,hi[0]): spans.append((c,0,10**6))
        best=0;bx=None
        for c,xa,xb in spans:
            g,L,s=geo(c); D=g<140; xb=min(xb,g.shape[1]-5); xa=max(xa,5); p=ord(t[1])-100
            x=xa
            while x<=xb:
                LL=lines_at(g,L,x) if int((x-xa)/40)!=int((x-4-xa)/40) or x==xa else LL
                y=LL[3]-p*((LL[3]-LL[0])/3)/2
                v=blob(D,x,y,s)
                if v>best: best=v;bx=(c,x)
                x+=4
        if best<.80: bad.append(('NOTE',piece,syl,t[1],'%.2f'%best,'near %s'%(['%d:%d@%d'%(crops[c][4],crops[c][5],int(xa)//2) for c,xa,xb in spans][:2])))
        else: found[i]=bx
    # heads of the page with no note of ours: not matched as equal, a full square blob, not clef
    eq=set((c,round(x)) for c,x,ok in sure.values())
    for l,c,x,v in got:
        if l[0] in ',;:' or (c,round(x)) in eq: continue
        g,L,s=crops[c][0],crops[c][1],(crops[c][1][3]-crops[c][1][0])/3
        near=[want[i][1] for i,b in found.items() if b and b[0]==c and abs(b[1]-x)<s*.45]+[want[i][1] for i,b in sure.items() if b[0]==c and abs(b[1]-x)<s*.45]
        if l in near: continue
        lo=[(b[1],i) for i,b in sure.items() if b[0]==c and b[1]<=x+2]; hi=[(b[1],i) for i,b in sure.items() if b[0]==c and b[1]>=x-2]
        ia=max(lo)[1] if lo else 0; ib=min(hi)[1] if hi else len(want)-1
        seg=[want[i] for i in range(min(ia,ib),max(ia,ib)+1)]; hs_=[t[1] for t in seg if t[0]=='n']
        if any(t[0] in('acc','clef') for t in seg+want[max(0,ia-1):ia+1]) : continue
        if hs_ and min(hs_)<=l<=max(hs_): continue
        bad.append(('HEAD','%d:%d@%d'%(crops[c][4],crops[c][5],int(x)//2),l,'ours near: '+' '.join(near)))
    print('##',specs,len(bad))
    for b in bad: print('  ',*b)
i=0
while i<len(av): check(av[i],av[i+1]); i+=2
