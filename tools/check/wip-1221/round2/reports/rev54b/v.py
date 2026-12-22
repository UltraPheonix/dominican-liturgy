import json,os,sys
D='/tmp/qc/out/r54/D2p1/data/office'
L='/tmp/wt-push2/data/office'
def day(d,root=D):
    f='%s/%s/%s.json'%(root,d[:4],d[5:]); 
    if not os.path.exists(f): f='%s/%s/%s.json'%(L,d[:4],d[5:])
    return json.load(open(f))
C=json.load(open(L+'/common.json')) if os.path.exists(L+'/common.json') else {}
PS={}
def ps(i):
    n=i.split('.')[0]
    if n not in PS:
        f=D+'/psalter/%s.json'%n
        if not os.path.exists(f): f=L+'/psalter/%s.json'%n
        PS[n]=json.load(open(f))
    return PS[n].get(i)
if __name__=='__main__':
    d,hs,col=sys.argv[1],sys.argv[2].split(','),sys.argv[3]
    full='full' in sys.argv
    R=day(d); print({k:v for k,v in R.items() if k not in('h','b','k')})
    for h in hs:
        print('######',d,h)
        for r in R['h'][h]:
            for c in ([0] if col=='la' else [1] if col=='en' else [0,1]):
                x=r[c] if len(r)>c else None
                t=R['b'].get(x,C.get(x,'!!'+str(x)))
                o=[]
                for l in t.split('\n'):
                    if l.lstrip('⟦').startswith('§') or '§' in l[:6]:
                        k=l.split('§')[1].split()[0]; p=ps(k)
                        if p and not full:
                            pl=p.split('\n'); l=l+'   ['+pl[0][:90]+' ... '+pl[-1][-60:]+'] (%d)'%len(pl)
                        elif p: l=l+'\n'+p
                    o.append(l)
                t='\n'.join(o)
                print(('' if c==0 else '    EN: ')+t.replace('\n','\n' if c==0 else '\n    EN: '))
            if 'cit' in sys.argv: print('    CIT',json.dumps(R.get('k',{}).get(r[0]),ensure_ascii=False)[:400],r[2:])
