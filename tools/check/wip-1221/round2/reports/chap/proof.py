import json,re,difflib,sys,unicodedata,subprocess
sys.path.insert(0,'/tmp/wt-chap/tools/rites')
W='/tmp/wt-chap/data/rites/'
def pl(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('æ','ae').replace('œ','oe')
    return re.findall(r'[a-z0-9]+',s)
def clean(s): return re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',re.sub(r'\[\+[^\]]*\]','',re.sub(r'\{([^{}|]*)(\|[^{}]*)?\}',r'\1',s)))
def vis(n):
    d=json.load(open('/home/claude/rites/vision/vision_1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2/p%04d.json'%n)); d=d if isinstance(d,list) else d.get('lines')
    return ' '.join(re.sub(r'^[»«"•] ?','',l['text']) for l in d)
def dj(t): return re.sub(r'(\w)[-‐] (?=\w)',r'\1',t)
def diff(a,b,lab):
    out=[]
    for op,i,j,k,m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op!='equal': out.append((op,' '.join(a[max(0,i-2):i]),' '.join(a[i:j]),' '.join(b[k:m])))
    return out
C={}
for r in ('gencap','election','chapter','excom','magister','refectory','rules','nuptial','visit'):
    d=json.load(open(W+r+'.json')); e=list(d['editions'].values())[0]
    for p in e['parts']:
        for l in p['lines']:
            m=re.match(r'Cæremoniale 1869, n\. (\d+), pp?\. ([\d-]+)',l['src'])
            if m: C.setdefault(int(m.group(1)),[]).append((l['la'],m.group(2)))
mode=sys.argv[1]
if mode=='caer':
    T=open('/tmp/wt-chap/tools/caer/text/p4c2a3.txt').read(); P={}
    L=T.split('\n')
    for i,x in enumerate(L):
        m=re.match(r'\[(\d+) \| \d+\]',x)
        if m: P[int(m.group(1))]=L[i+1]
    for n in sorted(P):
        if n not in C: print(n,'MISSING'); continue
        a=pl(re.sub(r'^\d+\. ','',re.sub(r'\{\d+\}','',P[n]))); b=pl(' '.join(clean(x[0]) for x in C[n]))
        for z in diff(a,b,n): print(n,z)
if mode=='vis':
    for n in sorted(C):
        if n<1808 or 1831<=n<=1862: continue
        pp=sorted({int(q) for _,x in C[n] for q in x.split('-')}); t=dj(' '.join(vis(q+27) for q in range(pp[0],pp[-1]+1)))
        i=re.search(r'\b%d\b'%n,t); j=re.search(r'\b%d\b'%(n+1),t); a=pl(t[i.end() if i else 0:j.start() if j else len(t)]); b=pl(' '.join(clean(x[0]) for x in C[n]))
        print('---',n,pp,'found' if i else 'nostart','' if j else 'noend')
        for z in diff(a,b,n): print('   ',z)
