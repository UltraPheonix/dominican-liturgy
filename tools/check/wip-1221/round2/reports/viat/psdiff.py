import difflib,re,sys
exec(open('findps.py').read().split("if __name__")[0])
# which pages (pdf) of the Breviary give the text used here
P9={113:[212,213],114:[216],115:[216,217],116:[217],117:[110,111],119:[1471],120:[1472],121:[1472],122:[1473],123:[1473],124:[1473],125:[1474],126:[1474],127:[1474,1475],128:[1475],129:[1475,1476],130:[1476],131:[1479],132:[1479],133:[1479,1480]}
P24={113:[119,120],114:[163],115:[163,164],116:[145],117:[101,102],119:[164],120:[164],121:[164],122:[187],123:[187],124:[187,188],125:[188],126:[188],127:[209],128:[209],129:[209,210],130:[210],131:[210],132:[230],133:[128]}
def txt(b,n):
    pat={'24':'/home/claude/b1924/breviarium_1924/p%04d.json','09':'/tmp/w09/breviarium_1909_v1/p%04d.json'}[b]
    return ' '.join((x.get('text') or '') for x in lj(pat%n) if x.get('category') not in ('Page-header','Page-footer')).replace('\n',' ')
tok=lambda s:re.findall(r'[^\s]+',re.sub(r'\s+([:;?!,.*])',r'\1',s.replace('*',' * ').replace('†',' † ')))
def cmp(b,k,pp):
    t=KEY[(b,k)]; site=[]
    for L in t.split('\n'):
        m=re.match(r'<n>(\d+:\d+)</n> ',L); w=tok(strip(L[m.end():])); site+=[(x,m.group(1)) for x in w]
    book=tok(' '.join(txt(b,n) for n in pp))
    f=lambda w:re.sub(r'[^a-z*]','',na(w)) if w!='*' else '*'
    A=[f(x) for x,_ in site]; B=[f(x) for x in book]
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False); ops=[o for o in sm.get_opcodes()]
    out=[]
    for op,i,j,p,q in ops:
        if op=='equal':
            for u in range(j-i):
                x,y=site[i+u][0],book[p+u]
                if x!=y: out.append((site[i+u][1],x,y))
        elif op in('replace','delete') : out.append((site[i][1],' '.join(x for x,_ in site[i:j]),' '.join(book[p:q])[:80] if op=='replace' else '-'))
        elif op=='insert' and i not in(0,len(site)) and q-p<12: out.append((site[i][1],'+',' '.join(book[p:q])))
    return out
if __name__=='__main__':
    b=sys.argv[1]
    for (bb,k),t in sorted(KEY.items(),key=lambda x:(int(re.match(r'<n>(\d+)',x[1]).group(1)),int(re.match(r'<n>\d+:(\d+)',x[1]).group(1)))):
        if bb!=b: continue
        n=int(re.match(r'<n>(\d+)',t).group(1)); v=int(re.match(r'<n>\d+:(\d+)',t).group(1))
        if n==118: pp=[113,114,115] if (b=='09' and v<33) else ([123,124,125,126] if (b=='09' and v<113) else [126,127,128,129,130,131]) if b=='09' else ([102,103] if v<33 else [110,111,112,113,114,115,116])
        else: pp=(P9 if b=='09' else P24)[n]
        o=cmp(b,k,pp); print('##',b,k,n,pp,len(o)); 
        for x in o: print('   ',x)
