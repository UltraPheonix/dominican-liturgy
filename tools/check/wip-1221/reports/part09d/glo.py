import sys,glob,re,collections
sys.path.insert(0,'.')
C=collections.Counter(); ex={}
for f in sorted(glob.glob('d/*.txt')):
    s=open(f).read(); m=re.search(r'######Laudes\n(.*?)(?=\n######|\Z)',s,re.S)
    if not m: continue
    cur=None; seq=[]
    for l in m.group(1).split('\n'):
        t=re.sub('<[^>]+>','',l).strip()
        a=re.search(r'(Psalmus \d+|Canticum trium|Canticum: |Canticum [A-Z])',t)
        if l.strip().startswith('<r>') and a or '<h>' in l and a: cur=a.group(1); seq.append([cur,0])
        elif t.startswith('Glória Patri, et Fílio') and seq: seq[-1][1]+=1
    k=' '.join('%s%s'%(x.replace('Psalmus ',''),'+G'*n) for x,n in seq); C[k]+=1; ex.setdefault(k,f[2:12])
for k,n in C.most_common(20): print(n,ex[k],k[:220])
