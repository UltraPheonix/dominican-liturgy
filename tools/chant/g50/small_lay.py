import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/qc/lq'); from odd import *
M[(9000,'')]=None
def q(n,idx,k=4):
    M2=dict(M); M2[(9001,'')]=(2,idx); r=run('/tmp/wt-push2/gabc/op-g50-%s.gabc'%n,(9001,''),M2,k); return r
if __name__=='__main__':
    for n,c in (('ego-autem-oliva-in',(171,172,177,178)),('jam-hiems-tr',(190,191)),('magnificat-of',(191,192)),('circumduxit-co',(192,193)),('quasi-stella-fr-gr',(194,195)),('o-patriarcha-al',(194,195)),('sanctitatis-se',(195,196)),('angeli-co',(212,213,214,215)),('laudes-ergo',(133,134,135,136,137))):
        o=[]
        for i in c:
            try: o.append((i,round(q(n,i,6 if '-se' in n else 4)['q'],2)))
            except Exception as e: o.append((i,repr(e)[:40]))
        print(n,o)
