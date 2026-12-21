import json,glob,re,sys,collections
EN=re.compile(r'\b(the|and|which|with|shall|of the|is said|are said)\b')
LA=re.compile(r'\b(et|est|quod|sunt|cum|dicitur|dicuntur|nobis|Dómin\w*|autem|enim)\b')
def strip(t): return re.sub(r'<n>.*?</n>|<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩','',t)
out=collections.Counter(); ex=collections.defaultdict(list)
for rite,base in (('1954','data/office'),('1909','data/office1909')):
    C=json.load(open(base+'/common.json'))
    for f in sorted(glob.glob(base+'/202*/*.json')):
        D=json.load(open(f)); B=D['b']
        for h,rows in D['h'].items():
            for r in rows:
                if len(r)<2: continue
                la=strip(B.get(r[0]) or C.get(r[0]) or ''); en=strip(B.get(r[1]) or C.get(r[1]) or '')
                if not la or not en: continue
                le=len(EN.findall(la)); ll=len(LA.findall(en))
                if le>=3: out[(rite,'EN in LA')]+=1; ex[(rite,'EN in LA')].append((f[-15:-5],h,la[:110]))
                if ll>=4 and len(LA.findall(en))>len(EN.findall(en)): out[(rite,'LA in EN')]+=1; ex[(rite,'LA in EN')].append((f[-15:-5],h,en[:110]))
print(out)
for k,v in ex.items():
    seen=set(); n=0
    for d,h,t in v:
        if t in seen: continue
        seen.add(t); n+=1; print(k,d,h,repr(t))
        if n>=5: break
