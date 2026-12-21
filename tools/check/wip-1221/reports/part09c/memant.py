# proper antiphons printed for a Memoria (vol 1 pdf 725-1311) -> on which days/Hours does the site say them as a Memoria?
import json,re,os,sys,pickle
from L import *; from M import table
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def norm(s): return re.sub(r'[^a-z]','',na(s))
if not os.path.exists('mem.pkl'):
    S={}
    for d in dates():
        D=day(d)
        for H in ('Laudes','Vespera'):
            S[d,H]=[(k['h'],k.get('ant') or '',k.get('v') or '',k.get('r') or '',str(k.get('o') or '')) for k in table(D,H) if k['h'].startswith('Memoria') or k['h'].startswith('Canticum')]
    pickle.dump(S,open('mem.pkl','wb'))
S=pickle.load(open('mem.pkl','rb'))
if __name__=='__main__':
  for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    if not os.path.exists(p): continue
    B=[re.sub(r'\s+',' ',re.sub(r'-\n','',x.get('text') or '')) for x in lj(p)]
    for i,t in enumerate(B):
        m=re.search(r'Ad Memoriam[^.]{0,60}?(?:Aña\.?|Antiphona) (.{20,})',t); lab=t[:60]
        if not m and re.match(r'#* ?(In .{0,30})?Memoria (de|S|B|e)',t) and i+1<len(B):
            j=next((k for k in range(i+1,min(i+4,len(B))) if B[k].startswith('Aña')),None)
            if j: m=re.match(r'Aña\.? (.{20,})',B[j]); lab=t[:60]
        if not m: continue
        a=norm(m.group(1))[:38]
        hit=[(d[2:]+H[0]) for (d,H),L_ in S.items() for x in L_ if x[0].startswith('Memoria') and norm(x[1]).startswith(a[:28])]
        print(n,'|',lab[:58],'|',m.group(1)[:60],'|',len(hit),' '.join(hit[:14]))
