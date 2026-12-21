"""eyefix.py IN.json OUT.json: replace every string (and each part of a responsory) whose letters equal a text already read by eye (fix files) with the eye text; report"""
import json,re,glob,sys,unicodedata,difflib
def n(s): return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('j','i').replace('æ','ae').replace('œ','oe'))
POOL={}
def walk(x):
    if isinstance(x,str):
        if len(x)>15: POOL.setdefault(n(x),x)
    elif isinstance(x,list):
        for y in x: walk(y)
    elif isinstance(x,dict):
        for y in x.values(): walk(y)
for f in glob.glob('/tmp/wt-push2/tools/b09/fix/*.json'):
    if 's_machine09' in f: continue
    try: walk(json.load(open(f)))
    except Exception: pass
X=json.load(open(sys.argv[1])); rep=[0,0]
def fix(x):
    if isinstance(x,str):
        k=n(x)
        if len(x)>15 and k in POOL:
            rep[0]+=1
            return POOL[k]
        rep[1]+=1 if len(x)>15 else 0
        return x
    if isinstance(x,list): return [fix(y) for y in x]
    if isinstance(x,dict): return {k:fix(v) for k,v in x.items()}
    return x
Y=fix(X); json.dump(Y,open(sys.argv[2],'w'),ensure_ascii=False,indent=1); print('eye-matched',rep[0],'unmatched',rep[1])
