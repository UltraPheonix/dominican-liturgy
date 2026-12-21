from vmodel3 import *
def coll(x,h):
    for hd,ls in blocks(x,h):
        if hd=='Oratio':
            for f,l in ls:
                if not l.startswith(('<n>','<r>')) and nk(l) not in('oremus',''): return re.sub('<.*?>','',l)
    return None
if __name__=='__main__':
  print('--- Vespers collect equal to neither Lauds')
  for d in dates():
    x=day(d); n=d+T1
    if x.src!='b24a' or n>D.date(2027,12,31): continue
    v=coll(x,'Vespera'); l=coll(x,'Laudes'); m=coll(day(n),'Laudes')
    if nk(v or '')!=nk(l or '') and nk(v or '')!=nk(m or ''): print(d,x.title[:30],'->',day(n).title[:30],'\n   V',(v or '')[:110],'\n   L',(l or '')[:110],'\n   N',(m or '')[:110])
  print('--- Hours vs Lauds')
  for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    l=coll(x,'Laudes'); o={h:coll(x,h) for h in('Tertia','Sexta','Nona')}
    bad=[h for h in o if nk(o[h] or '')!=nk(l or '')]
    if bad: print(d,x.title[:40],'L:',(l or '')[:70],'|',{h:(o[h] or '')[:70] for h in bad})
