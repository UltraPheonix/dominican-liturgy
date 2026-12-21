import json,glob,re,collections,unicodedata,pickle
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I').replace('v','u').replace('V','U')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
WR=re.compile(r"[A-Za-zÀ-ÿĀ-ſǼǽ]+")
src=collections.defaultdict(collections.Counter)  # exact -> source counts
def add(s,tag):
    for w in WR.findall(s): src[w][tag]+=1
for l in open('readings.jsonl'):
    v,p,t=json.loads(l); add(t,'r%d'%v)
for d in glob.glob('/home/claude/labels/labels_*1909*/**/*.json',recursive=True)+glob.glob('/home/claude/labels/labels_breviarium_1909_v*/*.json'):
    try: J=json.load(open(d))
    except Exception: continue
    bl=J.get('blocks') if isinstance(J,dict) else None
    if not bl: continue
    for b in bl:
        t=b[2] if isinstance(b,list) else (b.get('text') if isinstance(b,dict) else '')
        if isinstance(t,str): add(t.replace('-\n',''),'L')
# also psalter files of site? no
if __name__=="__main__": pickle.dump({k:dict(v) for k,v in src.items()},open('vocab.pkl','wb'))
print(len(src))
