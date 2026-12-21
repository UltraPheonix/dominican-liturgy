import json,glob,sys
k=sys.argv[1]; keys=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else None; lim=int(sys.argv[3]) if len(sys.argv)>3 else 1500
for f in sorted(glob.glob('/tmp/wt-f09/tools/b09/fix/tempora*.json')):
    d=json.load(open(f))['days']
    if k in d:
        x=d[k]; print('=====',f.split('/')[-1],k,list(x)); 
        for kk,v in x.items():
            if keys is None or kk in keys:
                if kk=='mat' and isinstance(v,dict): v={a:b for a,b in v.items() if a not in('lessons',)}
                print('  --',kk,json.dumps(v,ensure_ascii=False)[:lim])
