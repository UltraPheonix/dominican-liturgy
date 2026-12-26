import re,glob,collections
W='/tmp/wt-push2/gabc/'; TEN={'c':{'c3':'h'},'s':{'c2':'i','c3':'k'},'X':{'c3':'e','cb3':'e','c2':'c'}}
SEEN={}
for f in sorted(glob.glob(W+'op-passio-en-*.gabc')):
    b=open(f,encoding='utf-8').read().split('%%',1)[1]; i=f[-10:-5].strip('-'); clef=None; v=None; cnt=collections.Counter()
    if len(re.findall(r'\([^)]*\)',b))<3: print('SHORT',i,b[:80])
    for m in re.finditer(r'([^()]*)\(([^)]*)\)',b):
        t,n=m[1],m[2]; mk=re.search(r'<sc>([a-z])\.</sc>|(✠)',t)
        if mk:
            if cnt: 
                top=cnt.most_common(1)[0][0]
                if (v,clef,top) not in SEEN: SEEN[(v,clef,top)]=[]
                SEEN[(v,clef,top)].append(i)
            v=mk[1] or 'X'; cnt=collections.Counter()
        if re.fullmatch(r'[cf]b?[1-4]',n): clef=n; continue
        if re.fullmatch(r'[a-m]',n): cnt[n]+=1
    if cnt:
        top=cnt.most_common(1)[0][0]; SEEN.setdefault((v,clef,top),[]).append(i)
for k,v in sorted(SEEN.items(),key=lambda x:-len(x[1])): print(len(v),k,v[:6])
