import json,sys,os
p='/tmp/wt-push2/tools/office/mart25/fix25.json'; D=json.load(open(p)) if os.path.exists(p) else {}
f=json.load(open('/tmp/m25/flag_frozen.json'))
for l in sys.stdin.read().split('\n'):
    if not l.strip(): continue
    i,_,t=l.partition(' '); x=f[int(i)]
    if t=='=': t=x['t']
    if t.startswith('~'):                      # ~old>new[;old>new]
        u=x['t']
        for q in t[1:].split(';;'):
            a,b=q.split('>',1); 
            if a not in u: print('NOT FOUND',i,a,u)
            u=u.replace(a,b,1)
        t=u
    D[x['id']]=t.strip()
json.dump(D,open(p,'w'),ensure_ascii=False,indent=0); print(len(D))
