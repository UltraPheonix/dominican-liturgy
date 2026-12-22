import pickle,json,re,difflib,unicodedata,sys
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('æ','ae').replace('œ','oe')
S=open('/tmp/mart/m.xml',encoding='utf-8',errors='replace').read()
O=re.split(r'<OBJECT ',S)[1:]
W=[]
for pg in range(347,440):
    o=O[pg-1]
    for li in re.split(r'<LINE>',o)[1:]:
        for m in re.finditer(r'<WORD coords="[^"]*">([^<]+)</WORD>',li): W.append((m.group(1),pg))
# join hyphens
J=[];i=0
while i<len(W):
    w,p=W[i]
    while re.search(r'\w[-­]$',w) and i+1<len(W): i+=1; w=w[:-1]+W[i][0]
    J.append((w,p)); i+=1
k=lambda w:re.sub(r'[^a-z]','',na(w))
JK=[(k(w),w,p) for w,p in J if k(w)]
P=json.load(open('/tmp/wt-push2/tools/b09/fix/constitutions1890.json'))['portions']
A=[]
for i,x in enumerate(P):
    for w in x['text'].split():
        if k(w): A.append((k(w),w,i))
sm=difflib.SequenceMatcher(None,[a[0] for a in A],[b[0] for b in JK],autojunk=False)
for op,a,b,c,d in sm.get_opcodes():
    if op=='equal': continue
    if d-c>60 : print('BIG',A[min(a,len(A)-1)][2],'|',' '.join(x[1] for x in A[a:b])[:300],'| book:',d-c,'words from p',JK[c][2]); continue
    print(A[min(a,len(A)-1)][2],'|',' '.join(x[1] for x in A[max(0,a-2):a]),'[[',' '.join(x[1] for x in A[a:b]),']] ->',' '.join(x[1] for x in JK[c:d]),'| p',JK[min(c,len(JK)-1)][2])
print('#### FILTERED')
fold=lambda s:re.sub(r'g','c',re.sub(r'[ltij1]','i',s))
for op,a,b,c,d in sm.get_opcodes():
    if op=='equal' or d-c>60: continue
    x=''.join(z[0] for z in A[a:b]); y=''.join(z[0] for z in JK[c:d])
    r=difflib.SequenceMatcher(None,fold(x),fold(y),autojunk=False).ratio()
    if r<0.72 or abs(len(x)-len(y))>3:
        i=A[min(a,len(A)-1)][2]
        if i<17: continue
        print(i,'|',' '.join(z[1] for z in A[max(0,a-2):a]),'[[',' '.join(z[1] for z in A[a:b]),']] ->',' '.join(z[1] for z in JK[c:d]),'| p',JK[min(c,len(JK)-1)][2])
