import json,re,unicodedata,glob,sys
sys.argv=['x']
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae').replace('Œ','oe').replace('J','i').replace('j','i')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z]+',' ',re.sub(r'-\s+','',re.sub(r'pagg?\.\s*[\d\*]+','',s))).strip()
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(text=m.group(1).replace('\\n','\n')) for m in re.finditer(r'"text": ?"((?:[^"\\]|\\.)*)"',s)]
T=[]
for p in sorted(glob.glob('/tmp/w09/breviarium_1909_v1/p*.json')):
    T.append((int(re.search(r'p(\d+)\.json',p).group(1)),na(re.sub(r'-\s*\n\s*','','\n'.join(x.get('text') or '' for x in lj(p))))))
B=' '.join(t for _,t in T)
d=json.load(open('/tmp/qc/part/list_09d.json')); R=[]
for i,x in enumerate(d):
    w=na(x['t']).split(); g=[' '.join(w[k:k+4]) for k in range(max(1,len(w)-3))]
    c=sum(q in B for q in g)/len(g); full=na(x['t']) in B
    pg=''
    if full:
        pg=next((n for n,t in T if na(x['t']) in t),'')
    R.append((i,x['p'],round(c,2),full,pg))
json.dump(R,open('dedup.json','w'))
import collections
for a,b in ((0,240),(240,1125),(1125,1400)):
    s=[r for r in R if a<=r[1]<b]; print(a,b,len(s),'full',sum(r[3] for r in s),'>=.8',sum(r[2]>=.8 for r in s))
print([r for r in R if (r[1]<240 or r[1]>=1125) and r[2]<.8])
print('---');print([r for r in R if 240<=r[1]<1125 and r[2]>=.8])
