import json,glob,re,sys,collections
W=sys.argv[1]+'/data/'+sys.argv[2]+'/'; C=json.load(open(W+'common.json')); rx=re.compile(sys.argv[3]); col=int(sys.argv[4]) if len(sys.argv)>4 else 0
S=collections.OrderedDict()
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}
    for h,rs in D['h'].items():
        for i,r in enumerate(rs):
            if len(r)<=col: continue
            t=B.get(r[col]) or C.get(r[col]) or ''
            for m in rx.finditer(t): S.setdefault(t[max(0,m.start()-45):m.end()+25].replace('\n','/'),[]).append(f[-15:-5]+' '+h[:4]+str(i))
print(sum(map(len,S.values())),len(S))
for k,v in S.items(): print(len(v),v[0],'|',k)
