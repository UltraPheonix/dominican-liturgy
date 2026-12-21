import sys; sys.path.insert(0,'/tmp/qc/out/rub54')
from vesp import *
from memfer import memo
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    o=[]
    for h in ('Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium'):
        t=txt(x,h,True); pr=len(re.findall(r'[Pp]rosternunt|[Pp]rostrati manent',re.sub(r'<n>¶.*?</n>','',t)))
        P=any(hd.startswith('Preces') for hd,ls in blocks(x,h))
        o.append((h[0:2],pr,P))
    if any(a[1] for a in o) or any(a[2] for a in o if a[0] in('La','Te','Se','No','Ve')):
        print(d,d.strftime('%a'),cls(d),x.title[:34],' '.join('%s:%d%s'%(a,b,'P' if c else '') for a,b,c in o),'|',[m[0][8:30] for m in memo(x,'Laudes')])
