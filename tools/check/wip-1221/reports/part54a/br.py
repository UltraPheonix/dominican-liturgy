# brief skeleton: python3 br.py DATES HOURS [w] : drops the constant rows
import sys
from skel import sk
from lib import *
def br(x,h,w=44):
    o=[]
    for r in sk(x,h,w):
        if r.startswith(('Incipit','Confiteor','Commemoratio Def','Psalmus 116 |')): continue
        if r.startswith('℣. Osténde nobis') : continue
        r=re.sub(r'\{s\}℣\. Dóminus vobíscum\. \| \{s\}℟\. Et cum spíritu tuo\. \| \{l\}℣\. Dómine exáudi oratiónem meam\. \| \{l\}℟\. Et clamor meus ad te véniat\. \| ','DV | ',r)
        r=r.replace(' | Glória | Sicut ','').replace(' | Orémus.','')
        r=re.sub(r' \| \[f:Si is, qui loquitur[^\]]*\]','',r); r=re.sub(r' \| \[f:Dicto post Orationem[^\]]*\]','',r); r=re.sub(r' \| \[f:Dicatur etiam Fid[^\]]*\]','',r)
        r=re.sub(r' \|  \|',' |',r)
        o.append(r)
    return o
if __name__=='__main__':
    a=sys.argv[1:]; w=int(a[2]) if len(a)>2 else 44
    for ds in a[0].split(','):
        x=day(D.date.fromisoformat(ds)); print('#####',ds,' / '.join(x.t))
        for h in (a[1].split(',') if len(a)>1 and a[1]!='all' else HRS):
            print('==',h)
            for r in br(x,h,w): print('  ',r)
