import json,al,sys,time
L=json.load(open('lines.json'))
out=[];t0=time.time()
for n,x in enumerate(L):
    lw=al.WORD.findall(x['line']); ln=[al.pl(w) for w in lw]
    r={'i':n,'nw':len(lw)}
    if not lw or not x['pages']: out.append(r); continue
    pages=x['pages']
    if len(pages)>40: pages=pages[:40]
    for kind in 'rv':
        a=al.align(lw,ln,kind,pages)
        if a:
            r[kind]=dict(sc=round(a['score'],2),p=a['page'],d=al.compare(lw,ln,a) if a['score']>=.5 else None)
    out.append(r)
    if n%2000==0: print(n,time.time()-t0,flush=True)
json.dump(out,open('res1.json','w'),ensure_ascii=False)
