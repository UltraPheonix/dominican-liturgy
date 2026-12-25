"""Word variants of the built 1954 Office against four independent witnesses (17 Dec 2026): the 1962 Breviary (OCR pages in $W62, not in
the repository), the 1909 Breviary (tools/b09/ocr_json and the eye-checked tools/b09/fix), the Vulgate (bible/la) and the site's 1909 Office.
It finds what a word list cannot: a misreading that is itself a Latin word ("docébat" for "dicébat"). A word is named when the two words
before and the two after stand alike in a witness and the word itself differs, and no witness has the built word there. Every variant is
then read on the page image (many are true variants of the 1924 book): 50 misreadings found in v538.
    W62=/tmp/o62 python3 tools/check/witness54.py DIR        DIR: a tree with data/office (the repository, or a gate)
Writes the list to $OUT (default /tmp/witness54.json) and prints its size; tools/chant/match_offices.py does the same for the sung texts
against the Antiphonary of 1933."""
# word variants of the built text against four independent witnesses: 1962 Breviary (OCR), 1909 Breviary (OCR + eye-checked), the Vulgate, the site's 1909 Office
import json,os,re,glob,unicodedata,collections,sys,subprocess,difflib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office')); from whole import day as whole
def na(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae')) if not unicodedata.combining(c)).replace('j','i')
W=re.compile(r"[^\W\d_]+",re.U)
def walk(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
C={'62':[], '09':[], 'V':[], '0s':[]}
for f in sorted(glob.glob(os.environ.get('W62', '/tmp/o62') + '/*.txt')):
    t=open(f,errors='ignore').read(); t=re.sub(r'[-­¬]\s*\n\s*','',t); C['62']+= [na(w) for w in W.findall(t)]
for f in sorted(glob.glob('tools/b09/ocr_json/site_ready/**/*.json',recursive=True))+sorted(glob.glob('tools/b09/fix/*.json')):
    try: d=json.load(open(f))
    except Exception: continue
    for s in walk(d):
        s=re.sub(r'[-­¬]\s*\n\s*','',s); C['09']+=[na(w) for w in W.findall(s)]+['#']
for f in sorted(glob.glob('bible/la/*')):
    for l in open(f):
        a=l.rstrip('\n').split('\t')
        if len(a)>2: C['V']+=[na(w) for w in W.findall(' '.join(a[2:]))]
for f in sorted(glob.glob('data/office1909/20*/*.json'))+['data/office1909/common.json']:
    D=json.load(open(f)); B=D.get('b',D)
    S=globals().setdefault('S09',set())
    for s in walk(B):
        for l in s.split('\n'):
            if l not in S: S.add(l); C['0s']+=[na(w) for w in W.findall(re.sub('<[^>]*>','',l))]+['#']
print({k:len(v) for k,v in C.items()})
IX={}
for c,T in C.items():
    ix=collections.defaultdict(list)
    for i in range(len(T)-1): ix[T[i],T[i+1]].append(i)
    IX[c]=ix
G=sys.argv[1]
ds=subprocess.run(['python3','tools/build_all_days.py','tools/office/b24/built_days.txt','dates'],capture_output=True,text=True).stdout.split()
L=collections.OrderedDict()
for d in sorted(ds):
    D=whole('%s/data/office/%s/%s.json'%(G,d[:4],d[5:]))
    for h in D['h']:
        for r in D['h'][h]:
            for l in D['b'][r[0]].split('\n'):
                if l.startswith('§'): continue
                x=L.setdefault(l,[0,d,h,(D.get('k') or {}).get(r[0],'')]); x[0]+=1
print(len(L),'lines')
out={}
for l,(n,d,h,k) in L.items():
    p=re.sub('<[^>]*>','',l); ww=W.findall(p); t=[na(w) for w in ww]
    for i in range(2,len(t)-2):
        a,b=(t[i-2],t[i-1]),(t[i+1],t[i+2]); res={}
        for c in C:
            T=C[c]; P=IX[c].get(a)
            if not P or len(P)>400: 
                # widen on the right instead
                Q=IX[c].get(b)
                if not Q or len(Q)>400: continue
                P=[q-3 for q in Q if T[q-3:q-1]==list(a)]
            for q in P:
                for g in (1,2,0):
                    if T[q+2+g:q+4+g]==list(b): res.setdefault(tuple(T[q+2:q+2+g]),set()).add(c); break
        if not res or (t[i],) in res: continue
        # the words joined or split alike
        alt=[(x,s) for x,s in res.items() if ''.join(x)!=t[i] and '#' not in x]
        if not alt: continue
        alt.sort(key=lambda z:-len(z[1])); x,s=alt[0]
        key=(' '.join(t[i-2:i+3]),' '.join(x))
        o=out.setdefault(key,[0,ww[i],' '.join(x),sorted(s),' '.join(ww[max(0,i-5):i+6]),d,h,k[:200]]); o[0]+=n
json.dump(list(out.values()),open(os.environ.get('OUT', '/tmp/witness54.json'),'w'),ensure_ascii=False)
print(len(out))
print(collections.Counter(len(o[3]) for o in out.values()))
