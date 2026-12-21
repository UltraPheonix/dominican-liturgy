import json,sys
for f in sys.argv[1:]:
  for k,v in json.load(open(f)).items():
    d={a:b for a,b in v.items() if b not in ([],0,None,'') and a not in('title','vw','fixed','scrollW','h1')}
    if v.get('scrollW',0)>v.get('vw',0): d['SCROLLW']=v['scrollW']
    if v.get('h1')!=1: d['h1count']=v.get('h1')
    print(k,json.dumps(d,ensure_ascii=False)[:700])
