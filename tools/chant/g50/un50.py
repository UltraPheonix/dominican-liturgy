"""every run of our notes that has no place on the page"""
from cf50 import *
def runs(r):
    T=[t for t in r['T'] if t[0]=='n']; R=r['R']; out=[]; i=0
    while i<len(R):
        if R[i] is None:
            j=i
            while j<len(R) and R[j] is None: j+=1
            out.append((i,j,T[i][2],T[j-1][2])); i=j
        else: i+=1
    return out
if __name__=='__main__':
    M=pagemap(); P=json.load(open('g50_pages.json')); c=collections.Counter(); al=[]
    for f in sorted(P):
        if tuple(P[f]) not in M and f not in OV: continue
        r=best(f,M,P); u=runs(r); n=sum(b-a for a,b,_,_ in u); lq=0
        for a,b,p,q in u:
            t=r['b'][max(0,p-1):q+1]; liq=re.match(r'.[a-m][~<>]',r['b'][p-1:p+2]) is not None or r['b'][q+1:q+2] in '~<>'
            al.append((f,a,b,p,q,liq))
        c['notes']+=len(r['G']); c['unmatched']+=n
    pickle.dump(al,open('un50.pkl','wb')); print(c,len(al), sum(1 for a in al if a[5]),'files',len({a[0] for a in al})); 
    print(collections.Counter(a[2]-a[1] for a in al).most_common(12))
    for f in ('5189','9881','8039','7314','6369','6071','op-g50-o-patriarcha-al','op-g50-quasi-stella-fr-gr','op-g50-sanctitatis-se','op-g50-angeli-co','5877','op-g50-iste-sanctus'):
        k='gabc/%s.gabc'%f; r=best(k,M,P); print('==',f,round(r['q'],2),re.findall(r'\(([^()]*[cf]b?\d[^()]*)\)',r['b']))
        for a,b,p,q in runs(r):
            if b-a>2: print('   ',b-a,re.sub(r'\s+',' ',r['b'][max(0,p-25):min(len(r['b']),max(q+8,p+60))])[:170])
