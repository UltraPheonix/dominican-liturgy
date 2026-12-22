import datetime,re
from s import Day
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); L=Day('live',str(d))
    def g(D):
        m=[]; 
        for r in D.D['h']['Matutinum']:
            t=re.sub('<.*?>','',D.g(r[0])); q=re.search(r'sancti Evang\S+ secúndum (\w+)\.?\s*\(?(Cap\. ?\d+)?',t)
            if q:
                i=t.find(q.group(0)); m.append('%s %s «%s»'%(q.group(1)[:5],q.group(2) or '', t[i+len(q.group(0)):i+len(q.group(0))+60].replace('\n',' ').replace('In illo témpore','')))
        p=[]
        for r in D.D['h']['Prima']:
            t=re.sub('<.*?>','',D.g(r[0]))
            if 'Evangelio legendum' in t or 'Constitutión' in t:
                x=[l for l in t.split('\n') if l.startswith('⟦c⟧') and ('Secúndum' in l or 'illo' in l or 'Cap' in l) or 'Constitut' in l]
                p.append(' '.join(x)[:130].replace('⟦c⟧',''))
        return ' || '.join(m), ' '.join(p)
    m,p=g(N); lm,lp=g(L)
    print(str(d)[5:],'| M:',m[:120],'| P:',p[:112], '' if p==lp else '  <L:'+lp[:70]+'>'); d+=datetime.timedelta(1)
