import json,sys
d=json.load(open('/tmp/m25/days.json'))
for a in sys.argv[1:]:
    k,_,n=a.partition(':'); n=n or '0-2'; i,j=map(int,n.split('-'))
    for q in range(i,min(j+1,len(d[k]['paras']))): print(k,q,d[k]['paras'][q])
