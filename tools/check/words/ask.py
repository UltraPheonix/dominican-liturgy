"""ask.py RITE: for every unsupported word: what stands at that place in each reading of the book (found by the words around it)"""
import pickle,re,glob,json,sys,collections,os,difflib
R=sys.argv[1]; sys.argv=['x',R]; src=open('/tmp/qc/tri/tri.py').read().split('P=set()')[0]; exec(src)
c='/tmp/qc/tri/seq_%s.pkl'%R
if os.path.exists(c): Q=pickle.load(open(c,'rb'))
else:
    Q=[]
    for d in SRC:
        w=[]
        for f in sorted(glob.glob(d+'/*.json')):
            n=int(re.search(r'(\d+)\.json',f)[1]); T=re.sub(r'<[^>]+>',' ',text(f)); T=re.sub(r'(\w)[-¬­]\s*\n\s*(?=\w)',r'\1',T); T=re.sub(r'(\w)-\s+(?=[a-zà-ÿ])',r'\1',T)
            w+=[(x,y,n) for x,y in ((fold(y),y) for y in re.split(r'[\s/|]+',T)) if x]
        Q.append(w)
    pickle.dump(Q,open(c,'wb'))
I=[]
for w in Q:
    ix=collections.defaultdict(list)
    for i in range(len(w)-1): ix[(w[i][0],w[i+1][0])].append(i)
    I.append(ix)
L=pickle.load(open('/tmp/qc/tri/left_%s.pkl'%R,'rb')); NAME=re.compile(r'Ora pro nobis|Conf[eé]ssor D[oó]mini|^O? ?[Ss]anct[ea]|sidus|cóntulit sanct|Spons[ae]|beát[ea] |^℣|Mart[yý]r')
EN=set('the and of to shall that thou thy he his for they their with is which lord god upon unto from all be not my hath have it as our we you who him them this was were will by on or so but an i o your'.split())
out=[]; k=collections.Counter()
for s,a,p,q,v in L:
    if v[3][0]=='psalter' or (R=='1909' and v[3][1]=='Prima'): 
        if v[3][0]!='psalter' or sum(x.lower().strip('.,:;') in EN for x in v[2].split())>=2 or R=='1909': continue
    W=[(fold(x),x) for x in v[2].split()]; W=[x for x in W if x[0]]
    if sum(x[1].lower().strip('.,:;') in EN for x in W)>=2: continue
    j=next((i for i,x in enumerate(W) if x[0]==a and (i==0 or W[i-1][0]==p or not p)),None)
    if j is None: continue
    ans=[]
    for di,(w,ix) in enumerate(zip(Q,I)):
        best=None
        # anchors: the pair before, the pair after
        C=[]
        if j>=2: C+=[i+2 for i in ix.get((W[j-2][0],W[j-1][0]),[])]
        if j+2<len(W): C+=[i-1 for i in ix.get((W[j+1][0],W[j+2][0]),[])]
        for i in C[:400]:
            if not 0<=i<len(w): continue
            ctx=[x[0] for x in w[max(0,i-3):i+5]]; me=[x[0] for x in W[max(0,j-3):j+5]]
            sc=difflib.SequenceMatcher(None,' '.join(ctx),' '.join(me),autojunk=False).ratio()
            if best is None or sc>best[0]: best=(sc,i)
        if best and best[0]>.55: i=best[1]; ans.append((round(best[0],2),w[i][2],' '.join(x[1] for x in w[max(0,i-1):i+2]),w[i][0],SRC[Q.index(w)] if False else di))
    k['found' if ans else 'nowhere']+=1; out.append((a,W[j][1],v[2],v[3],v[4],ans,s))
print(R,len(out),k); pickle.dump(out,open('/tmp/qc/tri/ask_%s.pkl'%R,'wb'))
