"""asm.py: known text + the lines read -> GABC.  align(lines, text) """
import re, difflib, unicodedata, numpy as np, json, sys
from read36 import *
V='aeiouyæœáéíóúýǽ'
def nfd(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i').replace('v','u')) if c.isalpha())
def syl(w):
    """a Latin word -> syllables (punctuation stays on them)"""
    m=re.match(r'^(\W*)(.*?)(\W*)$',w,re.S); a,b,c=m.groups(); n=list(b); low=unicodedata.normalize('NFC',b.lower()); nuc=[];i=0
    while i<len(low):
        ch=low[i]
        if ch in V:
            if ch=='u' and i and low[i-1]=='q' : i+=1; continue
            if ch=='u' and i>1 and low[i-1]=='g' and low[i-2]=='n' and i+1<len(low) and low[i+1] in V: i+=1; continue
            if ch in 'ií' and i+1<len(low) and low[i+1] in V and (i==0): i+=1; continue
            if ch in 'aáeé' and i+1<len(low) and low[i+1]=='u' and (ch in 'aá' or low in('heu','seu','neu','ceu')) : nuc.append((i,i+2)); i+=2; continue
            nuc.append((i,i+1))
        i+=1
    if len(nuc)<2: return [w]
    cut=[]
    for (p,q),(r,s) in zip(nuc,nuc[1:]):
        k=low[q:r]
        if len(k)==0: cut.append(r)
        elif len(k)==1: cut.append(q)
        elif k in('qu','ch','ph','th','gn') and k!='gn': cut.append(q)
        elif re.match(r'^(?:[bcdfgpt][lr]|ch|ph|th|qu|gn|s[cpt]r?|sc|ngu)$',k) : cut.append(q if k!='ngu' else q+1)
        elif k[0]=='x' and len(k)>1: cut.append(q+1)
        else:
            t=1
            if re.search(r's[cpt][rl]?$',k) and len(k)>2: t=len(re.sub(r's[cpt][rl]?$','',k))
            elif re.search(r'(?:[bcdfgpt][lr]|ch|ph|th|qu)$',k): t=len(k)-2
            elif len(k)>2: t=len(k)-1
            cut.append(q+max(1,t))
    P=[0]+cut+[len(b)]; o=[b[x:y] for x,y in zip(P,P[1:])]; o[0]=a+o[0]; o[-1]+=c; return o
L='abcdefghijklm'
def gl(p): return chr(ord('d')+p) if -3<=p<=9 else '?'
def notes(G,flats,F):
    """heads of one syllable -> gabc"""
    out='';prev=None
    G=sorted(G,key=lambda q:(q['x'],))
    cols=[]
    for q in G:
        if cols and abs(q['x']-cols[-1][0]['x'])<=8 and abs(q['r']-cols[-1][-1]['r'])>=1 and q['k']!='o1' and cols[-1][0]['k']!='o1': cols[-1].append(q)
        else: cols.append([q])
    seq=[]
    for c in cols: seq+=sorted(c,key=lambda q:q['r'])
    for i,q in enumerate(seq):
        for f in list(flats):
            if f[0]<q['x'] and not f[-1]=='u': out+=gl(int(round(f[2])))+'x'; f.append('u')
        g=gl(q['r']); out+=g.upper() if q['k']=='d' and i and q['r']<seq[i-1]['r'] else g
        if i+1<len(seq) and seq[i+1]['x']-q['x1']>=15: out+='/'
    return out
def assign(hx,sx,n,bar=(),first=(),stop=()):
    """heads (x, x1) to syllables (x of the vowel): every syllable at least one"""
    m=len(hx); INF=1e9
    if m<n: return None
    C=[[INF]*(n+1) for _ in range(m+1)]; P=[[0]*(n+1) for _ in range(m+1)]; C[0][0]=0
    for j in range(1,n+1):
        for e in range(j,m+1):
            for b in range(j-1,e):
                if C[b][j-1]>=INF: continue
                c=C[b][j-1]+((hx[b][0]-sx[j-1])/14.)**2*.35
                if bar and any(bar[t] for t in range(b+1,e)): continue
                if bar and b and bar[b] and not first[j-1]: c+=40
                if bar and b and not bar[b] and stop[j-2]: c+=6
                if b: g=hx[b][0]-hx[b-1][1]; c+=0 if g>14 else (14-g)*.8
                for t in range(b+1,e):
                    g=hx[t][0]-hx[t-1][1]; c+=max(0,g-11)*.45
                if c<C[e][j]: C[e][j]=c; P[e][j]=b
    cut=[m]; j=n; e=m
    while j: e=P[e][j]; cut.append(e); j-=1
    return cut[::-1],C[m][n]
def letters(W):
    """OCR words -> [(letter, x)]"""
    o=[]
    for x0,x1,t,y,c in W:
        k=[(i,ch) for i,ch in enumerate(t)]
        for i,ch in k:
            for z in nfd(ch): o.append((z,x0+(i+.5)*(x1-x0)/len(t)))
    return o
def run(lines,text,pos=0,verbose=True,force={}):
    """lines: [(page,half,line)]; text: words; -> [(gabc of the line, notes)], the place reached in the text"""
    SY=[];
    for w in text.split():
        s=syl(w)
        for i,x in enumerate(s): SY.append([x,i==0,i==len(s)-1])
    flat=[];idx=[]
    for i,(x,_,_) in enumerate(SY):
        for z in nfd(x): flat.append(z); idx.append(i)
    flat=''.join(flat); out=[]; cache={}; cur=pos
    for (p,s,k) in lines:
        if (p,s) not in cache: B,_=half(p,s); cache[p,s]=(B,staves(B))
        B,SS=cache[p,s]; S=SS[k]; r=line(B,S); W=words(B,S,None); lt=letters(W); t=''.join(a for a,_ in lt)
        # where the line stands in the text
        win=flat[cur:cur+int(len(t)*1.6)+25]; sm=difflib.SequenceMatcher(None,t,win,autojunk=False); mb=[m for m in sm.get_matching_blocks() if m.size>=2]
        while len(mb)>1 and mb[-1].size<4 and mb[-1].b-(mb[-2].b+mb[-2].size)>2: mb.pop()          # a chance likeness after the end of the line
        if not mb and (p,s,k) not in force: out.append({'at':(p,s,k),'err':'no words','t':t}); continue
        if not mb: mb=[type('M',(),{'a':0,'b':0,'size':0})]
        end=cur+mb[-1].b+mb[-1].size; xs={}
        for m in mb:
            for q in range(m.size): xs[cur+m.b+q]=lt[m.a+q][1]
        # a syllable broken off at the end of the line is finished to its last letter
        while end<len(flat) and idx[end]==idx[end-1]: end+=1
        H=r['H']; hx=[(h['x'],h['x1']) for h in H]; BX=[b[0] for b in r['bars'] if b[0]<S['x1']-12]; bar=[False]+[any(hx[t-1][0]<b<hx[t][0] for b in BX) for t in range(1,len(hx))]
        bnd=[q for q in range(cur+1,len(flat)+1) if q==len(flat) or idx[q]!=idx[q-1]]; e0=min(range(len(bnd)),key=lambda z:abs(bnd[z]-end)) if bnd else 0; best=None
        if (p,s,k) in force: xs=xs or {cur:float(H[0]['x'])}; ii=idx[cur]+force[p,s,k]; e0=next((n for n,q in enumerate(bnd) if q==len(flat) or idx[q]>=ii),len(bnd)-1)
        for de in ((0,) if (p,s,k) in force else (0,1,-1,2,-2)):                                                # the reader of the words may miss a syllable at the end of the line
            if not 0<=e0+de<len(bnd): continue
            en=bnd[e0+de]; rng=range(cur,en); ky=sorted(q for q in xs if q<en)
            if not ky: continue
            f=(lambda q: np.interp(q,ky,[xs[z] for z in ky])+max(0,q-ky[-1])*13); X=[float(f(q)) for q in rng]
            sy=sorted({idx[q] for q in rng}); vx=[]
            for i_ in sy:
                q=[(n,flat[n]) for n in rng if idx[n]==i_]; v=next((n for n,z in q if z in 'aeiouy' and not(z=='u' and n>rng[0] and flat[n-1]=='q') and not(z=='i' and n==q[0][0] and len(q)>1 and q[1][1] in 'aeiou')),q[0][0]); vx.append(X[v-cur])
            A_=assign(hx,[v-8 for v in vx],len(sy),bar,[SY[i_][1] for i_ in sy],[bool(re.search(r'[:;.]$',SY[i_][0])) for i_ in sy])
            if A_ and (best is None or A_[1]+3.5*abs(de)<best[0]): best=(A_[1]+3.5*abs(de),A_,en,sy)
        A=None
        if best: _,A,end,sy=best
        fl=[list(f) for f in r['flats']]; bars=list(r['bars'])
        if not A: out.append({'at':(p,s,k),'err':'%d heads for %d syllables'%(len(H),len(sy)),'t':' '.join(SY[i][0] for i in sy)}); cur=end; continue
        cut,cost=A; g=''; warn=[]
        if r['clef']: cl='(%s%d)'%r['clef'][:2]
        else: cl='(?)'
        def putbars(lim):
            nonlocal g
            bb=[b for b in bars if b[0]<lim]
            for b in bb: bars.remove(b)
            if lim>1e8 and not re.search(r'[:;.,]$',SY[sy[-1]][0]): bb=[b for b in bb if b[0]<S['x1']-30]
            ks=[b[1] for b in bb]
            if not ks: return
            xsb=[b[0] for b in bb]
            g+=' (::)' if len(ks)>1 and max(xsb)-min(xsb)<26 and len({round(x/6) for x in xsb})>1 else ' (%s)'%max(ks,key=lambda q:',;:'.index(q))
        for j,i in enumerate(sy):
            G=H[cut[j]:cut[j+1]]; x=SY[i]
            putbars(G[0]['x'])
            if x[1] and g: g+=' '
            g+=x[0]+'('+notes(G,fl,None)+')'
            if any(h['e']>.34 for h in G): warn.append(x[0])
        putbars(9e9)
        out.append({'at':(p,s,k),'clef':cl,'g':g,'cost':round(cost,1),'warn':warn,'first':SY[sy[0]][1]}); cur=end
    return out,cur,len(flat)
VEN=open('/tmp/omr36/venite.txt').read() if os.path.exists('/tmp/omr36/venite.txt') else ''
if __name__=='__main__':
    a=sys.argv[1:]; ls=[]
    p0,s0,k0=map(int,a[0].split('.')); p1,s1,k1=map(int,a[1].split('.'))
    for p in range(p0,p1+1):
        for s in (0,1):
            if (p,s)<(p0,s0) or (p,s)>(p1,s1): continue
            B,_=half(p,s); n=len(staves(B))
            for k in range(n):
                if (p,s,k)<(p0,s0,k0) or (p,s,k)>(p1,s1,k1): continue
                ls.append((p,s,k))
    o,c,n=run(ls,VEN)
    for x in o: print(x['at'],x.get('clef',''),x.get('cost',''),x.get('warn',''),x.get('g',x.get('err')),x.get('t','') if 'err' in x else '')
    print(c,'of',n)
