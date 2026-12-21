import json,glob,re
common=None
out={}
for f in sorted(glob.glob('/tmp/wt-qc/data/office1909/*/*.json')):
    if 'common' in f: continue
    s=open(f).read()
    n=len(re.findall('Psalmus post Ps',s))
    if n: 
        d=json.loads(s)
        for k,v in list(d['b'].items())+list(d.get('p',{}).items()):
            if isinstance(v,str) and 'post Ps' in v: print(f[-15:-5],k,v[:200])
