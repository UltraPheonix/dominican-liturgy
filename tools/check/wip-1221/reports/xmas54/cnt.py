import json,glob,re,collections
W='/tmp/wt-qc/data/office/'; C=json.load(open(W+'common.json'))
P0=[('perDom',r'Through Christ our Lord\.\s*Through Christ our Lord'),('perSame',r'[Tt]hrough the same\. Through the same'),('MarBl',None),('R9',None)]
cnt=collections.defaultdict(list)
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}; g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    for h,rs in D['h'].items():
        for i,r in enumerate(rs):
            if len(r)<2: continue
            la,en=g(r[0]),g(r[1]); w=f[-15:-5].replace('/','-')+' '+h[:4]+str(i)
            for n,p in P0[:2]:
                if re.search(p,en): cnt[n].append(w)
            for a,b in (('Alma Virgo vírginum intercédat','Eternal Father'),('Nos cum Prole p','grace of the Holy Spirit'),('Jesus Maríæ Fílius sit','May Christ to all His people'),('Stella María maris','Spirit\'s fire')):
                if a in la and b in en: cnt['marian '+a].append(w)
            if 'Ad gáudia Paradísi' in la and 'Sole-begotten' in en: cnt['lesson v blessing'].append(w)
            if re.search(r'Sole-begotten, mercifully',en) and 'Ad gáudia' not in la: cnt['Sole other'].append(w)
for k,v in cnt.items(): print(k,len(v),len({x[:10] for x in v}),v[:6])
