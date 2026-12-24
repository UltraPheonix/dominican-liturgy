"""off.py: the Office copies of the responsories with the bars of their printing at Matins (pp. 8-34)"""
import sys; sys.path.insert(0,'/tmp/qc/abl'); from cbars import *
P,A=pickle.load(open('/tmp/qc/abl/b.pkl','rb'))
SKIP={('r01',89),('r03',108),('r03',154)}; FIX={('r01',113):';',('r03',185):':',('r03',228):'::',('r04',300):':'}
for f,r,o in A:
    i=os.path.basename(f)[7:-5]
    if i=='r05': continue
    a,z=P[i]; S=[s for p in range(a,z+1) for s in page(1,p)]; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; N=len(T); D={k:(FIX.get((i,k),y),x) for k,x,y,_ in cmpb(f,r,S) if (i,k) not in SKIP and k<N}
    D={k:v for k,v in D.items() if v[0]!=v[1]}
    for k in sorted(D,reverse=True):
        y,x=D[k]; e=T[k-1][2]; c=b.index(')',e)+1; assert len(y.replace('::',':'))==1,(i,k,y)
        nx=T[k][2]; assert c<=nx,(i,k,'inside a syllable')
        if x!='-':
            m=re.search(r'\('+re.escape(x)+r'\d?\)',b[c:nx+1]); assert m,(i,k,x,b[c:nx]); b=b[:c+m.start()]+'('+y+')'+b[c+m.end():]
        else:
            rest=b[c:]; b=b[:c]+(' (%s)'%y if rest[0]==' ' else ' (%s) '%y)+rest
            if rest[0] not in ' ': print('INSIDE WORD',i,k,b[c-20:c+20])
    open('/tmp/qc/abl/off_%s.gabc'%i,'w',encoding='utf-8').write(b.lstrip('\n')); print(i,len(D))
