# compares the Latin of the two rites, line by line, with the raw readings of the pages (the words, their order, their punctuation, and the page of each line)
import sys,re,difflib
sys.path.insert(0,'/tmp/wt-viat2/tools/rites')
import viaticum, commendation
def rawtok(f):
    """[(word, page)]"""
    out=[]; pg=None; carry=None
    for l in open('/tmp/qc/out/viat2/'+f,encoding='utf-8').read().split('\n'):
        m=re.match(r'## (\d+)$',l)
        if m: pg=int(m.group(1)); continue
        l=re.sub(r'℣ seq|¶','',l) if 0 else l
        ws=l.split()
        if carry and ws: ws[0]=carry[0]+ws[0]; p0=carry[1]; carry=None; out.append((ws[0],(p0,pg))); ws=ws[1:]
        if ws and re.search(r'[a-zæœáéíóúý]-$',ws[-1]) : carry=(ws[-1][:-1],pg); ws=ws[:-1]
        out+=[(w,pg) for w in ws]
    s=out; return s
def clean_raw(T):
    # the feminine forms in brackets go: "(vel ...)", "vel (...)", "(eam)"; but "(vel Calice", "(a dignioribus", "(quod Deus avertat)" stay
    out=[]; i=0; W=[w for w,_ in T]
    def skip(j):
        while not re.search(r'\)[.,;:]*$',W[j]): j+=1
        return j
    keep=('Calice','a','quod')
    while i<len(W):
        w=W[i]
        if w=='vel' and i+1<len(W) and W[i+1].startswith('('): j=skip(i+1); tail=re.search(r'\)([.,;:]*)$',W[j]).group(1); i=j+1; 
        elif w.startswith('(') and not (w=='(vel' and W[i+1]=='Calice') and w not in('(a','(quod'): j=skip(i); tail=re.search(r'\)([.,;:]*)$',W[j]).group(1); i=j+1
        else: out.append(T[i]); i+=1; continue
        if tail and out: out[-1]=(out[-1][0]+tail,out[-1][1]) if not re.search(r'[.,;:]$',out[-1][0]) or out[-1][0]=='N.' else out[-1]
    return out
def norm(w): return w.replace('*','').replace('⁎','')
def ritetok(R,ed,sel):
    out=[]
    for p in R.RITE['editions'][ed]['parts']:
        for l in p['lines']:
            if l.get('help') or l.get('ref') or l['la']=='-' or l['k']=='S' or not sel(l): continue
            s=l['la']; s=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',s); s=re.sub(r'\[\+[^\]]*\]','',s); s=re.sub(r'\{N[a-z]?\}','N.',s); s=re.sub(r'\{([^{}]*)\}',lambda m:m.group(1).split('|')[0],s)
            pgs=[int(x) for x in re.search(r'pp?\. ([\d-]+)',l['src']).group(1).split('-')]
            out+=[(w,pgs,l) for w in s.split()]
    return out
def cmp(name,R,ed,raw,sel):
    A=[(norm(w),p) for w,p in clean_raw(rawtok(raw))]; A=[x for x in A if x[0] and x[0] not in('℣.','℟.')]
    B=[(norm(w),p,l) for w,p,l in ritetok(R,ed,sel)]; B=[x for x in B if x[0] and x[0] not in('℣.','℟.')]
    print('=====',name,ed,len(A),len(B))
    a,b=[x[0] for x in A],[x[0] for x in B]; pe=0
    for op,i,j,k,m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal':
            cur={}
            for u in range(j-i):
                p=A[i+u][1]; p=p if isinstance(p,tuple) else (p,)
                l=B[k+u][2]; cur.setdefault(id(l),[l,B[k+u][1],set()])[2].update(p)
            for l,pgs,seen in cur.values():
                if not seen<=set(range(pgs[0],pgs[-1]+1)): print('  PAGE',l['la'][:50],pgs,seen); pe+=1
        else: print('  ',op,' '.join(a[max(0,i-2):i]),'| page:',' '.join(a[i:j])[:160],'| rite:',' '.join(b[k:m])[:160])
no=lambda l:l.get('if') in (None,'dyp=rel'); ye=lambda l:l.get('if') in ('prot=yes','dyp=rel&prot=yes'); qu=lambda l:l.get('if')=='dyp=sec'
vi=lambda l:l.get('if') in (None,'via=viat')
cmp('viaticum',viaticum,'1913','raw13a.txt',vi); cmp('viaticum',viaticum,'1930','raw30a.txt',lambda l:1)
cmp('commendation',commendation,'1913','raw13.txt',no); cmp('commendation',commendation,'1930','raw30.txt',no)
cmp('prot',commendation,'1913','raw13p.txt',ye); cmp('prot',commendation,'1930','raw30p.txt',ye)
cmp('questions',commendation,'1913','raw13q.txt',qu); cmp('questions',commendation,'1930','raw30q.txt',qu)
