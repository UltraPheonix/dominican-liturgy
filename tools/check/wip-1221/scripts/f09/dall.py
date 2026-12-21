# HEAD (/tmp/wt-qc) against the worktree: line changes by kind, Latin and English
import json,glob,sys,re,difflib,collections
A0,B0='/tmp/wt-qc/data/office1909/','/tmp/wt-f09/data/office1909/'
load=lambda p: json.load(open(p)); Ca,Cb=load(A0+'common.json'),load(B0+'common.json')
K={0:collections.OrderedDict(),1:collections.OrderedDict()}; miss=collections.Counter(); lat=collections.Counter()
for f in sorted(glob.glob(B0+'20*/*.json')):
    k=f[-15:-5]; A,B=load(A0+k+'.json'),load(f); ds=k.replace('/','-')
    if A['t']!=B['t']: print('TITLE',ds,A['t'],B['t'])
    if set(A['h'])!=set(B['h']): print('HOURS',ds)
    for h in B['h']:
        for c in (0,1):
            L=lambda D,C:'\n'.join((D.get('b') or {}).get(r[c]) or C.get(r[c],'?MISSING') for r in D['h'].get(h,[])).split('\n')
            x,y=L(A,Ca),L(B,Cb)
            if '?MISSING' in y: miss[ds+' '+h]+=1
            if x!=y:
                d=[l for l in difflib.unified_diff(x,y,lineterm='',n=0) if not l.startswith(('@@','---','+++'))]
                K[c].setdefault((h,'\n'.join(d)),[]).append(ds)
        for r in B['h'][h]:
            g=lambda i:(B.get('b') or {}).get(i) or Cb.get(i,'')
            if len(g(r[0]).split('\n'))!=len(g(r[1]).split('\n')): lat[ds+' '+h+' '+g(r[0])[:40]]+=1
print('missing pieces',dict(miss)); print('rows with unequal lines',len(lat))
for c in (0,1):
    print('########','LATIN' if c==0 else 'ENGLISH')
    for (h,d),v in sorted(K[c].items(),key=lambda z:(-len(z[1]),z[1][0])): print('=====',h,len(v),' '.join(v)); print('\n'.join(l[:int(sys.argv[1]) if len(sys.argv)>1 else 170] for l in d.split('\n')))
