# blessings: Latin blessing -> English blessing, counts over the year (1954)
import json,glob,re,collections
W='/tmp/wt-qc/data/office/'
C=json.load(open(W+'common.json'))
T=collections.defaultdict(collections.Counter); ex={}
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}
    g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    for h,rows in D['h'].items():
        for i,r in enumerate(rows):
            if len(r)<2: continue
            la,en=g(r[0]),g(r[1])
            a=re.search(r'Benedictio\.?</r>\s*([^\n]+)',la); b=re.search(r'Blessing\.?</r>\s*([^\n]+)',en)
            if a and b and 'Dei omnipot' not in a[1]:
                T[a[1]][b[1]]+=1; ex.setdefault((a[1],b[1]),f[-15:-5]+' '+h[:4]+str(i))
for k,v in T.items():
    print(k)
    for e,n in v.most_common(): print('    %4d %s   [%s]'%(n,e,ex[k,e]))
