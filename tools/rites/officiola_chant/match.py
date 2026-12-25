import os; os.environ['LO_RAW']='1'
import json,re,sys,glob,unicodedata,collections
W=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'; sys.path.insert(0,W+'tools/rites')
import officiola as o
O=json.load(open(W+'data/chant/office.json'))
nz=lambda t: re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',re.sub(r'<[^>]*>','',t).lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae')) if not unicodedata.combining(c)).replace('j','i').replace('y','i'))
N={}
for k in O:
    if '_' in k: continue
    N.setdefault(k.replace('y','i'),k)
# the hymns of both Offices with their strophes
HY={}
for base in ('office','office1909'):
    c=json.load(open(W+'data/%s/common.json'%base)); c=c.get('b',c)
    T=set(v for v in c.values() if isinstance(v,str) and '<h>Hymnus' in v)
    for f in glob.glob(W+'data/%s/2027/*.json'%base):
        T|=set(v for v in (json.load(open(f)).get('b') or {}).values() if isinstance(v,str) and '<h>Hymnus' in v)
    for t in T:
        t=re.sub(r'⟦[^⟧]*⟧|<n>.*?</n>|<h>.*?</h>','',t,flags=re.S).strip(); S=[s.strip() for s in t.split('\n\n') if '<br>' in s]
        if S: HY.setdefault(nz(S[0]),[]).append(S)
WHERE=collections.defaultdict(set)
for k,L in HY.items():
    for S in L:
        for s in S: WHERE[re.sub('amen$','',nz(s))].add(k)
def tune(k,S):
    for q in ('hi'+k,'hi'+nz(S[0].split('<br>')[0])):
        if q in N: return O[N[q]][0],O[N[q]][1]
    return None
# keys that begin with the first line and go on
def tune2(k,S):
    t=tune(k,S)
    if t: return t
    c=[x for x in N if x.startswith('hi') and len(x)>14 and ('hi'+k).startswith(x)]; c.sort(key=len)
    return (O[N[c[-1]]][0],O[N[c[-1]]][1]) if c else None
if __name__=='__main__':
    for r in o.RITES:
        for p in r['editions']['1895']['parts']:
            hs=[l for l in p['lines'] if l.get('hy')]
            if not hs: continue
            print(r['id'],p['id'])
            for l in hs:
                k=re.sub('amen$','',nz(re.sub(r'\[\+|\]','',l['la']))); w=WHERE.get(k) or set()
                print('   ',l['la'][:28].replace(' / ','/'),'=>',[(x[:18],tune2(x,HY[x][0])) for x in list(w)[:5]])
