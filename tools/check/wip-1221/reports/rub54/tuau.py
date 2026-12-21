from memfer import *
from collections import defaultdict
PRO='isai|ierem|ezechiel|daniel|osee|ioel|amos|abdi|iona|michae|nahum|habacuc|sophon|aggae|zachar|malach'
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    cur=''; seen=[]
    for hd,ls in blocks(x,'Matutinum'):
        if not hd.startswith('Lectio'): continue
        body=[l for f,l in ls if not l.startswith(('<r>','<n>','<h>'))]
        t=' '.join(body); k=nk(t)
        m=re.search(r'(?:^|<n>|\b)((De|Incipit|In) [^.]{0,60}(prophet|Prophet)[^.]{0,30})',' '.join(l for f,l in ls))
        tt=' '.join(re.sub('<.*?>','',l) for f,l in ls)
        h=re.search(r'(De (libro|epístola|Epístola|Isaía|Jeremía|Ezechiéle|Daniéle|Actibus|Osée|Joéle|Amos|Abdía|Jona|Michǽa|Nahum|Hábacuc|Sophonía|Aggǽo|Zacharía|Malachía|\w+ prophéta)[^.]{0,50}|Incipit [^.]{0,50}|Homilía|Sermo |Léctio sancti)',tt)
        if h: cur=h.group(0)
        end='H' if 'haec dicit dominus deus conver' in k else 'T' if 'tu autem domine miserere' in k else '-'
        seen.append((hd,cur[:40],end))
    pr=[s for s in seen[:3]]
    if any(e=='H' for _,_,e in pr) or any(re.search(PRO,nk(c)) for _,c,_ in pr):
        ends=''.join(e for _,_,e in pr)
        print(d,x.title[:30],'|',pr[0][1],'|',ends,'|',pr[2][1] if len(pr)>2 else '')
