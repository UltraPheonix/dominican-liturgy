"""tri.py RITE: every Latin word of the Office against the two machine readings of its own Breviary: a word is supported when it stands with a neighbour (word pair) in one of the readings.
Reports the words that no reading has in that place."""
import json,re,glob,unicodedata,collections,sys,pickle,os
R=sys.argv[1]; W='/tmp/wt-push2/data/%s/'%('office1909' if R=='1909' else 'office')
def fold(t):
    t=t.lower().replace('ǽ','ae').replace('æ','ae').replace('œ','oe').replace('ë','e').replace('j','i'); return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)))
SRC={'1909':['/tmp/w09/breviarium_1909_v1','/tmp/w09/breviarium_1909_v2','/tmp/w09/vision_breviarium_1909_v1','/tmp/w09/vision_breviarium_1909_v2'],'1954':['/home/claude/b1924/breviarium_1924','/home/claude/b1924/vision_breviarium_1924']}[R]
def text(f):
    try: J=json.loads(open(f,encoding='utf-8',errors='ignore').read(),strict=False)
    except Exception: return ''
    if isinstance(J,dict):
        for k in('lines','blocks','text','md','markdown'):
            if k in J: J=J[k]; break
    if isinstance(J,str): return J
    out=[]
    for x in J if isinstance(J,list) else []:
        t=x if isinstance(x,str) else (x.get('text') or x.get('content') or '') if isinstance(x,dict) else ' '.join(str(y) for y in x) if isinstance(x,list) else ''
        out.append(t)
    return '\n'.join(out)
P=set(); V=collections.Counter(); 
for d in SRC:
    fs=sorted(glob.glob(d+'/*.json')); tot=0
    T='\n'.join(text(f) for f in fs); T=re.sub(r'<[^>]+>',' ',T); T=re.sub(r'(\w)[-¬­]\s*\n\s*(?=\w)',r'\1',T); T=re.sub(r'(\w)-\s+(?=[a-zà-ÿ])',r'\1',T)
    w=[x for x in (fold(y) for y in re.split(r'[\s/|]+',T)) if x]; V.update(w)
    for a,b in zip(w,w[1:]): P.add((a,b))
    print(d,len(fs),len(w))
# the site's lines
C=json.load(open(W+'common.json')); C=C.get('b',C); L=collections.defaultdict(list)
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}
    for h in D['h']:
        for r in D['h'][h]:
            if (B.get(r[0]) or C.get(r[0]) or '').startswith('<h>Martyrolog'): continue
            for l in (B.get(r[0]) or C.get(r[0]) or '').split('\n'):
                if '<n>' in l or l.startswith('§') or '<h>' in l: continue
                L[l].append((f[-15:-5],h))
for f in glob.glob(W+'psalter/*.json'):
    J0=json.load(open(f)); J0=J0 if isinstance(J0,dict) else dict(enumerate(J0))
    for k,t in J0.items():
        if re.search(r'\.?E\d|^E',str(k)): continue
        for l in str(t).split('\n'): L[l].append(('psalter',k))
bad=collections.OrderedDict(); n=0
for l,o in L.items():
    t=re.sub(r'<r>.*?</r>|<[^>]+>|⟦[^⟧]*⟧|\([^)]*\)',' ',l); w=[(fold(x),x) for x in re.split(r'[\s*†+✠]+',t)]; w=[x for x in w if x[0]]
    if len(w)<2: continue
    for i,(a,x) in enumerate(w):
        n+=1; ok=(i>0 and (w[i-1][0],a) in P) or (i+1<len(w) and (a,w[i+1][0]) in P)
        if not ok: bad.setdefault((a,w[i-1][0] if i else '',w[i+1][0] if i+1<len(w) else ''),[x,V[a],' '.join(z[1] for z in w[max(0,i-4):i+5]),o[0],len(o)])
print('words',n,'lines',len(L),'unsupported',len(bad)); pickle.dump((bad,dict(V)),open('/tmp/qc/tri/%s.pkl'%R,'wb'))
new=[(k,v) for k,v in bad.items() if v[1]==0]; print('of them never seen in any reading',len(new))
