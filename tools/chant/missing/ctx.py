"""ctx.py: for each wanted text the places in the books where its words stand together, with what goes before and after"""
import json,glob,re,unicodedata,os,sys,pickle
nf=lambda t:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')) if not unicodedata.combining(c)))
S='/tmp/claude-0/s/397270239298/scratchpad/vis/vision_'
B={'62-1':'/tmp/r3/vis/antiphonarium_1862_t1','62-2':'/tmp/r3/vis/antiphonarium_1862_t2','A33':S+'antiphonarium_1933','M36':S+'matutinum_1936','P13':S+'1913_Processionarium_Cormier','P30':S+'1930_Processionarium','C11':S+'completorium_1911','C49':S+'completorium_1849','V00':S+'vesperale_1900','S23':S+'supplementum_vesperarum_1923','T27':S+'triduo_1927','BMV95':S+'officium_bmv_1895','H90':S+'hebdomada_sancta_1890'}
C='/tmp/qc/out/chant33/words.pkl'
if os.path.exists(C): D=pickle.load(open(C,'rb'))
else:
    D={}
    for k,d in B.items():
        W=[]
        for f in sorted(glob.glob(d+'/*.json')):
            try: J=json.load(open(f),strict=False)
            except Exception: continue
            n=int(re.search(r'(\d+)\.json',f)[1]); L=J.get('lines',J) if isinstance(J,dict) else J
            T=[(x.get('text') or x.get('t') or '') if isinstance(x,dict) else (x[0] if isinstance(x,list) and x and isinstance(x[0],str) else str(x)) for x in L]
            for w in re.split(r'\s+',' '.join(T)): 
                if nf(w): W.append((n,w,nf(w)))
        D[k]=W; print(k,len(W))
    pickle.dump(D,open(C,'wb'))
def find(q,mn=.8):
    """q's letters as a run in the letters of the book (hyphens in sung text do not matter)"""
    import difflib
    out=[]; q=nf(q); key=[q[i:i+9] for i in range(0,max(1,len(q)-8),5)]
    for k,W in D.items():
        s=''.join(w[2] for w in W); pos=[]; p=0
        for w in W: pos.append(p); p+=len(w[2])
        import bisect; hit={}
        for i,g in enumerate(key):
            for m in re.finditer(re.escape(g),s): a=m.start()-i*5; hit[round(a/6)]=hit.get(round(a/6),0)+1
        done=[]
        for a6,n in sorted(hit.items(),key=lambda z:-z[1]):
            nn=n+hit.get(a6-1,0)+hit.get(a6+1,0)
            if nn<mn*.5*len(key): continue
            a=max(0,a6*6); 
            if any(abs(a-z)<len(q) for z in done): continue
            r=difflib.SequenceMatcher(None,q,s[max(0,a-6):a+len(q)+10],autojunk=False); sc=sum(x.size for x in r.get_matching_blocks() if x.size>2)/len(q)
            if sc>=mn:
                done.append(a); i=bisect.bisect_right(pos,a+3)-1; j=bisect.bisect_right(pos,a+len(q))
                out.append((round(sc,2),k,W[i][0],' '.join(w[1] for w in W[max(0,i-9):i])+' ▶'+' '.join(w[1] for w in W[i:j+1])+'◀ '+' '.join(w[1] for w in W[j+1:j+9])))
    return sorted(out,key=lambda z:-z[0])
if __name__=='__main__':
    R=json.load(open('/tmp/qc/out/chant33/todo56.json')); seen=set()
    for r in R[int(sys.argv[1]):int(sys.argv[2])]:
        la=re.sub(r'^℣\.','',r[5]); 
        if nf(la) in seen: continue
        seen.add(nf(la)); print('##',r[0],r[2],r[3],r[4],la)
        for z in find(la)[:7]: print('   ',z[0],z[1],z[2],z[3][:230])
