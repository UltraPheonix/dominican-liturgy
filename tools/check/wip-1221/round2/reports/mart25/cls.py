from wit import *
def vrx(w):
    o=''
    for c in w:
        if c in 'æǽœÆŒ': o+='(?:æ|ǽ|œ|ae|oe|[aáxeézsoóøcǎäàE&])'
        else: o+=re.escape(c)
    return re.compile(o+'$')
def vdiff(k):
    st=site_tokens(k); vt=vis_tokens(k); a=[x[0] for x in st]; b=[x[0] for x in vt]; out=[]
    ops=align(a,b)
    # trim: witness-only before first and after last equal
    eq=[o for o in ops if o[0]=='equal']; lo,hi=eq[0][3],eq[-1][4]
    M={} # site idx -> vis token
    for op,i1,i2,j1,j2 in ops:
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for i,j in zip(range(i1,i2),range(j1,j2)):
                M[i]=j
                if a[i]!=b[j] and not vrx(a[i]).match(b[j]): out.append((i,i+1,a[i],b[j],j))
        elif op=='insert':
            if j1>=lo and j2<=hi: out.append((i1,i1,'',' '.join(b[j1:j2]),j1))
        else: out.append((i1,i2,' '.join(a[i1:i2]),' '.join(b[j1:j2]) if j1>=lo-1 and j2<=hi+1 else '~',j1))
    return st,vt,M,out
if __name__=='__main__':
    import collections
    n=0;C=collections.Counter()
    for k in T:
        st,vt,M,o=vdiff(k)
        for x in o: C['ins' if not x[2] else 'del' if x[3]in('','~') else 'rep']+=1
        n+=len(o)
        if k in('12-23','12-24','01-05'):
            for x in o: print(k,x)
    print(n,C)
