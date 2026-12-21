from mat import *
out=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    L,R=lessons(x); td=any(hd=='Te Deum' or hd.startswith('Canticum Te Deum') for hd,_ in blocks(x,'Matutinum'))
    for i,(hd,ls) in enumerate(R):
        tx=[nk(re.sub('<r>.*?</r>','',l)) for f,l in ls if l.startswith('<r>℟')]
        if not tx: continue
        whole=sum(1 for q in tx if q==tx[0])
        # last line may equal the whole responsory with the asterisk part
        last=(i==len(R)-1)
        exp=1
        c=cls(d)
        if last and not td and (len(R)==9 or c in('BVM','INSO','INSI','INPR')) : exp=2
        if -14<=fe(d)<0 and not any('Glória Patri' in l for f,l in ls) and (i%3==2): exp=2
        if whole!=exp: out[(whole,exp,'last' if last else 'not last','TeDeum' if td else 'noTD',len(R))].append((str(d),i+1,c,x.title[:28]))
for k,v in out.items(): 
    print('whole said',k[0],'expected',k[1],k[2:],len(v)); 
    for q in v: print('    ',q)
