import json,glob,re,os,collections
W='/tmp/wt-qc/data/office1909'
C=json.load(open(W+'/common.json'))
first={};cnt=collections.Counter();ids={}
for f in sorted(glob.glob(W+'/20*/*.json')):
    d=json.load(open(f));date=f[-15:-11]+'-'+f[-10:-5]
    date=f.split('/')[-2]+'-'+f.split('/')[-1][:5]
    B=d.get('b') or {};P=d.get('p') or {}
    for h,rows in d['h'].items():
        for i,r in enumerate(rows):
            x=r[0]
            cnt[x]+=1
            if x not in first: first[x]=(date,h,i)
            if x not in ids:
                ids[x]=B.get(x) or P.get(x) or C.get(x)
json.dump({'first':first,'cnt':cnt,'text':ids},open('ids.json','w'),ensure_ascii=False)
print(len(ids),sum(1 for v in ids.values() if v is None))
