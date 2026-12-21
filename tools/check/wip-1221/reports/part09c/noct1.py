# what each feast page of vol 1 orders for lessons i-iii (blocks after "IN I. NOCTURNO" / "IN NOCTURNO"), pdf 770-1310
import json,re,os
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
last=''
for n in range(770,1312):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    if not os.path.exists(p): print('no page',n); continue
    B=[re.sub(r'\s+',' ',re.sub(r'-\n','',x.get('text') or '')) for x in lj(p)]
    for i,t in enumerate(B):
        if re.match(r'(## *)?-?DIE [XVI]+\. ?[A-Z]+',t.upper()) and t.isupper() is not None and len(t)<90: last=t
        if re.search(r'IN (I\.? )?NOCTURNO',t) and len(t)<60:
            print(n,'|',last[:60],'|',t[:20],'|',' // '.join(x[:150] for x in B[i+1:i+4]))
