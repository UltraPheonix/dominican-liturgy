import json,sys
def L(p):
    J=json.load(open(p)); return J
for d in sys.argv[1:]:
    a=L('/tmp/p9/FA/2027/%s.json'%d); b=L('/tmp/p9/FB/2027/%s.json'%d)
    ks=sorted(set(a)|set(b))
    diff=[k for k in ks if a.get(k)!=b.get(k)]
    print(d,'keys differ',diff)
    for k in diff:
        x,y=a.get(k),b.get(k)
        if isinstance(x,dict) and isinstance(y,dict):
            for h in sorted(set(x)|set(y)):
                if x.get(h)!=y.get(h): print('   ',k,h, str(x.get(h))[:150].replace('\n',' '),' || ',str(y.get(h))[:150])
        else: print('   ',k,str(x)[:200],'||',str(y)[:200])
