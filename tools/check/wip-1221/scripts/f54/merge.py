import json,re,sys,os,collections
W,F='/tmp/wt-f54/data/office/','/tmp/f54/FA/data/office/'
dry='--write' not in sys.argv
Cw,Cf=json.load(open(W+'common.json')),json.load(open(F+'common.json'))
tot=collections.Counter()
for x in open('merged_dates.txt').read().split():
    p=x[:4]+'/'+x[5:]+'.json'; a,b=json.load(open(W+p)),json.load(open(F+p))
    g=lambda d,C,i:(d.get('b') or {}).get(i) or C.get(i)
    if set(a)!=set(b): print(x,'keys',set(a)^set(b))
    ch=0
    for h in a['h']:
        A,B=a['h'][h],b['h'].get(h)
        if B is None or len(A)!=len(B): print(x,h,'rows',len(A),B and len(B)); continue
        for i,(r,s) in enumerate(zip(A,B)):
            if g(a,Cw,r[0])!=g(b,Cf,s[0]):
                if len(r)!=len(s): print(x,h,i,'rowlen',r,s)
                ch+=1; tot[h]+=1
                p1,p2=g(a,Cw,r[0]).split('\n'),g(b,Cf,s[0]).split('\n')
                n1=lambda L:' '.join(' '.join(L).replace('<br>',' ').replace('..','.').split())
                keep = n1(p1)==n1(p2)
                e1,e2=g(a,Cw,r[1]),g(b,Cf,s[1])
                s=[s[0],r[1] if keep else s[1]]+list(s[2:])
                if not keep: print(x,h,i,'EN changed' if e1!=e2 else 'EN same')
                kk=(a.get('k') or {}).get(r[0]),(b.get('k') or {}).get(s[0])
                if kk[1] and s[0] not in a.setdefault('k',{}): a['k'][s[0]]=kk[1]
                if not kk[1]: print('  no citation',x,h,i,kk)
                A[i]=s
                for t in s[:2]:
                    if g(a,Cw,t) is None: a.setdefault('b',{})[t]=g(b,Cf,t)
                for t in s[:2]: assert g(a,Cw,t) and (t!=s[0] or g(a,Cw,t)==g(b,Cf,t)),(x,h,i,t)
    if ch and not dry:
        used={t for h in a['h'].values() for r in h for t in r[:2]}
        a['b']={k:v for k,v in a['b'].items() if k in used}
        if 'k' in a: a['k']={k:v for k,v in a['k'].items() if k in used}
        json.dump(a,open(W+p,'w'),ensure_ascii=False,separators=(',',':'))
    if ch: print(x,ch)
print(tot)
