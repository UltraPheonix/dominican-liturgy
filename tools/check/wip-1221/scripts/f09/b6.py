import json,glob,re,collections
R='/tmp/wt-f09/data/office1909/'; C=json.load(open(R+'common.json'))
seen=collections.OrderedDict()
for f in sorted(glob.glob(R+'20*/*.json')):
    D=json.load(open(f)); g=lambda i:(D.get('b') or {}).get(i) or C.get(i,''); k=f[-15:-5].replace('/','-')
    for h,rows in D['h'].items():
        for r in rows:
            a,b=g(r[0]).split('\n'),g(r[1]).split('\n')
            if len(a)!=len(b): continue
            for x,y in zip(a,b):
                if 'Stéphanus autem full' in y or 'opened their treasures, they presented unto Him gifts' in y or ('⟦c⟧' in x and ('illo t' in y or re.match(r'⟦c⟧<r>(Sec[uú]ndum|℟\.</r> Deo)',y))): seen.setdefault((x,y),[]).append(k+' '+h)
for (x,y),v in seen.items(): print(v[:8],len(v)); print('   LA',x[:400]); print('   EN',y[:260])
