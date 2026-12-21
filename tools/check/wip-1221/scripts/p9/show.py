import sys,json; sys.path.insert(0,'/tmp/p9/pf'); from pfparse import *
a,b,st=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; end=sys.argv[4] if len(sys.argv)>4 else None
o=feast(1,a,b,st,end); E=mkentry(o,'x'); E['_title']=o['_title']
json.dump(E,open('/tmp/p9/pf/cur.json','w'),ensure_ascii=False,indent=1)
for k,v in E.items():
    if k=='lessons':
        for n,t in v.items(): print('L',n,len(t),t[:60],'...',t[-40:])
    elif k=='resp':
        for n,t in v.items(): print('R',n,'NONE' if not t else (t[0][:50]+' * '+t[1][:30]+' | V '+t[2][0][:30]+' | '+str(t[3])))
    elif k in ('v1.hymn','mat.hymn','laud.hymn'): print(k,[ (len(x.split(' / ')),x[:30]) for x in v] if isinstance(v,list) else v)
    else: print(k,'::',json.dumps(v,ensure_ascii=False)[:200])
