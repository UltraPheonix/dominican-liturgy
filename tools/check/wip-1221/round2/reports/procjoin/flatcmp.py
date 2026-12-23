import re,difflib
def seq(f):
    b=open(f,encoding='utf8').read().split('%%',1)[-1]; clef='c4'; out=[]; flat=set()
    for m in re.finditer(r'([^()]*)\(([^()]*)\)',b):
        t=re.sub(r'<[^>]*>','',m.group(1)); g=m.group(2)
        if re.fullmatch(r'[cf]b?[1-4]',g.strip()): clef=g.strip(); continue
        if re.fullmatch(r'::|:|;\d?|,|`|\'',g.strip()): flat=set(); continue
        if re.match(r'\s',m.group(1)) and t.strip(): flat=set()
        for u in re.finditer(r'([a-m])([xy])|([a-mA-M])|[;:,]\d?',g):
            if u.group(2): (flat.add if u.group(2)=='x' else flat.discard)(u.group(1))
            elif u.group(3): n=u.group(3).lower(); out.append((n,n in flat,t.strip()))
    return clef,out
def cmpf(a,b):
    ca,A=seq(a); cb,B=seq(b); pa=[ord(n)-97 for n,_,_ in A]; pb=[ord(n)-97 for n,_,_ in B]
    k=max(range(-7,8),key=lambda d:sum(1 for x,y in zip(pa[:40],[q+d for q in pb[:40]]) if x==y)); pb=[x+k for x in pb]; r=[]; same=0
    for op,i,j,k2,l in difflib.SequenceMatcher(None,pa,pb,autojunk=False).get_opcodes():
        if op=='equal':
            for x in range(j-i):
                same+=1
                if A[i+x][1]!=B[k2+x][1]: r.append('%s: here %s, there %s'%(next((A[q][2] for q in range(i+x,-1,-1) if A[q][2]),''),'flat' if A[i+x][1] else 'natural','flat' if B[k2+x][1] else 'natural'))
    print(a.split('/')[-1],'~',b,ca,cb,'notes',len(A),len(B),'common',same,'| flats differ:',len(r),r[:14])
P='tools/proc/gabc/'
for a,b in (('gabc/op-pange-iii.gabc','data/chant/op/10004.gabc'),('gabc/op-pange-iii.gabc','data/chant/op/6008.gabc'),('gabc/op-pange-iii.gabc','data/chant/op/6223.gabc'),('gabc/op-pange-iii.gabc','data/chant/op/6591.gabc'),('gabc/op-pange-iii.gabc','gabc/op-hyf-o10004.gabc'),('gabc/op-pange-iii.gabc','gabc/op-hyf-o6008.gabc'),('gabc/op-pange-iii.gabc','gabc/op-hyf-pange-passio.gabc'),('gabc/op-pange-iii.gabc','gabc/op-tantum-iii.gabc'),
 (P+'asc_nonconturbetur.gabc','data/chant/op/J2-161-10.gabc'),(P+'asc_omnis.gabc','data/chant/op/5476.gabc'),(P+'asc_orex.gabc','data/chant/op/5946.gabc'),(P+'cc_lauda.gabc','gabc/4211.gabc'),(P+'cc_oquam.gabc','data/chant/op/5027.gabc'),(P+'cc_osacrum.gabc','data/chant/op/7187.gabc'),(P+'cc_unus.gabc','data/chant/op/J2-218-5.gabc'),(P+'cc_sacris.gabc','data/chant/op/5015.gabc'),
 (P+'pur_lumen.gabc','gabc/4722.gabc'),(P+'regina_caeli.gabc','data/chant/op/5320.gabc'),(P+'rog_exsurge.gabc','gabc/5451.gabc'),(P+'salve_regina.gabc','data/chant/op/9961.gabc')): cmpf(a,b)
