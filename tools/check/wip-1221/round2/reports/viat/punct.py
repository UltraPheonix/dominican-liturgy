import re,difflib,unicodedata
exec(open('ocr.py').read().split("for f,ed in")[0])
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe')) if c.isalpha() and not unicodedata.combining(c))
T=lambda s:[w for w in re.sub(r'(\w)[-•·] ?\n',r'\1',s).replace('\n',' ').split()]
for f,ed in (('raw13a.txt','13'),('raw30a.txt','30'),('raw13.txt','13'),('raw30.txt','30'),('raw13p.txt','13'),('raw30p.txt','30')):
    for p,t in raw(f).items():
        if (ed=='13' and p in(175,176)) or (ed=='30' and p in(171,172,173)): continue
        g=lambda s:re.sub(r'\s+([:;?!,.])',r'\1',s)
        a=T(g(re.sub(r'[*℣℟¶]\.?|✠','',t))); b=T(g(re.sub(r'\*','','\n'.join(ocr(ed,p)))))
        A=[na(x) for x in a]; B=[na(x) for x in b]; out=[]
        for op,i,j,k,m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            if op=='equal':
                for u in range(j-i):
                    x,y=a[i+u],b[k+u]; px,py=re.sub(r'[\wæœǽ́-]','',x),re.sub(r'[\wæœǽ́-]','',y); cap=x[:1].isupper()!=y[:1].isupper()
                    if px!=py or cap: out.append('%s|%s'%(' '.join(a[max(0,i+u-1):i+u+1]),y))
        print('--',f,p,' ; '.join(out))
