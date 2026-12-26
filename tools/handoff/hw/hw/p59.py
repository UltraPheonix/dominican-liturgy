import re,unicodedata,difflib
W='/tmp/wt-push2/tools/hw39/'
def nz(w): 
    w=w.lower().replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u'); return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c)))
def m65(a,b):
    t='\n'.join(open('/tmp/qc/hw/m65/p%03d.txt'%p).read() for p in range(a,b+1)); return re.sub(r'(\w)-\n+(\w)',r'\1\2',t)
def dm(a,b):
    import pymupdf; d=pymupdf.open('/tmp/en_sources/dm.pdf'); return re.sub(r'(\w)-\n(\w)',r'\1\2','\n'.join(d[p-1].get_text() for p in range(a,b+1)))
for n,a,b,da,db,frm in () if __name__!='__main__' else (('passio',87,88,315,327,7),('marcus',90,91,333,341,7),('lucas',92,93,346,354,8)):
    L=open(W+n+'_parts.txt',encoding='utf-8').read().strip().split('\n\n'); A=[(w,k+1) for k,p in enumerate(L) if k+1>=frm for w in p.split() if nz(w) and w not in('C','S')]
    for nm,T in (('1965',m65(a,b)),('1959',dm(da,db))):
        B=[w for w in T.split() if nz(w) and w not in('C','S','€')]
        x=[nz(w) for w,_ in A]; y=[nz(w) for w in B]; print('=====',n,nm,len(x),len(y))
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
            if op=='equal' or (op=='insert' and nm=='1959') : continue
            p=''.join(x[i1:i2]); q=''.join(y[j1:j2])
            if p==q or (difflib.SequenceMatcher(None,p,q).ratio()>.72 and op=='replace'): continue
            if nm=='1959' and op=='replace' and j2-j1>12: q='...'
            print('  %d'%A[min(i1,len(A)-1)][1],op,' '.join(w for w,_ in A[i1:i2])[:110],'|',' '.join(B[j1:j2])[:140] if q!='...' else '...')
