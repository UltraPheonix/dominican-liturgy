import json,re,sys,difflib,collections,datetime,glob
sys.argv=['x','/tmp/m25/vision_martyrologium_1925','/tmp/m25/t','x']; sys.path.insert(0,'/tmp/wt-push2/tools/office/mart25'); import check25a as Q, read25 as S
D=json.load(open('/tmp/m25/days.json')); T={}
for f in sorted(glob.glob(S.R+'/tools/office/b24/orig/20??/*.json')):
    d=json.load(open(f)); B=d.get('b') or {}; k=(datetime.date.fromisoformat(f[-15:-5].replace('/','-'))+datetime.timedelta(1)).strftime('%m-%d')
    for r in d['h'].get('Prima',[]):
        a=B.get(r[0],'')
        if a.startswith('<h>Martyrologium'): T.setdefault(k,re.findall(r'[^\W\d_]+',re.sub(r'<h>(.)</h>|<c>(.)</c>',lambda m:m.group(1) or m.group(2),a)))
# whole-year pool, so that entries moved between days are found: align by day, then neighbours
ae=[];oth=[];miss=[]
def acc(w): return w.lower().replace('j','i').replace('ǽ','æ')
for k,e in D.items():
    W=[(i,Q.core(w)[1]) for i,p in enumerate(e['paras']) for w in p.split() if Q.core(w)[1]]; O=T.get(k) or []
    sm=difflib.SequenceMatcher(None,[Q.bare(w) for _,w in W],[Q.bare(o) for o in O],autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        ctx=' '.join(w for _,w in W[max(0,i1-3):i2+3])
        if op=='equal':
            for x in range(i2-i1):
                a,b=W[i1+x][1],O[j1+x]
                if acc(a)!=acc(b) and re.search('[áéíóúýæœǽ]',b): oth.append((k,a,b,'sign'))
        elif op=='replace' and i2-i1==j2-j1:
            for x in range(i2-i1):
                a,b=W[i1+x][1],O[j1+x]
                ba,bb=Q.bare(a),Q.bare(b)
                if S.nfd(a.lower().replace('æ','a').replace('ǽ','a').replace('œ','o')).replace('j','i')==S.nfd(b.lower().replace('æ','a').replace('ǽ','a').replace('œ','o')).replace('j','i'): ae.append((k,a,b,ctx))
                elif difflib.SequenceMatcher(None,ba,bb).ratio()>.7: oth.append((k,a,b,ctx))
        elif op=='insert' and j2-j1<=3 and 0<i1<len(W): miss.append((k,' '.join(O[j1:j2]),ctx))
        elif op=='delete' and i2-i1<=2: miss.append((k,'+'+' '.join(w for _,w in W[i1:i2]),ctx))
json.dump({'ae':ae,'oth':oth,'miss':miss},open('/tmp/m25/dif.json','w'),ensure_ascii=False)
print(len(ae),len(oth),len(miss)); print([x[:3] for x in ae][:150])
print(collections.Counter((a,b) for _,a,b,c in oth if c=='sign').most_common(80))
