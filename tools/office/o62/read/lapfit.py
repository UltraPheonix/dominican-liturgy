"""lapfit.py find|sheet|take DATE1 DATE2 [DIR=/tmp/w62/draft]: the fourth reading (the laptop's text recogniser, /tmp/w62/lap/vision_brev62, read/lap.py) against every Latin line of those days:
stops, capitals, accents and brackets of the lines whose place in the book is certain; words are shown apart. Written 25 Dec 2026, after it had found a wrong prayer on 1 February.
find  -> /tmp/w62/lapfit.pkl and a list with numbers;  sheet A B OUT.png -> the places A to B cut out of the page;  take -> ../lap62.json {line: line as the page has it}
A place that is not to be taken stands in lapno.txt ("before [ours|page] after" as the list prints it)."""
import sys,re,json,os,datetime,collections,difflib,unicodedata,pickle
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lap
nfc=lambda t:unicodedata.normalize('NFC',t); L_='A-Za-zæœÆŒáéíóúýǽÁÉÍÓÚÝǼëïäöüËÏ'
fold=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i')) if not unicodedata.combining(c) and c.isalpha())
def stream(v,a,b):
    w=[]; carry=None
    for p,l in lap.text(v,a,b):
        ws=re.sub(r'[|•\u2194]',' ',l).split()
        if not ws: continue
        if carry: ws[0]=carry[0]+ws[0]; carry=None
        if re.search('[%s]-$'%L_,ws[-1]): carry=(ws.pop()[:-1],p)
        for x in ws:
            f=fold(x)
            if f: m=re.search(r'([.,:;!?]+)[^%s]*$'%L_,x); w.append((nfc(x),f,p,m[1][0] if m else '','(' in x,')' in x))
            elif w and x.strip() in ('(',')'): pass
    return w
S={v:stream(v,a,b) for v,a,b in (('prior',8,750),('altera',8,678))}; IDX={}
for v in S:
    d=collections.defaultdict(list)
    for i,x in enumerate(S[v]): d[x[1]].append(i)
    IDX[v]=d
