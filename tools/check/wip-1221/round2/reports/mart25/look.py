import json,re,sys
T=json.load(open('orig.json'))
for q in sys.argv[1:]:
    k,x=q.split('|')
    t='\n'.join(T[k]['paras'])
    for m in re.finditer(x,t): print(k,'|',t[max(0,m.start()-90):m.end()+90].replace('\n',' ¶ '))
