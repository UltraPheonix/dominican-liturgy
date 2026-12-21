import json,re,glob,collections,datetime
M=[]
for f in sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json')):
    d=json.load(open(f))
    for r in d['h'].get('Prima',[]):
        a=d['b'].get(r[0],'')
        if a.startswith('<h>Martyrologium'):
            M.append((f[-15:-5],a,d.get('src')))
print(len(M), collections.Counter(s for _,_,s in M))
json.dump(M,open('mart_site.json','w'),ensure_ascii=False)
iss=[]
for dt,a,s in M:
    lines=a.split('\n')[1:]
    for i,l in enumerate(lines):
        t=re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨\d+\w*⟩','',l).strip()
        if not t: continue
        if re.match(r'^([A-ZÆ])\1[a-zæáéíóú]',t): iss.append((dt,i,'doubleinit',t[:60]))
        if re.search(r'\b(\w{3,}) \1\b',t): iss.append((dt,i,'dupword',re.search(r'\b(\w{3,}) \1\b',t).group(0)))
        if re.search(r'[a-zæáéíóú][A-ZÆ]',t): iss.append((dt,i,'glue',re.search(r'\w*[a-zæáéíóú][A-ZÆ]\w*',t).group(0)))
        if re.search(r'\d|[|_\\\[\]{}]|,\.|\.,|\.\.|  ',t): iss.append((dt,i,'junk',t[:80]))
        if i>0 and not re.search(r'[.:;!?)]$',t) : iss.append((dt,i,'noend',t[-60:]))
        if i>0 and not re.match(r'^[A-ZÆÁÉÍÓÚ"“«(]',t): iss.append((dt,i,'nostart',t[:60]))
        if len(t)<25 and i>0: iss.append((dt,i,'short',t))
print(len(iss)); print(collections.Counter(x[2] for x in iss))
json.dump(iss,open('mart_iss.json','w'),ensure_ascii=False)
for x in iss[:150]: print(x)
