import json,glob,re
W='/tmp/wt-qc/data/office/'; C=json.load(open(W+'common.json'))
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}; K=D.get('k') or {}; g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    out=[]
    for h,rs in D['h'].items():
        for i,r in enumerate(rs):
            t=g(r[0])
            if re.search(r'trophǽum|trophæum|festum cánimus beátæ',t): out.append((h[:4]+str(i),'MART' if 'troph' in t else 'non-mart',str(K.get(r[0]) or '')[:60]))
    if out: print(f[-15:-5],(D.get('t') or [''])[0][:60],out)
