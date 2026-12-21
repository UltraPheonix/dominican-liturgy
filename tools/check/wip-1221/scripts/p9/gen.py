import re
import sys,json; sys.path.insert(0,'/tmp/p9/pf'); from pfparse import *
F=json.load(open('/tmp/p9/pf/feasts.json'))
M=json.load(open('/tmp/wt-push2/tools/b09/fix/s_machine09.json'))
for key in sys.argv[1:]:
    if key.startswith('_'): continue
    a,b,st,end,title,pages=F[key][:6]; vol=F[key][6] if len(F[key])>6 else 1
    o=feast(vol,a,b,st,end); E=post(mkentry(o,pages))
    E.update(F.get(key+'_over',{}) if isinstance(F.get(key+'_over'),dict) else {})
    E['lesson_heads']={k:re.sub(r'^Benedictio\..*?R\. Amen\.\s*','',h) for k,h in E.get('lesson_heads',{}).items()}
    _S=json.dumps(E,ensure_ascii=False)
    for a_,b_ in F['_fix']: _S=re.sub(re.escape(a_)+('(?!'+re.escape(b_[len(a_):])+')' if b_.startswith(a_) else ''),lambda q:b_,_S)
    E=json.loads(_S)
    for hk in [k for k in E if k.endswith('.hymn') and isinstance(E[k],list)]:
        sts=[]
        for st in E[hk]:
            cur=[]
            for l in st.split(' / '):
                parts=re.split(r'(?<=[.!?;:])\s(?=[A-ZÆŒ]{2,}\b)',l)
                for pi,p in enumerate(parts):
                    if pi>0:
                        sts.append(cur); cur=[]
                        p=re.sub(r'^([A-ZÆŒ])([A-ZÆŒ]+)',lambda q:q.group(1)+q.group(2).lower(),p)
                    cur.append(p)
            sts.append(cur)
        import collections
        m=collections.Counter(len(x) for x in sts).most_common(1)[0][0]
        out=[]
        for x in sts:
            x=[re.sub(r'(?<=\s)([A-ZÆŒ])([A-ZÆŒ]+)\b',lambda q:q.group(0).lower(),y) for y in x]
            if len(x)>m and len(x)%m==0: out+=[' / '.join(x[i:i+m]) for i in range(0,len(x),m)]
            else: out.append(' / '.join(x))
        E[hk]=out
    M[title]=E; print(key,'ok',[k for k in ('v1.ant','v1.cap','v1.resp','v1.vr','v1.magn','oratio','mat.invit','laud.cap','laud.vr','laud.bened','al','v2.ant','v2.magn','v2.vr','psalms_v2') if not E.get(k)], [n for n,r in E['resp'].items() if not r], [h for h in ('tert','sext','non') if not (E[h] or {}).get('rb')])
S=json.dumps(M,ensure_ascii=False,indent=1)
for a,b in F['_fix']: S=re.sub(re.escape(a)+('(?!'+re.escape(b[len(a):])+')' if b.startswith(a) else ''),lambda q:b,S)
open('/tmp/wt-push2/tools/b09/fix/s_machine09.json','w').write(S)
