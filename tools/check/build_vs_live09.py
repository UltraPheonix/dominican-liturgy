"""the live 1909 Office beside a trial build of the present builder (python3 tools/check/build_vs_live09.py TMP, TMP = the B9_OUT of tools/b09/build.py after finish09.py):
lines of the Latin that stand on one side only, by Hour and heading; "insert" = only the build has them. The list goes to /tmp/build_vs_live09.json"""
import json,re,glob,unicodedata,difflib,collections,sys
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); L=R+'/data/office1909/'; N=sys.argv[1].rstrip('/')+'/'
CL=json.load(open(L+'common.json')); CL=CL.get('b',CL); CN=json.load(open(N+'common.json')); CN=CN.get('b',CN)
nf=lambda t:re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe')) if not unicodedata.combining(c)).replace('j','i').replace('v','u'))
def lines(D,C,h):
    o=[]
    for r in D['h'][h]:
        hd=''
        for l in (D['b'].get(r[0]) or C.get(r[0]) or '').split('\n'):
            l=re.sub(r'⟨\w*⟩|⟦\w*⟧|\u2060','',l).strip()
            m=re.match(r'<h>(.*?)</h>',l)
            if m: hd=m.group(1)
            if l and not re.match(r'<n>',l): o.append((nf(re.sub(r'<[^>]*>','',l)) or l,l,hd))
    return o
G=collections.defaultdict(list)
for f in sorted(glob.glob(L+'20??/*.json')):
    d=f[-15:-5]; A=json.load(open(f)); 
    try: B=json.load(open(N+d+'.json'))
    except FileNotFoundError: print('no build',d); continue
    for h in A['h']:
        if h not in B['h']: G[('hour',h)].append(d); continue
        a,b=lines(A,CL,h),lines(B,CN,h)
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False).get_opcodes():
            if op=='equal': continue
            x,y=a[i1:i2],b[j1:j2]
            # near words are left to the word check
            if x and y and difflib.SequenceMatcher(None,''.join(q[0] for q in x),''.join(q[0] for q in y),autojunk=False).ratio()>.93: continue
            G[(h[:4],op,'- '+' | '.join(q[1][:70] for q in x[:3])+(' …%d'%len(x) if len(x)>3 else ''),'+ '+' | '.join(q[1][:70] for q in y[:3])+(' …%d'%len(y) if len(y)>3 else ''),(x or y)[0][2][:30])].append(d)
json.dump([[list(k),v] for k,v in G.items()],open('/tmp/build_vs_live09.json','w'),ensure_ascii=False)
print(len(G),sum(len(v) for v in G.values()))
c=collections.Counter()
for k,v in G.items():
    if len(k)>2: c[(k[0],k[1],k[4])]+=len(v)
for k,n in c.most_common(70): print(n,k)
