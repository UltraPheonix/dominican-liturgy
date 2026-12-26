from eng import *
# Matthew: the words of every ending with their stresses, and Joseph's notes
import sys
V=sys.argv[1]; B=sys.argv[2].split(',')
L=list(sh.members('mt'))
for n,(id,v,cl,bar,cur,f) in enumerate(L):
    if v!=V or bar not in B or cl!=(sys.argv[3] if len(sys.argv)>3 else {'c':'c3','x':'c3','s':'c2'}[v]): continue
    S,M=stress(cur); nx=L[n+1][1] if n+1<len(L) else '-'
    t=''.join((a.upper() if z==1 else a) if z!=2 else a.replace(a.strip(),a.strip()+'´') for (a,_),z in zip(cur[-9:],S[-9:]))
    j=sh.tail(v,cl,cur); print('%-2s %-46s %s'%(nx if bar=='::' else '',t.strip()[-46:],' '.join('%s'%x for _,x in cur[max(0,min(j,len(cur)-4)):])))
