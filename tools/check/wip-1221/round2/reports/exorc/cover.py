import json,re,glob,collections
cov=collections.defaultdict(lambda:collections.defaultdict(set))
def add(src,who):
    for s in re.split(r'; | and (?=[A-Z])',src):
        for m in re.finditer(r'(Formularium|Processionarium(?: O\. ?P\.)? \d{4}|Processionarium[^,]*|Breviarium \d{4}(?:, vol\. \d)?|Cæremoniale[^,]*|Martyrolog[^,]*)[^p]*?,? ?(?:vol\. \d, )?pp?\. ([\d*]+)(?:[-–]([\d*]+))?',s):
            b,a,z=m.groups(); star='*' in a; x=int(a.strip('*')); y=int((z or a).strip('*'))
            for p in range(x,max(x,y)+1): cov[b][(p,star)].add(who)
kinds=collections.Counter()
for f in sorted(glob.glob('data/rites/*.json')):
    n=f.split('/')[-1][:-5]
    if n in ('need','names','chant','psalms'): continue
    R=json.load(open(f))
    for ed,e in R['editions'].items():
        for p in e['parts']:
            for l in p['lines']:
                if l.get('src'): add(l['src'],n+':'+p['id']); kinds[re.sub(r'\d+\*?','#',l['src'])[:70]]+=1
print(kinds.most_common(30))
json.dump({b:{('%d%s'%(p,'*' if s else '')):sorted(w) for (p,s),w in sorted(d.items())} for b,d in cov.items()},open('/tmp/qc/out/exorc/cover.json','w'),ensure_ascii=False,indent=0)
for b,d in cov.items():
    k=sorted(d); r=[]
    for p,s in k:
        if r and r[-1][2]==s and p==r[-1][1]+1: r[-1][1]=p
        else: r.append([p,p,s])
    print(b,' '.join('%d%s%s'%(a,'-%d'%z if z>a else '','*' if s else '') for a,z,s in r))
