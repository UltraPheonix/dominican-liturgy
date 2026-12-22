import datetime,re
from s import Day
d=datetime.date(2027,3,28)
def mm(D,h):
    o=[]
    for r in D.D['h'][h]:
        t=D.g(r[0])
        if t.startswith('<h>Memoria') or '\n<h>Memoria' in t:
            for q in re.split(r'(?=<h>Memoria)',t):
                if not q.startswith('<h>'): continue
                H=re.sub('<.*?>','',q.split('\n')[0]).replace('Memoria ','')
                a=[re.sub('<.*?>','',l) for l in q.split('\n') if 'Ant.' in l]; v=[re.sub('<.*?>','',l) for l in q.split('\n') if '℣.' in l]
                end=[l for l in q.split('\n') if re.search('Per (eúmdem )?(D|C)|Qui (tecum )?viv',l)]
                e='L' if end and 'sæcula sæculórum' in end[-1] else 's'
                pr=q.split('Orémus.\n')[-1][:28] if 'Orémus' in q else '-'
                o.append('%s «%s|%s|%s» %s'%(H[:26],a[0][5:27] if a else '',v[0][3:22] if v else '',pr,e))
    return o
if __name__=='__main__':
    while d<=datetime.date(2027,6,30):
        N=Day('new',str(d));L=Day('live',str(d))
        for h in('Laudes','Vespera'):
            n,l=mm(N,h),mm(L,h); print(str(d)[5:],h[0],' ;; '.join(n) or '—', '' if [x[:20] for x in n]==[x[:20] for x in l] else '   <LIVE: '+' ;; '.join(x[:18] for x in l)+'>')
        d+=datetime.timedelta(1)
