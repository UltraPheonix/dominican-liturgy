# adds Psalm 113 (which the Processionals themselves print) to psalms_sick.txt, from the raw readings
import re
from paras import paras
exec(open('findps.py').read().split("if __name__")[0])
EN=[re.sub(r' [*†]','',m.group(1)) for m in (re.match(r'<n>\S+?</n> (.*)',l) for l in S['09']['11.E113'].split('\n'))]
REF=[re.match(r'<n>(\S+?)</n>',l).group(1) for l in S['09']['11.L113'].split('\n')]
o=[]
for ed,f in (('1913','raw13.txt'),('1930','raw30.txt')):
    P=paras(f); i=next(i for i,(p,t) in enumerate(P) if t.startswith('In éxitu')); j=next(j for j,(p,t) in enumerate(P) if t.startswith('Réquiem ætérnam...'))
    V=P[i:j]; assert len(V)==len(EN)==len(REF),(len(V),len(EN)); pg=sorted({p[0] for p,t in V}); k=sum(1 for p,t in V if p[0]==pg[0])
    pdf=[x+16 for x in pg] if ed=='1913' else [(x-x%2+26)//2 for x in pg]
    pdf=sorted(set(pdf))
    o.append('= %s 113 | Processionarium %s, pp. %d-%d (pdf %s) | '%(ed,ed,pg[0],pg[1],'-'.join(map(str,pdf)))); print(ed,pg,k)
    o+=['%s\t%s\t%s'%(r,t,e) for r,(p,t),e in zip(REF,V,EN)]
s=open('psalms_sick.txt',encoding='utf-8').read(); s=s.split('= 1913 113')[0]
s=s.replace('# "= edition psalm','# Psalm 113, which the Processionals print themselves (1913 pp. 184-185, 1930 pp. 182-183), stands at the end, as those pages have it.\n# "= edition psalm') if 'stands at the end' not in s else s
open('psalms_sick.txt','w',encoding='utf-8').write(s+'\n'.join(o)+'\n')
