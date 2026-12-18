"""al62.py: a known text -> its place in the Antiphonary of 1862 -> its notes under its syllables (GABC)"""
import json,glob,re,difflib,bisect,sys,collections
sys.path.insert(0,'/tmp/omr36')
from asm import syl,nfd
import os
OUT=os.environ.get('R62','/tmp/r3/out3')
L='abcdefghijklmnopq'
class Book:
    def __init__(s,t):
        s.rows=[]
        for f in sorted(glob.glob(OUT+'/r%d_*.json'%t)): s.rows+=json.load(open(f))
        s.rows=s.join(s.rows)
        for r in s.rows:                                               # a head at the very end of the staff is the custos
            cx=r['clef'][2]+12 if r['clef'] else r['x0']
            H=r['H']=sorted([h for h in r['H'] if h['x']>cx and h['x']>r['x0']+8 and h['x']<r['x1']],key=lambda h:h['x'])
            if not r['custos'] and H and H[-1]['x1']>r['x1']-24 and not(r['bars'] and max(b[0] for b in r['bars'])>H[-1]['x1']-4): r['custos']=[H[-1]['r'],0]; r['H']=H[:-1]
            if not r['custos'] and (r.get('old') or {}).get('custos'): r['custos']=r['old']['custos']
        mg={}
        for r in s.rows: mg[r['at'][1]]=min(mg.get(r['at'][1],9999),r['x0'])
        for r in s.rows: r['ind']=r['x0']-mg[r['at'][1]]
        s.S=[];s.R=[];s.X=[]
        for i,r in enumerate(s.rows):
            for c,x in r['L']:
                for z in nfd(c): s.S.append(z); s.R.append(i); s.X.append(x)
        s.S=''.join(s.S); s.ix=collections.defaultdict(list)
        for i in range(len(s.S)-6): s.ix[s.S[i:i+7]].append(i)
        s.clefs()
    def join(s,R):
        """one printed staff that was cut in two (a hole in the lines) is one row again"""
        out=[]; s.joined=[]
        for r in R:
            p=out[-1] if out else None; oc=(r.get('old') or {}).get('clef')
            if p and p['at'][:2]==r['at'][:2] and abs(p['y']-r['y'])<25 and 0<r['x0']-p['x1']<=100 and not(oc and oc[0] in 'cf') and not(r['clef'] and r['clef'][0] in 'cf' and r['clef'][2]>=r['x0']-20):
                if r['x0']-p['x1']>72: p['hole']=1
                m=(p['x1']-12+r['x0'])/2 if r['x0']-p['x1']<=72 else p['x1']+24
                lim=r['x0']-48 if r['x0']-p['x1']>72 else m
                a=[h for h in p['H'] if h['x']<m]; b=[h for h in r['H'] if h['x']>=lim and not any(abs(h['x']-q['x'])<14 for q in a)]
                b+= [h for h in p['H'] if h['x']>=m and not any(abs(h['x']-q['x'])<14 for q in b)]
                p['H']=sorted(a+b,key=lambda h:h['x']); p['bars']=sorted(p['bars']+[q for q in r['bars'] if not any(abs(q[0]-z[0])<14 for z in p['bars'])]); p['flats']+=[f for f in r['flats'] if not any(abs(f[0]-z[0])<14 for z in p['flats'])]; p['nat']=p.get('nat',[])+r.get('nat',[])
                lx=max([x for c,x in p['L']],default=0); p['L']+=[q for q in r['L'] if q[1]>lx+6]; p['custos']=r['custos']; p['x1']=r['x1']; p['same']=p.get('same') and r.get('same'); p['end']=r['at']
                if p.get('old') and r.get('old'): p['old']=dict(p['old'],custos=r['old'].get('custos'))
                s.joined.append((p['at'],r['at'])); continue
            out.append(r)
        return out
    def clefs(s):
        """a clef read in doubt is settled by the custos of the line before"""
        R=s.rows; s.mended=collections.Counter()
        for r in R:
            if r['clef']: r['clef'][1]=int(round(r['clef'][1]))
        if os.environ.get('EDGE','1')=='1':
            import edge
            EY=json.load(open('/tmp/omr36/eye.json')) if os.path.exists('/tmp/omr36/eye.json') else {}; by={tuple(r['at']):r for r in R}; ok=set()
            for k,e in EY.items():                                         # line ends read by eye from the page
                p=by.get(tuple(map(int,k.split('.'))))
                if not p: continue
                r=R[R.index(p)+1]
                if 'lastc' in e: p['H'].append({'x':p['x1']-30,'x1':p['x1']-6,'r':p['custos'][0] if e['lastc'] is True else e['lastc'],'k':e.get('k','s'),'e':.4})
                if 'cu' in e: p['custos']=None if e['cu'] is None else [e['cu'],0]
                if e.get('drop'): r['H']=sorted(r['H'],key=lambda h:h['x'])[1:]
                if 'first' in e: x=min(h['x'] for h in r['H']); r['H'].insert(0,{'x':x-30,'x1':x-6,'r':e['first'],'k':'s','e':.4})
                if 'pc' in e: p['clef']=[e['pc'][0],int(e['pc'][1]),p['x0']]
                if 'rc' in e: r['clef']=[e['rc'][0],int(e['rc'][1]),r['x0']]
                ok.add(tuple(r['at'])); p['eye']=1
            s.ok=ok
            for p,r in zip(R,R[1:]):
                if not(p['clef'] and r['clef'] and p['clef'][0] in 'cf' and r['clef'][0] in 'cf' and r['H']) or r['at'][1]-p['at'][1]>1: continue
                if tuple(r['at']) in ok or p['custos'] and edge.st(p,p['custos'][0])==edge.st(r,r['H'][0]['r']): continue
                try: m=edge.mend(p,r)
                except (KeyError,FileNotFoundError): m='nostrip'
                s.mended[m]+=1
                if m and m!='nostrip': r['mend']=m
        for i,r in enumerate(R):
            c=r['clef']
            if os.environ.get('EDGE','1')=='1' and tuple(r['at']) in s.ok: continue
            if c: c[1]=int(round(c[1]))
            p=R[i-1] if i else None
            if p and p['custos'] and p['clef'] and r['H']:
                want=p['custos'][0]-(p['clef'][1]-1)*2+(0 if p['clef'][0]=='c' else 4)          # steps from c, f being 4 lower ... (c=0, f=-4 => +4)
                def st(q): return r['H'][0]['r']-(q[1]-1)*2+(0 if q[0]=='c' else 4)
                if not c or c[0]=='?' or st(c)!=want:
                    o=[q for q in (['c',4],['c',3],['c',2],['f',3],['f',4],['c',1],['f',2]) if st(q)==want]; same=[q for q in o if c and (q[0]==c[0] or q[1]==c[1])] or [q for q in o if q==p['clef'][:2]]
                    if same: r['clef']=[same[0][0],same[0][1],(c or [0,0,r['x0']])[2]]; r['clefix']=1
                    else: r['clefbad']=1
            if not r['clef'] or r['clef'][0]=='?': r['clef']=list(p['clef']) if p and p['clef'] else ['c',4,r['x0']]; r['clefbad']=1
    def find(s,T,n=4):
        """places where the letters T stand: [(score, start, end)]"""
        V=collections.Counter(); K=min(len(T),220)
        for k in range(0,max(1,K-6)):
            for i in s.ix.get(T[k:k+7],()): V[(i-k)//12]+=1
        out=[]
        for d,_ in V.most_common(12):
            a=max(0,d*12-14); w=s.S[a:a+int(len(T)*1.12)+40]; sm=difflib.SequenceMatcher(None,T,w,autojunk=False); mb=[m for m in sm.get_matching_blocks() if m.size>1]
            if not mb: continue
            # blocks torn off at the ends by foreign words between are dropped
            while len(mb)>1 and mb[-1].size<9 and (mb[-1].b-mb[-2].b-mb[-2].size)-(mb[-1].a-mb[-2].a-mb[-2].size)>7: mb.pop()
            while len(mb)>1 and mb[0].size<9 and (mb[1].b-mb[0].b-mb[0].size)-(mb[1].a-mb[0].a-mb[0].size)>7: mb.pop(0)
            sc=sum(m.size for m in mb)/len(T)
            if not any(abs(a+mb[0].b-mb[0].a-o[1])<30 for o in out): out.append((sc,a+mb[0].b-mb[0].a,[(m.a,a+m.b,m.size) for m in mb]))
        return sorted(out,key=lambda o:-o[0])[:n]
def pitch(r,h): return h['r']+3
def build(B,text,hit):
    """-> {'g': gabc, 'rows': [...], 'warn': [...]}"""
    SY=[]; mk={}; pend=None
    for w in re.sub(r'<[^>]+>','',text).split():
        if w=='*': pend='*'; continue
        if w[0]=='℣': pend='V'; continue
        if not nfd(w): continue
        if pend: mk[len(SY)]=pend; pend=None
        q=syl(w)
        for j,x in enumerate(q): SY.append([x,j==0,j==len(q)-1])
    flat='';idx=[]
    for i,(x,_,_) in enumerate(SY):
        for z in nfd(x): flat+=z; idx.append(i)
    at={}
    for a,b,n in hit[2]:
        for q in range(n): at[a+q]=b+q
    ks=sorted(at); r0,r1=B.R[at[ks[0]]],B.R[at[ks[-1]]]; warn=[]
    # each syllable: row and x of its vowel
    pos=[None]*len(SY)
    for i in range(len(SY)):
        le=[q for q in range(len(flat)) if idx[q]==i]; v=[q for q in le if flat[q] in 'aeiouy' and not(flat[q]=='u' and q>le[0] and flat[q-1]=='q')] or le
        g=[q for q in v+le if q in at]
        if g:
            q=g[0]; xv=B.X[at[q]]; f=le[0]; xf=B.X[at[f]] if f in at and B.R[at[f]]==B.R[at[q]] else xv-19*(v[0]-f)
            pos[i]=(B.R[at[q]],xv*(1-PA['fl'])+xf*PA['fl'],q==v[0])
    known=[i for i in range(len(SY)) if pos[i]]; 
    if len(known)<.6*len(SY): return {'err':'words','n':len(SY),'known':len(known)}
    for i in range(len(SY)):
        if pos[i]: continue
        a=max([k for k in known if k<i],default=None); b=min([k for k in known if k>i],default=None); warn.append('word?'+SY[i][0])
        if a is not None and b is not None and pos[a][0]==pos[b][0]: f=(i-a)/(b-a); pos[i]=(pos[a][0],pos[a][1]+f*(pos[b][1]-pos[a][1]),False)
        elif a is not None and (b is None or i-a<=b-i): pos[i]=(pos[a][0],pos[a][1]+48*(i-a),False)
        else: pos[i]=(pos[b][0],pos[b][1]-48*(b-i),False)
    # the book's initial stands in the margin of the staff where the piece begins (its letter is not in the words read under the staff):
    # a first syllable found on the line before the second one is the initial of the next line, sung to that line's first notes
    if len(SY)>1 and pos[0][0]<pos[1][0]:
        H1=sorted(B.rows[pos[1][0]]['H'],key=lambda h:h['x'])
        if H1 and H1[0]['x']<pos[1][1]-12: pos[0]=(pos[1][0],H1[0]['x']-6,True); warn.append('initial moved')
    g='';out=[];CU=[];keys=[];clef=None; rows=sorted({p[0] for p in pos}); rows=list(range(rows[0],rows[-1]+1))
    if len(rows)>14: return {'err':'rows %d'%len(rows)}
    for ri in rows:
        r=B.rows[ri]; I=[i for i in range(len(SY)) if pos[i][0]==ri]; H=sorted(r['H'],key=lambda h:h['x']); bars=sorted(r['bars']); dbl=[(a[0]+b[0])/2 for a,b in zip(bars,bars[1:]) if b[0]-a[0]<26 and a[1]>2.5 and b[1]>2.5]
        if ri==rows[0] and I:
            x=pos[I[0]][1]; c=[d for d in dbl if d<x-20]; lo=max(c) if c and I[0]==0 and len([i for i in I])and not any(h['x']>max(c) and h['x']<x-120 for h in []) else 0; 
            H=[h for h in H if h['x']>lo]; bars=[b for b in bars if b[0]>lo+14]
        if ri==rows[-1] and I:
            x=pos[I[-1]][1]; c=[d for d in dbl if d>x-5]; hi=min(c) if c else 1e9; H=[h for h in H if h['x']<hi]; bars=[b for b in bars if b[0]<hi+14]
        if not H: warn.append('no notes'); continue
        cl='(%s%d)'%(r['clef'][0],r['clef'][1])
        if clef is None: g+=cl+' '
        elif cl!=clef: g+='(%s) '%('z0::'+cl[1:-1] if 0 else cl[1:-1])
        clef=cl
        if r.get('clefbad'): warn.append('clef')
        BX=[]; k=0
        while k<len(bars):
            b=bars[k]
            if k+1<len(bars) and bars[k+1][0]-b[0]<26 and b[1]>2.5 and bars[k+1][1]>2.5: BX.append((b[0],'::')); k+=2; continue
            if b[1]>1.55: BX.append((b[0],':' if b[1]>2.55 else ';'))
            k+=1
        res=assign(H,I,pos,SY,[b for b in BX],bool(out or g.count('(')>1)); CU.append(res and [res[0],res[2]])
        if res is None: warn.append('%d notes for %d syllables'%(len(H),len(I))); return {'err':warn[-1],'warn':warn}
        cut,cost,lead=res; FL=[[f[0],int(round(f[1])),False,'x'] for f in r['flats']]+[[f[0],int(f[1]),False,'y'] for f in r.get('nat',[])]; FL.sort(); hx0=H[0]['x']; KEY=[f for f in FL if f[3]=='x' and f[0]<hx0 and f[0]<r['x0']+110]; FL=[f for f in FL if f not in KEY]; keys.append(bool(KEY))
        def neume(G):
            o='';P=None
            for h in G:
                sg=''
                for f in FL:
                    if not f[2] and f[0]<h['x']: sg+=L[f[1]+3]+f[3]; f[2]=True
                if KEY and not KEY[0][2] and h['r']==round(KEY[0][1]) and not any(f[0]<h['x'] for f in FL): sg+='{K}'; KEY[0][2]=True
                c=L[h['r']+3]
                if P is not None and (h['x']-P['x1']>9 or sg): o+='/'
                o+=sg
                o+=c.upper() if h['k']=='d' else c; P=h
            return o
        bb=list(BX)
        def putbars(x):
            nonlocal g
            while bb and bb[0][0]<x: g+=' (%s) '%bb.pop(0)[1]
        e=0
        if lead: 
            g=g.rstrip(); 
            g+='('+neume(H[:lead])+')'; e=lead
        for j,i in enumerate(I):
            G=H[e:cut[j]]; e=cut[j]; putbars(G[0]['x'])
            if i in mk:
                g=g.rstrip(); b_=re.search(r'\((::|:|;)\)$',g); g=g[:b_.start()].rstrip() if b_ else g; g+=(' *(%s) '%(b_[1] if b_ else '')) if mk[i]=='*' else ' <sp>V/</sp>.(::) '
            if SY[i][1] and not g.endswith(' '): g+=' '
            # a bar inside the notes of a syllable
            s_='';K=[G[0]]
            for h in G[1:]:
                if bb and bb[0][0]<h['x']: s_+='('+neume(K)+')('+bb.pop(0)[1]+')'; K=[]
                K.append(h)
            g+=SY[i][0]+s_+'('+neume(K)+')'
        putbars(1e9); out.append((r['at'],round(cost,1)))
        for h in H:
            if h['e']>.32: warn.append('height')
    # the flat beside the clef on every line: it belongs to the clef; on some lines only: written where its note first comes
    if keys and all(keys): g=g.replace('{K}',''); g=re.sub(r'\((c|f)(\d)\)',r'(\1b\2)',g)
    else: g=g.replace('{K}',L[5+3]+'x')
    return {'key':keys,'g':re.sub(r'\s+',' ',g).strip(),'cuts':CU,'SY':SY,'mk':mk,'rows':out,'warn':warn,'score':round(hit[0],3)}
PA=dict(off=15,r=.4,l=.75,tight=18,tc=.5,wide=.05,bar=1.,lead=1,wb=3.,fl=.3)
def assign(H,I,pos,SY,BX,cont):
    """notes H to the syllables I of a row"""
    n,m=len(I),len(H); INF=1e9
    if n==0: return ([],0,m) if cont else None
    if m<n: return None
    sx=[pos[i][1]-PA['off'] for i in I]; nb=[SY[i][1] for i in I]; hx=[h['x'] for h in H]; bar=[0]+[max([30 if k_=='::' else 1 for b,k_ in BX if H[t-1]['x']<b<H[t]['x']] or [0]) for t in range(1,m)]; C={(0,0):0.}; P={}
    for l in range(1,min(m-n,14)+1 if cont else 1): C[(l,0)]=PA['lead']+l*.2 if (sx[0]-hx[0])>45 else INF
    for j in range(1,n+1):
        for e in range(j,m-(n-j)+1):
            best=INF;bb=None
            for b in range(e-1,j-2,-1):
                c=C.get((b,j-1),INF)
                if c>=INF: continue
                d=(hx[b]-sx[j-1])/26.; c+=d*d*(PA['r'] if d>0 else PA['l'])
                if b: 
                    gp=hx[b]-H[b-1]['x1']; c+=0 if gp>PA['tight'] or bar[b] else (PA['tight']-gp)*PA['tc']; c+=PA['wb'] if bar[b] and not nb[j-1] else 0
                for t in range(b+1,e):
                    gp=hx[t]-H[t-1]['x1']; c+=max(0,gp-12)*PA['wide']
                    if bar[t]: c+=PA['bar']*bar[t]
                if c<best: best=c;bb=b
            if bb is not None: C[(e,j)]=best; P[(e,j)]=bb
    if C.get((m,n),INF)>=INF: return None
    cut=[];e=m
    for j in range(n,0,-1): cut.append(e); e=P[(e,j)]
    return cut[::-1],C[(m,n)],e
