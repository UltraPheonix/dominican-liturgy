import json,re,sys,collections
sys.argv=['x','/tmp/m25/vision_martyrologium_1925','/tmp/m25/t','x']; sys.path.insert(0,'/tmp/wt-push2/tools/office/mart25'); import check25a as Q, read25 as S
D=json.load(open('/tmp/m25/days.json')); prob=collections.defaultdict(list)
for k,e in D.items():
    for i,p in enumerate(e['paras']):
        if not re.match(r'^[A-ZÆŒÁÉÍÓÚ«]',p): prob[k].append(('start',i,p[:60]))
        if not re.search(r'[.»!?]$',p): prob[k].append(('end',i,p[-50:]))
        for m in re.finditer(r"[a-zá-ú]- |[0-9•|ạ-ỹ]|[a-zá-ú][A-Z]|\b[b-df-hj-np-tv-z]\b",p): prob[k].append(('mark',i,p[max(0,m.start()-20):m.end()+20]))
    if len(e['paras'])<4: prob[k].append(('few',len(e['paras'])))
print(sum(len(v) for v in prob.values()),len(prob))
for k,v in prob.items(): print(k,D[k]['pages'],v)
