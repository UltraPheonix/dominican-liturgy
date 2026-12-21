# line changes FB -> FA by kind (latin)
import json,glob,sys,re,difflib,collections
a,b=sys.argv[1:3]
def load(p): return json.load(open(p))
Ca,Cb=load(a+'/common.json'),load(b+'/common.json'); K=collections.defaultdict(list)
for f in sorted(glob.glob(b+'/20*/*.json')):
    k=f[-15:-5]; A,B=load(a+'/'+k+'.json'),load(f)
    for h in B['h']:
        L=lambda D,C:'\n'.join((D.get('b') or {}).get(r[0]) or C.get(r[0],'') for r in D['h'].get(h,[])).split('\n')
        x,y=L(A,Ca),L(B,Cb)
        if x==y: continue
        d=[l for l in difflib.unified_diff(x,y,lineterm='',n=0) if not l.startswith(('@@','---','+++'))]
        K[(h,'\n'.join(l[:170] for l in d))].append(k.replace('/','-'))
for (h,d),v in sorted(K.items(),key=lambda z:(-len(z[1]),z[1][0])):
    print('=====',h,len(v),' '.join(v[:60])); print(d[:int(sys.argv[3]) if len(sys.argv)>3 else 900])
