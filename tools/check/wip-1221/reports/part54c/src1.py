import re,datetime,sys
from tab import secs
from hom import na
pages=[]
for p in open('book.txt').read().split('@@@ ')[1:]:
    n=int(p.split('\n')[0]); t=re.sub(r'\[\w+\??\]','',re.sub(r'-\n','',p)); pages.append((n,re.sub(r'\s+',' ',na(t))))
def where(txt):
    w=na(txt).split(); 
    for a in (0,4,9,15):
        k=' '.join(w[a:a+6])
        if len(k)<20: continue
        r=[n for n,t in pages if k in t]
        if r: return r
    return []
def area(ns):
    s=set()
    for n in ns:
        s.add('T' if 75<=n<1035 else 'S' if 1035<=n<1928 else 'C' if 1928<=n<2130 else 'X' if n>=2130 else '?')
    return ''.join(sorted(s))
if __name__=='__main__':
    d=datetime.date(2026,11,29); e=datetime.date(2027,12,31)
    while d<=e:
        full=open('d/%s.txt'%d).read(); t=full.split('\n')[0][6:]; M=full.split('######')[1]
        L=re.split(r'<h>Lectio (\w+)</h>',M); o=[]
        for i in range(1,len(L),2):
            if L[i] not in('j','ij','iij'): continue
            b=[re.sub('<[^>]*>','',x) for x in L[i+1].split('\n') if x and not x.startswith(('⟦','<','='))]
            body=max(b[:6],key=len) if b else ''
            p=where(body); o.append(L[i]+':'+area(p)+str(p[:2]))
        R=re.split(r'<h>Responsorium (\w+)</h>',M); q=[]
        for i in range(1,len(R),2):
            if R[i] not in('j','ij','iij'): continue
            m=re.search(r'℟\.</r> ([^\n]*)',R[i+1]); p=where(m.group(1)) if m else []; q.append(area(p)+str(p[:2]))
        print(d,d.strftime('%a'),t[:58],'|',' '.join(o),'| RR',' '.join(q))
        d+=datetime.timedelta(1)