def find(ws):
    best=(0,None,None)
    for v in S:
        c=collections.Counter()
        for k,w in enumerate(ws):
            L=IDX[v].get(w,())
            if len(L)<=60:
                for i in L: c[(i-k)//4]+=1
        for q,n in c.most_common(6):
            a=max(0,q*4-6); seg=S[v][a:a+len(ws)+16]; sm=difflib.SequenceMatcher(None,ws,[x[1] for x in seg],autojunk=False); r=sum(m.size for m in sm.get_matching_blocks())/len(ws)
            if r>best[0]: best=(r,v,a,sm)
        if best[0]>.985: break
    return best
TAG=re.compile(r'<r>[^<]*</r>|<[nk]>.*?</[nk]>|<h>.*?</h>|⟦\w*⟧|<[^>]*>'); W=re.compile('[%s]+'%L_)
def words(l):
    """the words of a line of ours: (start, end, word, the stop after it, bracket before, bracket after)"""
    skip=[m.span() for m in TAG.finditer(l)]; out=[]
    for m in W.finditer(l):
        if any(a<=m.start()<b for a,b in skip): continue
        t=l[m.end():m.end()+3]; s=re.match(r'\)?([.,:;!?])',t); out.append((m.start(),m.end(),m[0],s[1] if s else '',l[m.start()-1:m.start()]=='(',')' in t[:2]))
    return out
def lines(D,d1,d2):
    C=json.load(open(D+'/common.json')); C=C.get('b',C); d=datetime.date.fromisoformat(d1); seen=collections.OrderedDict()
    while d<=datetime.date.fromisoformat(d2):
        f='%s/%d/%02d-%02d.json'%(D,d.year,d.month,d.day)
        if os.path.exists(f):
            X=json.load(open(f))
            for h,rows in X['h'].items():
                for r in rows:
                    t=X['b'].get(r[0]) or C.get(r[0]) or ''
                    if t.startswith('<h>Martyrolog'): continue
                    for l in t.split('\n'):
                        if l[:1]=='§' or l.startswith(('<h>','⟦f⟧<n>','<n>')) or l in seen: continue
                        seen[l]=(d.isoformat(),h)
        d+=datetime.timedelta(1)
    return seen
ac=lambda w:nfc(w).lower().replace('j','i').strip('.,:;!?()*†-—–[]"“”’‘\'')
def look(D,d1,d2):
    out=[]; n=collections.Counter()
    for l,(d,h) in lines(D,d1,d2).items():
        w=words(l); F=[fold(x[2]) for x in w]
        if len(F)<4: continue
        n['lines']+=1; r,v,a,sm=(find(F)+(None,))[:4] if True else 0
        if r<.9: n['no certain place']+=1; out.append(dict(k='place',l=l,d=d,h=h,r=round(r,2),v=v,p=S[v][a][2] if v else '')); continue
        B=[o for o in sm.get_opcodes()]; eq=[o for o in B if o[0]=='equal']
        prs=[(i,j) for o in eq for i,j in zip(range(o[1],o[2]),range(o[3],o[4]))]
        if eq and eq[0][1]==1 and eq[0][3]>=1 and len(F[0])>2 and F[0].endswith(S[v][a+eq[0][3]-1][1]) and len(S[v][a+eq[0][3]-1][1])>=max(2,len(F[0])-3): prs=[(0,eq[0][3]-1)]+prs
        for i,j in prs:
            x,y=w[i],S[v][a+j]; ctx=lambda A,Z: ' '.join(q[2] for q in w[max(0,i-2):i+1])+' [%s|%s] '%(A or '_',Z or '_')+' '.join(q[2] for q in w[i+1:i+3])
            e=dict(l=l,d=d,h=h,v=v,p=y[2],i=i)
            if i<len(w)-1 and x[3]!=y[3]: out.append(dict(e,k='stop',a=x[3],b=y[3],nx=S[v][a+j+1][0] if a+j+1<len(S[v]) else '',c=ctx(x[3],y[3])))
            if x[4]!=y[4] or x[5]!=y[5]: out.append(dict(e,k='bracket',a='(' if x[4] else ')' if x[5] else '',b='(' if y[4] else ')' if y[5] else '',c=ctx('(' if x[4] else ')' if x[5] else '','(' if y[4] else ')' if y[5] else '')))
            y0=ac(y[0]); x0=ac(x[2])
            pre=re.sub(r'\s+$','',l[:x[0]])[-1:]
            if i and i!=len(w)-0 and pre not in '*>(' and len(y0)>1 and not y[0][1:3].isupper() and fold(x0)==fold(y0) and x[2][0].isupper()!=re.sub('^[^%s]+'%L_,'',y[0])[:1].isupper(): out.append(dict(e,k='capital',a=x[2],b=y[0],c=ctx(x[2],y[0])))
            if i and x0!=y0 and re.search('[áéíóúýǽ]',y0) and len(y0)==len(x0): out.append(dict(e,k='accent',a=x[2],b=y[0],c=ctx(x[2],y[0])))
    print(dict(n),collections.Counter(o['k'] for o in out)); return out
def no(): p=HERE+'/lapno.txt'; return set(x.rstrip('\n') for x in open(p,encoding='utf-8')) if os.path.exists(p) else set()
def change(l,E):
    """the line with these places as the page has them"""
    w=words(l)
    for e in sorted(E,key=lambda e:(-e['i'],e['k']!='stop')):
        s,t,x=w[e['i']][:3]
        if e['k']=='stop':
            m=re.match(r'\)?[.,:;!?]|\)',l[t:]); z=t+(m.end() if m else 0); br=')' if m and m[0][0]==')' else ''; l=l[:t]+br+e['b']+l[z:]
            if e['i']+1<len(w):
                q=words(l)[e['i']+1]; n=re.sub('^[^%s]+'%L_,'',e['nx']); f=q[2][0]
                if n and fold(n[:1])==fold(f) and n[0].isupper()!=f.isupper(): l=l[:q[0]]+(f.upper() if n[0].isupper() else f.lower())+l[q[0]+1:]
        elif e['k']=='capital': f=re.sub('^[^%s]+'%L_,'',e['b'])[:1]; l=l[:s]+(x[0].upper() if f.isupper() else x[0].lower())+l[s+1:]
        elif e['k']=='accent': y=ac(e['b']); y=y[0].upper()+y[1:] if re.sub('^[^%s]+'%L_,'',e['b'])[0].isupper() else y; l=l[:s]+y+l[t:]
        elif e['k']=='bracket': pass
    return l
if __name__=='__main__':
    c=sys.argv[1]
    if c=='find':
        D=sys.argv[4] if len(sys.argv)>4 else '/tmp/w62/draft'; O=look(D,*sys.argv[2:4]); N=no(); O=[o for o in O if o['k']=='place' or o['c'] not in N]; seen={}; Q=[]
        for o in O:
            k=(o['k'],o.get('c') or o['l']); 
            if k in seen: seen[k]['also'].append(o); continue
            o['also']=[]; seen[k]=o; Q.append(o)
        Q.sort(key=lambda o:('stop','capital','accent','bracket','place').index(o['k'])); pickle.dump(Q,open('/tmp/w62/lapfit.pkl','wb'))
        for n,o in enumerate(Q): print(n,o['k'],o['d'][5:],o['h'][:3],o['v'] and o['v'][0]+o['p'],o.get('c') or str(o['r'])+' '+TAG.sub('',o['l'])[:110])
    if c=='sheet':
        import crops; Q=pickle.load(open('/tmp/w62/lapfit.pkl','rb')); a,b=int(sys.argv[2]),int(sys.argv[3])
        I=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(a,min(b,len(Q))); crops.sheet(sys.argv[4],[(Q[n]['v'],Q[n]['p'],re.sub(r' \[.*?\]','',Q[n]['c']) if 'c' in Q[n] else TAG.sub('',Q[n]['l'])[:40],'%d: %s'%(n,Q[n].get('c') or 'place')) for n in I])
    if c=='same':          # capitals whose small letter has the same shape: these need the eye
        Q=pickle.load(open('/tmp/w62/lapfit.pkl','rb')); print(','.join(str(n) for n,o in enumerate(Q) if o['k']=='capital' and fold(o['a'])[0] in 'cosuvwxzpk'))
    if c=='take':
        Q=pickle.load(open('/tmp/w62/lapfit.pkl','rb')); N=no(); p=HERE+'/../lap62.json'; J=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else {}; B=collections.OrderedDict()
        for o in Q:
            for e in [o]+o['also']:
                if e['k'] in('place','bracket') or o['c'] in N: continue
                B.setdefault(e['l'],[]).append(e)
        inv={v:k for k,v in J.items()}
        own=json.load(open(HERE+'/lapown.json',encoding='utf-8'))          # what is no single stop or capital: [before, after]
        for l in lines('/tmp/w62/draft',*sys.argv[2:4]):
            if any(x in l or x in change(l,B.get(l,[])) for x,y in own): B.setdefault(l,[])
        for l,E in B.items():
            m=change(l,E)
            for x,y in own: m=m.replace(x,y)
            if m!=l: J[inv.get(l,l)]=m
        json.dump(J,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=0); print(len(B),'lines changed;',len(J),'in lap62.json')
