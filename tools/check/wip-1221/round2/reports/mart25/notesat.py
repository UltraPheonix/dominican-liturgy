import sys,re
rite,date=sys.argv[1:3]; hs=sys.argv[3].split(',') if len(sys.argv)>3 else None
prev=None; L=[l.rstrip('\n').split('\t') for l in open('d%s.tsv'%rite,encoding='utf-8') if l.startswith(date)]
last=None
for k,(d,h,i,j,f,x,en) in enumerate(L):
    if hs and h not in hs: continue
    if h!=last: print('######',rite,d,h); last=h
    if '⟨' in x:
        nxt=next((re.sub('<[^>]+>','',y[5])[:50] for y in L[k+1:] if '⟨' not in y[5] and y[5].strip()),'')
        print('%s.%s [%s] %s   -> %s'%(i,j,f,re.sub('<[^>]+>','',x)[:150],nxt))
