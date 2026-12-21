import json,glob,re,sys,collections,unicodedata
sys.path.insert(0,'/tmp/w09')
import rd
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I').replace('v','u').replace('V','U')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
WR=re.compile(r"[A-Za-zÀ-ÿĀ-ſǼǽ]+")
def words(s): return WR.findall(s)
V=collections.Counter()   # exact word -> count in readings
txt=[]
for v,n in rd.N.items():
    for p in range(1,n+1):
        try: bl=rd.page(v,p)
        except FileNotFoundError: continue
        for b in bl:
            t=b['text'].replace('-\n','').replace('\n',' ')
            txt.append((v,p,t))
open('readings.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in txt))
print(len(txt),len(rd.BAD))
