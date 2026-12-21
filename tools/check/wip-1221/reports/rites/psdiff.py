import re,unicodedata
def rd(p): return [l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip() and l[0] not in '#=']
A=rd('/tmp/wt-rites/tools/ashes/psalms_la.txt'); B=rd('/tmp/wt-rites/tools/rites/psalms1930_la.txt')
print(len(A),len(B),[a[0] for a in A]==[b[0] for b in B])
def bare(s): return ''.join(c for c in unicodedata.normalize('NFD',s.replace('ǽ','æ').replace('Ǽ','Æ')) if not unicodedata.combining(c)).lower()
W=lambda s:re.findall(r"[^\W\d]+|[*†]",s)
acc=[]
for a,b in zip(A,B):
    x,y=W(a[1]),W(b[1])
    if [bare(w) for w in x]!=[bare(w) for w in y]: print('WORDS',a[0],[ (p,q) for p,q in zip(x,y) if bare(p)!=bare(q)], len(x),len(y))
    for p,q in zip(x,y):
        if p!=q and bare(p)==bare(q): acc.append((a[0],p,q))
print(len(acc)); print(acc)
