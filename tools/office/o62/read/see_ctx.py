import json,re,sys
sys.path.insert(0,'/tmp/wt-push2/tools/office/o62/read'); from rd import fold
from rapidfuzz import fuzz
def ptext(pg):
    v,p,s=pg.split('_'); out=[]; 
    for q in ((int(p),int(s)),(int(p)+int(s),1-int(s))):
        for g in json.load(open('/tmp/w62/c/%s_%03d_%d.json'%(v,q[0],q[1]))):
            for w in g:
                if isinstance(w,list): out.append(w[0])
    t=' '.join(out); return re.sub(r'(\w)- (\w)',r'\1\2',t)
F=json.load(open('/tmp/w62/fit.json')); old=json.load(open('/tmp/w62/fit_v741.json')) 
n=0
for l,(new,pg,note) in F.items():
    if l in old or not note: continue
    N=note if isinstance(note,list) else str(note).split(' ; ')
    N=[x for x in N if not x.startswith('(')]
    if not N: continue
    T=ptext(pg); L=re.sub('<[^>]*>',' ',l); fl=fold(L).lower(); ft=fold(T).lower()
    seen=set()
    for x in N:
        if x[0]=='=' or x[0]=='-' : continue
        w=x[1:] if x[0]=='+' else x.split('→')[0] if '→' in x else x.split('?')[-1]
        m=re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',L)
        if not m: continue
        a=max(0,m.start()-45); b=m.end()+45
        if any(abs(a-z)<40 for z in seen): continue
        seen.add(a); q=L[a:b]; r=fuzz.partial_ratio_alignment(fold(q).lower(),ft)
        print(pg[6:],x,'\n   ours:',q.replace('\n',' '),'\n   page:',T[r.dest_start:r.dest_end] if len(ft)==len(T) else ft[r.dest_start:r.dest_end],round(r.score)); n+=1
print(n)
print('=========')
for l,(new,pg,note) in F.items():
    if l in old or not note: continue
    N=note if isinstance(note,list) else str(note).split(' ; ')
    q=[x for x in N if x[0]=='=']
    if not q or len(q)>8: continue
    T=ptext(pg); L=re.sub('<[^>]*>',' ',l).replace('\n',' '); ft=fold(T).lower()
    if len(L)>420:
        print(pg[6:],q,'\n   ours:',L[:100],'… long'); 
        for x in q:
            for m in re.finditer(re.escape(x[1:]),T): 
                c=T[max(0,m.start()-40):m.end()+30]
                if fuzz.partial_ratio(fold(c).lower(),fold(L).lower())>70: print('      ?',c)
        continue
    r=fuzz.partial_ratio_alignment(fold(L).lower(),ft); print(pg[6:],q,'\n   ours:',L,'\n   page:',T[r.dest_start:r.dest_end+25] if len(ft)==len(T) else ft[r.dest_start:r.dest_end+25])
