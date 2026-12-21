# cut vol 1 pdf 700-1311 into feasts: (start page, heading) -> blocks
import json,re,os,pickle
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
segs=[];cur=None
for n in range(700,1312):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    if not os.path.exists(p): continue
    for k,x in enumerate(lj(p)):
        if x.get('category')=='Page-header': continue
        t=re.sub(r'\s+',' ',re.sub(r'-\n','',x.get('text') or '')); t=re.sub(r'^#+ ','',t).strip()
        if k<4 and re.search(r'DIE .*\d{3,4}$|^\d{3,4} .*DIE|^\d{3,4}\*?$',t): continue
        if re.match(r'-?(EADEM )?(DIE|FERIA VI\.) [XVIJ]+\.? ?[A-Z]',t) and len(t)<170 and t[:12].isupper():
            cur=[n,t,[]]; segs.append(cur); continue
        if cur is None: cur=[n,'?',[]]; segs.append(cur)
        cur[2].append((n,t))
pickle.dump(segs,open('segs.pkl','wb'))
if __name__=='__main__':
    for i,s in enumerate(segs): print(i,s[0],s[1][:90],'| +',(s[2][0][1] if s[2] else '')[:50],len(s[2]))
