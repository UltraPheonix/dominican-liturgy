"""accfix.py IN OUT: a word the reader gives without accents, never so in the eye-read texts, takes the one accented form those texts use (at least twice)"""
import json,re,glob,sys,unicodedata,collections
def base(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
V=collections.Counter()
for f in glob.glob('/tmp/wt-push2/tools/b09/fix/*.json'):
    if 's_machine09' in f: continue
    V.update(re.findall(r'[^\W\d_]+',open(f).read()))
B=collections.defaultdict(collections.Counter)
for w,c in V.items(): B[base(w)][w]+=c
S=open(sys.argv[1]).read(); ch=collections.Counter()
def rep(m):
    w=m.group(0)
    if w in V or base(w)!=w: return w
    c=B.get(w)
    if not c: return w
    forms=[(f,n) for f,n in c.items() if f!=w]
    if len(forms)==1 and forms[0][1]>=2: ch[(w,forms[0][0])]+=1; return forms[0][0]
    return w
S2=re.sub(r'[^\W\d_]+',rep,S)
open(sys.argv[2],'w').write(S2); print(sum(ch.values()),'words;',sorted(ch)[:80])
