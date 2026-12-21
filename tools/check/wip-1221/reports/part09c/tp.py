import re,sys; from L import *
for d in dates('2027-04-04','2027-05-15'):
    D=day(d); t=D['t'][0]
    ls=[re.sub('⟦[^⟧]*⟧','',x) for x in hour(D,'Matutinum').split('\n')]; ls=[x for x in ls if '<n>' not in x and x.strip()]
    i=next((k for k,x in enumerate(ls) if re.match('<h>In (Noct|I)',x)),None)
    if i is None: continue
    e=next((k for k in range(i,len(ls)) if ls[k].startswith('<h>Lectio')),len(ls)); seg=ls[i:e]
    an=[]; 
    for x in seg:
        if x.startswith('<r>Ant'):
            y=re.sub('<[^>]+>','',x)[5:38]
            if y not in an: an.append(y)
    ps=[re.sub('<[^>]+>','',x)[8:] for x in seg if x.startswith('<r>Psalmus')]
    v=[re.sub('<[^>]+>','',x)[3:32] for x in seg if x.startswith('<r>℣')]
    be=[re.sub('<[^>]+>','',x)[12:36] for x in ls if x.startswith('<r>Benedictio')]
    re_=[re.sub('<[^>]+>','',x)[3:28] for k,x in enumerate(ls) if x.startswith('<r>℟') and ls[k-1].startswith('<h>Resp')]
    print(d[5:],datetime.date.fromisoformat(d).strftime('%a'),t[:34],'|',an,ps,v[:1],be,re_)
