import json,glob,re,collections
LA=re.compile(r'\b(et|est|quod|sunt|cum|nobis|Dómin\w*|Deus|autem|enim|tuam|tuum|meus|super|ejus|qui|quæ|ad|in|de)\b')
EN=re.compile(r'\b(the|and|of|to|thy|thee|our|is|in|with|for|unto)\b')
def clean(t): return re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩|§\S+','',t).strip()
tot=collections.Counter(); ex=collections.defaultdict(list)
for rite,base in (('1954','data/office'),('1909','data/office1909')):
    C=json.load(open('/tmp/wt-push2/'+base+'/common.json'))
    for f in sorted(glob.glob('/tmp/wt-push2/'+base+'/202*/*.json')):
        D=json.load(open(f)); B=D['b']
        for h,rows in D['h'].items():
            for r in rows:
                if len(r)<2: continue
                la=B.get(r[0]) or C.get(r[0]) or ''; en=B.get(r[1]) or C.get(r[1]) or ''
                if not en or la==en: continue
                for l in en.split('\n'):
                    if l.startswith(('<n>','⟦')): continue
                    c=clean(l)
                    if len(c)<25: continue
                    nl=len(LA.findall(c)); ne=len(EN.findall(c))
                    if nl>=3 and ne<=1:
                        tot[(rite,'LA in EN')]+=1; ex[(rite,'LA in EN')].append((f[-15:-5],h,c[:100]))
                for l in la.split('\n'):
                    if l.startswith(('<n>','⟦')): continue
                    c=clean(l)
                    if len(c)<25: continue
                    nl=len(LA.findall(c)); ne=len(EN.findall(c))
                    if ne>=4 and nl<=1:
                        tot[(rite,'EN in LA')]+=1; ex[(rite,'EN in LA')].append((f[-15:-5],h,c[:100]))
print(tot)
for k,v in ex.items():
    c=collections.Counter(x[2] for x in v)
    print(k, len(c),'distinct')
    for t,n in c.most_common(12): print('   ',n,repr(t))
