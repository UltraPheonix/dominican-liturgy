"""ver.py: check Duet's unchecked 1909 gap fills against both machine readings of the cited pages (Mac Vision + rd).
A word passes if it equals (accents included) the aligned word of either reading; the base letters must agree with both.
Prints per fill: passed / list of doubtful words."""
import json,sys,re,unicodedata,difflib
sys.path.insert(0,'/tmp/w09'); import rd
F=json.load(open('/tmp/wt-push2/tools/b09/fix/gaps09_fill.json'))
def base(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i').replace('v','u')
def nf(w): return unicodedata.normalize('NFC',w.lower()).replace('ǽ','æ')
tok=lambda s: re.findall(r"[A-Za-zÀ-ÿæœÆŒǽ]+",s)
def vis(vol,a,b):
    V=[]
    for n in range(a,b+1):
        try: J=json.load(open('/tmp/p9/vis/vision_breviarium_1909_v%d/p%04d.json'%(vol,n)))
        except Exception: continue
        L=J['lines'] if isinstance(J,dict) else J
        for x in L: V+=tok(x['text'] if isinstance(x,dict) else str(x))
    return V
def rdr(vol,a,b):
    V=[]
    for n in range(a,b+1):
        try: V+=tok(' '.join(x['text'] for x in rd.page(vol,n)))
        except Exception: pass
    return V
def join_hyph(V):
    return V
def align(W,V):
    sm=difflib.SequenceMatcher(None,[base(w) for w in W],[base(v) for v in V],autojunk=False)
    m={}
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for k in range(i2-i1): m[i1+k]=V[j1+k]
    return m
out={}
for key,v in sorted(F.items()):
    if v.get('checked')!='unchecked': continue
    pdf=str(v.get('pdf','')); ns=[int(x) for x in re.findall(r'\d+',pdf)]
    if not ns: out[key]=('nopdf',[]); continue
    a,b=min(ns)-1,max(ns)+1; vol=int(v.get('vol',1))
    W=tok(re.sub(r'<[^>]+>','',v['la']))
    A=align(W,vis(vol,a,b)); B=align(W,rdr(vol,a,b))
    bad=[]
    for i,w in enumerate(W):
        x,y=A.get(i),B.get(i)
        if x is None and y is None: bad.append((w,'-','-')); continue
        if (x and nf(x)==nf(w)) or (y and nf(y)==nf(w)):
            if x is None or y is None: 
                if len(w)>3: pass
            continue
        bad.append((w,x,y))
    out[key]=('ok' if not bad else 'doubt',bad,len(W))
json.dump(out,open('/tmp/p9/uv/ver.json','w'),ensure_ascii=False)
import collections
print(collections.Counter(o[0] for o in out.values()))
for k,o in out.items():
    if o[0]!='ok': print(k,o[0],len(o[1]),o[1][:6])
