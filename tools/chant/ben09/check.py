"""check.py: the notes of gabc/op-b09-* beside what the small reader (rd.py) saw on the page, in order; prints every difference to be looked at on the image"""
import re,sys,os,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from rd import *; from ben09 import C
AT={'venite':[('6L',5,7),('6R',0,7)],'adoro':[('8L',1,4)],'osalutaris':[('8R',0,5)],'aveverum':[('9L',0,6)],'panis-1':[('9L',6,7),('9R',0,3)],'panis-2':[('9R',3,7)],'pontifice':[('10L',0,4)],'tuespetrus':[('10L',4,5),('10R',0,1)],
    'tantum-1':[('10R',1,5)],'tantum-2':[('10R',5,7),('11L',0,2)],'tantum-3':[('11L',2,6)],'tantum-4':[('11L',6,7),('11R',0,3)],'tantum-5':[('11R',3,7)],'tantum-6':[('12L',0,4)],'laudate-5':[('12L',4,6)],'laudate-6':[('12R',0,2)],'corjesu':[('12R',2,3)],'parce':[('12R',3,5)]}
def seen(a):
    out=[]
    for s,i,j in a:
        b=half(int(s[:-1]),s[-1])
        for st in staves(b)[i:j]:
            H,B,sp=read(b,st); x0=st[0][0]
            # the clef: two pieces one over the other at the head of the staff
            for q in range(min(3,len(H)-1)):
                if abs(H[q][0]-H[q+1][0])<6 and 1.4<abs(H[q][1]-H[q+1][1])<2.6 and H[q][0]-H[0][0]<30: H=H[q+2:]; break
            for x,p,w,h,ar,_ in H: out.append(NM[max(0,min(12,int(round(p))+3))])
            out.append('|')
    return out
def ours(k):
    g=C[k][5]; g=g.split('\n')[0]+(' '+g.split('\n')[1].split('(::)')[-2] if k[:6] in('tantum',) or k[:5]=='panis' else ' '.join(['']+g.split('\n')[1:]))
    return [m[1].lower() for q in re.findall(r'\(([^()]*)\)',g) if not re.fullmatch(r'[cf]\d',q) for m in re.finditer(r'([a-mA-M])(?![xy0-9])',re.sub(r'[;:,]\d?',' ',q))]
if __name__=='__main__':
    for k in (sys.argv[1:] or C):
        a=ours(k); b=[x for x in seen(AT[k])]; bb=[x for x in b if x!='|']
        d=[(op,''.join(a[max(0,i1-4):i1])+'['+''.join(a[i1:i2])+']',''.join(bb[j1:j2])) for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,bb,autojunk=False).get_opcodes() if op!='equal']
        print(k,len(a),len(bb),' '.join('%s %s>%s'%x for x in d))
