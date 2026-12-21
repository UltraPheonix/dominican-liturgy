import json,re,al,pickle,collections,unicodedata,os,subprocess
from PIL import Image,ImageDraw
L=json.load(open('lines.json'))
bypage=collections.defaultdict(list)
for n,x in enumerate(L):
    for p in x['pages']: bypage[p].append(n)
ACC=re.compile('[áéíóúýǽÁÉÍÓÚ]')
def nacc(w): return len(ACC.findall(unicodedata.normalize('NFC',w)))
items=[]
for p in range(1,2193):
    try: J=json.load(open('%s/p%04d.json'%(al.VIS,p),encoding='utf-8'))
    except Exception: continue
    if not J: continue
    mx=max(j['box'][0] for j in J)*.5
    S=sorted(((0 if i['box'][0]<mx else 1,i['box'][1],i['text'],i['box']) for i in J))
    for a,b in zip(S,S[1:]):
        m=re.search(r'([^\W\d_]+)[-­¬]\s*$',a[2]); m2=re.match(r'\s*([^\W\d_]+)',b[2])
        if not (m and m2): continue
        X,Y=unicodedata.normalize('NFC',m.group(1)),unicodedata.normalize('NFC',m2.group(1))
        joined=X+Y
        if not (ACC.search(X) or ACC.search(Y)): continue
        nj=al.pl(joined)
        for n in bypage.get(p,[]):
            for w in al.WORD.findall(L[n]['line']):
                if al.pl(w)==nj and al.lo(w)!=al.lo(joined) and nacc(w)<nacc(joined):
                    items.append(dict(p=p,book=joined,site=w,n=n,box=a[3],a=a[2],b=b[2]))
seen=set();out=[]
for it in items:
    k=(it['p'],it['book'],it['site'])
    if k in seen: continue
    seen.add(k); out.append(it)
print(len(out))
json.dump(out,open('hy_items.json','w'),ensure_ascii=False)
for i,it in enumerate(out): print(i,it['p'],it['book'],it['site'],L[it['n']]['first'][0],L[it['n']]['places'])
