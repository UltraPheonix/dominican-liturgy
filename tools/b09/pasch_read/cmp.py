"""cmp.py: each piece read from the Paschal-form page (machine reading) against the eye-read texts of the same feast (other printing) and of the Commons"""
import json,re,sys,unicodedata,glob,difflib
sys.path.insert(0,'/tmp/wt-push2/tools/b09')
F='/tmp/wt-push2/tools/b09/fix/'
P={}
for f in glob.glob(F+'s_*.json')+[F+'a00.json',F+'b04.json',F+'b05.json']:
    for k,v in json.load(open(f)).items():
        if isinstance(v,dict): P.setdefault(k,{}).update(v)
C=json.load(open(F+'commune1909_eyepass.json'))['commons']
def strs(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from strs(v)
    elif isinstance(x,list):
        for v in x: yield from strs(v)
def n(s): return re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('j','i').replace('æ','ae').replace('œ','oe'))
POOL=[]
for k,v in P.items():
    for s in strs(v):
        if len(s)>20: POOL.append((k,s))
for k,v in C.items():
    for s in strs(v):
        if len(s)>20: POOL.append((k,s))
NP=[(k,s,n(s)) for k,s in POOL]
def find(t):
    """best eye-read text containing most of t"""
    q=n(t); best=(0,None)
    for k,s,m in NP:
        if len(m)<12: continue
        if q in m: return (1.0,k,s,'in')
        if m in q and len(m)>.3*len(q): best=max(best,(len(m)/len(q),k,s,'part'),key=lambda x:x[0])
        else:
            sm=difflib.SequenceMatcher(None,q[:400],m[:600],autojunk=False); r=sm.ratio()
            if r>.85: best=max(best,(r,k,s,'ratio'),key=lambda x:x[0])
    return best if best[1] else (0,None,None,None)
