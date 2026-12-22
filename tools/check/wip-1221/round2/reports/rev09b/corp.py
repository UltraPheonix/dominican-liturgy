import json,re,unicodedata,os,pickle,glob
P='/tmp/claude-0/s/397270239298/scratchpad/'
def norm(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('ǽ','ae')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z]','',s).replace('j','i').replace('y','i').replace('v','u')
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def corpus():
    f=P+'corp.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    out={}
    for v in '12':
        s='';pos=[]
        for p in sorted(glob.glob('/tmp/w09/breviarium_1909_v%s/p*.json'%v)):
            n=int(re.search(r'p(\d+)',p.split('/')[-1]).group(1)); pos.append((len(s),n))
            s+=norm(' '.join((x.get('text') or '') for x in lj(p) if x.get('category') not in('Page-header','Page-footer')))
        out[v]=(s,pos)
    pickle.dump(out,open(f,'wb')); return out
