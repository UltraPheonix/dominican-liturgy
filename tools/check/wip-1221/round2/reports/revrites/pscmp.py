import sys,re,json,unicodedata,difflib,importlib
sys.argv=['q']; src=open('/tmp/qc/t/q.py').read().split("a=sys.argv[1:]")[0]; exec(src)
sys.path.insert(0,'/tmp/qc/out/revrites/t/tools/rites'); from sick_psalms import PS
def text(ed,a,b):
    bk='1909.1' if ed=='1913' else '1924'
    out=[]
    for n in range(a,b+1): out.append(' '.join(x.get('text','') for x in pg(bk,n) if x.get('category') not in('Page-header','Page-footer')))
    t=' '.join(out); t=re.sub(r'<[^>]+>|\*\*|\$','',t); t=re.sub(r'(\w)-\s+(\w)',r'\1\2',t); return re.sub(r'\s+',' ',t)
tok=lambda s: re.findall(r"[\wæœǽÆŒǼ́]+|[:;,.?!*†()]",unicodedata.normalize('NFC',s))
plain=lambda w: na(w)
for (ed,n),(s,nt,V) in PS.items():
    if n==113: continue
    m=re.search(r'pdf (\d+)(?:-(\d+))?',s); a=int(m[1]); b=int(m[2] or a)
    T=tok(text(ed,a,b)); W=tok(' '.join(v[1] for v in V))
    # align
    sm=difflib.SequenceMatcher(None,[plain(x) for x in W],[plain(x) for x in T],autojunk=False)
    bad=[]; pos=[]; 
    for v in V: pos+= [v[0]]*len(tok(v[1]))
    first=None
    for op,i,j,k,l in sm.get_opcodes():
        if op=='equal':
            for x in range(j-i):
                if W[i+x]!=T[k+x]: bad.append((pos[i+x],W[i+x],T[k+x]))
        else:
            if op=='insert':
                g=' '.join(T[k:l])
                if i==0 or i==len(W): continue
                if len(g)>40: g=g[:40]+'...'
                bad.append((pos[min(i,len(pos)-1)],'+',g)) if not re.fullmatch(r'[\d ]+',g) else None
            else: bad.append((pos[i],' '.join(W[i:j]),' '.join(T[k:l])[:60]))
    print('==',ed,n,s,len(W),'diffs',len(bad))
    for x in bad: print('   ',x)
