import json,pickle,difflib,collections,re
P=pickle.load(open('P.pkl','rb')); M=json.load(open('/tmp/wt-qc/data/chant/office.json'))
gone=[k for k in M if (k.split('_')[0] if k[:2] in('re','rb') else k) not in P]
byp=collections.defaultdict(list)
for k in P: byp[k[:2]+k[2:8]].append(k)
untied=[k for k in P if k not in M and k.split('_')[0] not in M]
print(len(gone),len(untied),collections.Counter(P[k][0] for k in untied))
cnt=collections.Counter(); ex=[]
for k in gone:
    c=[q for q in untied if q[:6]==k[:6]]
    b=difflib.get_close_matches(k,c,1,0.85)
    if b: ex.append((k[:60],b[0][:60],P[b[0]][0])); 
print(len(ex)); 
for x in ex[:25]: print(x)
json.dump(ex,open('lost_ties.json','w'),ensure_ascii=False)
# untied per kind and per Hour sets, 1954 vs 1909
cnt=collections.Counter()
for k in untied:
    kind,w,t,hs,n,f=P[k]; ed='1909' if 'office1909' in f else '1954'
    cnt[(ed,kind)]+=1
print(cnt)
