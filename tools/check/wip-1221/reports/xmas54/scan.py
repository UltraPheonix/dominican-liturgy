import json,glob,re,collections
W='/tmp/wt-qc/data/office/'
C=json.load(open(W+'common.json'))
days=sorted(glob.glob(W+'202*/*.json'))
import sys
mode=sys.argv[1]
tot=collections.Counter(); ex=collections.defaultdict(list)
for f in days:
    d=f[-10:-5]; y=f.split('/')[-2]; date=y+'-'+d
    D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}
    g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    for h,rows in D['h'].items():
        for i,r in enumerate(rows):
            la=g(r[0]); en=g(r[1]) if len(r)>1 else ''
            if mode=='resp':   # structure of responsories
                if '<h>Responsorium' in la:
                    L=[x for x in la.split('\n') if re.match(r'(⟦\w+⟧)*<r>[℣℟]',x)]
                    s=''.join('V' if '℣' in x[:12] else 'R' for x in L)
                    G=[('G' if 'Glória Patri, et F' in x else '') for x in L]
                    s=''.join(('G' if g_ else c) for c,g_ in zip(s,G))
                    br='B' if 'breve' in la[:40] else 'M'
                    tot[br+' '+s]+=1; ex[br+' '+s].append('%s %s%d'%(date,h[:4],i))
            if mode=='en':
                for pat in sys.argv[2:]:
                    if re.search(pat,en): tot[pat]+=1; ex[pat].append('%s %s%d'%(date,h[:4],i))
            if mode=='la':
                for pat in sys.argv[2:]:
                    if re.search(pat,la): tot[pat]+=1; ex[pat].append('%s %s%d'%(date,h[:4],i))
for k,v in tot.most_common(): print(v,k,'|',', '.join(ex[k][:12]))
