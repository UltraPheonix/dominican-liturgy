from lib import *
import sys
DROP=re.compile(r'^(Glória Patri, et F|Sicut erat in|§|Psalmus \d|Amen\.?$|Allelúia\.$|℟\. Dómine ad adj|℣\. Dómine exáudi|℟\. Et clamor|℣\. Dóminus vob|℟\. Et cum sp|Orémus|℟\. Deo gr|℟\. Amen)')
STD='642 642b 643 644 645 646 651 652 655 656 654 757 758 760 764 666 669 669b 668'
def sk(r,d,hs,w=70,skipnum='',sub=None):
    D,H=day(r,d); print('=====',r,d,(D.get('t') or [''])[0])
    for h in hs.split(','):
        h=next(x for x in HH if x.startswith(h)); print('##',h)
        for i,L in enumerate(H.get(h,[])):
            hd=plain(L[0]) if '<h>' in L[0] else ''
            if sub and not re.search(sub,' '.join(L)): continue
            ps=0
            for x in L:
                p=plain(x); fl=re.match(r'⟦(\w+)⟧',x); f=fl.group(1) if fl else ''
                if not p or DROP.match(p): continue
                if NOTE.search(x):
                    if not all(n in skipnum.split() for n in NOTE.findall(x)): print('   N[%s] %s'%(f,p[:260]))
                elif '<n>' in x: print('   R[%s] %s'%(f,p[:300]))
                elif '<h>' in x: print(' H[%d] %s'%(i,p[:90]))
                else: print('   %s%s'%('['+f+']' if f else '',p[:w]))
if __name__=='__main__':
    a=sys.argv; sk(a[1],a[2],a[3],int(a[4]) if len(a)>4 else 70,STD if len(a)>5 and a[5]=='std' else (a[5] if len(a)>5 else ''),a[6] if len(a)>6 else None)
