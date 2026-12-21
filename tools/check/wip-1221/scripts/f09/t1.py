import sys; sys.path.insert(0,'/tmp/wt-f09/tools/b09')
import build as b
for s in ('Verbum supérnum pródiens','Christe Redémptor ómnium'):
    print(s,'->',(b.HYM9.get(s) or '')[:80].replace('\n',' / ')); print([x[:60].replace('\n',' / ') for x in b.HYMALT9.get(s,[])])
print([k for k in b.HYMALT9])
print([ (k,b.HYM9[k][:70]) for k in b.HYM9 if k.startswith('Christe')])
