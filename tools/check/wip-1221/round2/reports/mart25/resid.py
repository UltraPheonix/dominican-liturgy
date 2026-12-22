"""after corrections: remaining differences between NEW text and witnesses, as text, by class"""
from flags import *
import flags as FG, cls, wit, cmp as CM
pun=lambda s:re.sub(r'[\w]','',s)
def resid(ks,D):
    agree=[];punc=[];rest=[]
    for k in ks:
        for f in flags(k,D):
            a=f['a']; d=f.get('d'); v=f.get('v')
            if f.get('p'): continue
            if d and v and d==v: agree.append((k,a,d,f['ctx'],f))
            elif d and nfd(d).lower()!=nfd(a).lower() and key(d)==key(a): punc.append((k,a,'d:'+d,f['ctx'],f))
            elif v and pun(v)!=pun(a) and key(v)==key(a): punc.append((k,a,'v:'+v,f['ctx'],f))
            elif d and key(d)!=key(a): rest.append((k,a,'d:'+d,f['ctx'],f))
            elif v and key(v)!=key(a) and not vrx(a).match(v): rest.append((k,a,'v:'+v,f['ctx'],f))
    return agree,punc,rest
if __name__=='__main__':
    P=load(); D=dots(P); ALLK=sorted(T,key=lambda k:(k<'12-23',k)); a,b=sys.argv[1:3]
    ks=[k for k in ALLK[ALLK.index(a):ALLK.index(b)+1] if k in D and all((n,s) in P for n,s in T[k]['pages'] if n<186)]
    A,B,C=resid(ks,D)
    for nm,L in (('AGREE',A),('PUNCT',B),('LETTERS',C)):
        print('--',nm,len(L))
        for k,x,y,c,f in L: print(' ',k,repr(x[:40]),'=>',y[:60],'|',c[:60])
