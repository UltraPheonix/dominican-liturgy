from mat import *
if __name__=='__main__':
    pat=defaultdict(list)
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        L,R=lessons(x); td=any(hd=='Te Deum' or hd.startswith('Canticum Te Deum') for hd,_ in blocks(x,'Matutinum'))
        t=nk(' '.join(l for f,l in R[-1][1])); 
        sig=[]
        for hd,ls in R:
            q=[re.match(r'<r>(℟|℣)',l).group(1) if re.match(r'<r>(℟|℣)',l) else 'n' if l.startswith('<n>') else '-' for f,l in ls if l.strip()]
            g=any('Glória Patri' in l for f,l in ls)
            sig.append(''.join(c for c in q if c!='n')+('G' if g else ''))
        c=cls(d); pat[(c if c in('DEF','FERP') else 'x', season(d),td,'|'.join(sig))].append(d)
        nn=len(R)
        for i,(hd,ls) in enumerate(R):
            g=any('Glória Patri' in l for f,l in ls); last=(i%3==2)
            if fe(d) in(-3,-2,-1) or c=='DEF': 
                if g: print('GLORIA triduum',d,hd)
                continue
            if last and not g and not(-14<=fe(d)<0): print('no Gloria',d,x.title[:30],hd)
            if not last and g: print('extra Gloria',d,x.title[:30],hd,cls(d))
            if last and g and -14<=fe(d)<0: print('Gloria in Passiontide',d,x.title[:30],hd,c)
            if last and not g and -14<=fe(d)<0: print('noG passion',d,x.title[:30],hd,c)
    for k,v in sorted(pat.items(),key=lambda q:str(q[0])): print(k,len(v),[str(q) for q in v[:3]])
