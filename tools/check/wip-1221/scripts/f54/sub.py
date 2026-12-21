import json,sys,os
p='/tmp/wt-push2/tools/office/mart25/sub25.json'; D=json.load(open(p)) if os.path.exists(p) else {}
cur=None
for l in sys.stdin.read().split('\n'):
    if not l.strip(): continue
    k,rest=l[:5],l[6:]; a,b=rest.split(' => ') if ' => ' in rest else (rest.rstrip().removesuffix(' =>'),'')
    L=D.setdefault(k,[]); x=[a.replace('\\n','\n'),b.replace('\\n','\n')]
    if x not in L: L.append(x)
json.dump(D,open(p,'w'),ensure_ascii=False,indent=0)
