from compall import *
fl={l.split('\t')[0] for l in open('compline_alleluia.tsv')}
print('site has Alleluia outside Paschaltide on:')
r=[]
for d in dates():
    x=day(d)
    if x.src!='b24a' or D.date(2027,3,27)<=d<=D.date(2027,5,22): continue
    o=comp(x); rb=o.get('Responsorium breve') or o.get('Responsorium') or []
    if rb and 'llel' in rb[0]: r.append(str(d)[2:])
print(r)
for d in dates():
    x=day(d)
    if not x.src: continue
    c=cls(d)
    if c in('TD','TD1','TD2') and not (D.date(2027,1,24)<=d<=D.date(2027,5,21)):
        p=d-T1
        a='eve:'+('F' if str(p) in fl else 'no('+(winner(p) if day(p).src=='b24a' else 'nb')+')') if p>=D.date(2026,11,1) else ''
        n=d+T1
        b='own:'+('F' if str(d) in fl else 'no('+(winner(d) if n<=D.date(2027,12,31) and day(n).src=='b24a' and x.src=='b24a' else 'nb')+' '+x.src+')')
        if 'no' in a or 'no' in b: print(d,d.strftime('%a'),x.title[:40],c,a,b)
