import json,glob,hashlib,re,sys
hid=lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]
R='/tmp/wt-push2/data/office1909/'; C=json.load(open(R+'common.json'))
EN={}
for f in glob.glob(R+'202*/*.json'):
    d=json.load(open(f)); B=d.get('b',{})
    for h,rows in d['h'].items():
        for r in rows:
            a=(B.get(r[0]) or C.get(r[0]) or '').split('\n'); e=(B.get(r[1]) or C.get(r[1]) or '').split('\n')
            if len(a)==len(e):
                for x,y in zip(a,e):
                    if x!=y and 'preparation' not in y: EN.setdefault(x,y)
for ds in sys.argv[1:]:
    p=R+'%s/%s.json'%(ds[:4],ds[5:]); d=json.load(open(p)); B=d.setdefault('b',{}); n=0
    g=lambda i: B.get(i) or C.get(i) or ''
    for h,rows in d['h'].items():
        for r in rows:
            L=g(r[0]).split('\n'); E=g(r[1]).split('\n')
            if len(L)!=len(E): continue
            ch=False
            for i,(a,e) in enumerate(zip(L,E)):
                if a==e and a.endswith(', allelúia.') and re.match(r'<r>(Ant|℣|℟)\.</r> ',a):
                    base=a[:-len(', allelúia.')]
                    cands=[base+x for x in ('.',':','?','!',';',',')]
                    if L[i-1].startswith('<r>℣.</r> Glória Patri') and a.startswith('<r>℟.</r>'):   # the repeat after the Glória: as printed
                        b0=next((c for c in cands if c in EN),None)
                        L[i]=base+'.'; E[i]=EN.get(b0) or EN.get(base+'.') or '<r>℟.</r> English in preparation'; ch=True; continue
                    b0=next((c for c in cands if c in EN),None)
                    if b0: E[i]=re.sub(r'[.:;,?!]\s*$','',EN[b0])+', alleluia.'; ch=True
                    else: E[i]=a.split('</r> ')[0]+'</r> English in preparation'; ch=True
            if ch:
                la,en='\n'.join(L),'\n'.join(E); B[hid(la)]=la; B[hid(en)]=en; r[0],r[1]=hid(la),hid(en); n+=1
    json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':')); print(ds,n)
