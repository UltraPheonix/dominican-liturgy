"""dp.py: the pieces of Fr Thompson's book with the syllables set by position: between two bars... every syllable of a line has at least one group; cost = distance of its first group from its vowel"""
import json,sys,re
sys.path.insert(0,'/tmp/qc/w50/dec'); import assemble as A
def system(s):
    size=s['size']; els=[dict(e) for e in s['els'] if e['k']!='acc']
    while els and els[-1]['k']=='n' and els[-1]['s']=='small': els.pop()
    syl=A.tokens(s['lyr']); L=[x for x in syl if not x.get('rub')]; rub=[x for x in syl if x.get('rub')]; clef=None; G=[]
    for e in els:
        if e['k']=='clef': clef=clef or e['c']; continue
        if e['k']=='n':
            if G and G[-1]['k']=='g' and e['x']-G[-1]['lx']<0.13*size: G[-1]['n'].append(e); G[-1]['lx']=e['x']; continue
            fl=G.pop()['p'] if G and G[-1]['k']=='flat' else None; G.append({'k':'g','x':e['x'],'lx':e['x'],'n':[e],'flat':fl})
        elif e['k']=='flat': G.append({'k':'flat','x':e['x'],'p':e['p']})
        elif e['k']=='bar': G.append({'k':'bar','x':e['x'],'b':e['b']})
    N=[g for g in G if g['k']=='g']; n,m=len(N),len(L); INF=1e9
    if m==0: return clef,G,L,rub,None
    sc=size/40
    if n<m: return clef,G,L,rub,'few'
    # D[j][i]: first i groups given to first j syllables
    D=[[INF]*(n+1) for _ in range(m+1)]; P=[[0]*(n+1) for _ in range(m+1)]; D[0][0]=0
    for j in range(1,m+1):
        va=L[j-1]['va']
        nx=L[j]['va'] if j<m else 1e9
        for i in range(j,n+1):
            for k in range(j-1,i):          # groups k..i-1 to syllable j-1
                if D[j-1][k]>=INF: continue
                c=abs((N[k]['x']+1.8*sc)-va)/sc
                for q in range(k+1,i): c+=max(0,(N[q]['x']-nx)/sc+3)+0.5*(1 if N[q]['x']-N[q-1]['lx']>9*sc else 0)
                if D[j-1][k]+c<D[j][i]: D[j][i]=D[j-1][k]+c; P[j][i]=k
    i=n; asg=[None]*n; cost=[0]*m
    for j in range(m,0,-1):
        k=P[j][i]
        for q in range(k,i): asg[q]=j-1
        cost[j-1]=round(abs((N[k]['x']+1.8*sc)-L[j-1]['va'])/sc,1); i=k
    for g,a in zip(N,asg): g['s']=a
    return clef,G,L,rub,cost
def notes(g):
    N=g['n'][:]
    for q in range(len(N)-1):
        if N[q]['s']=='small' and N[q+1]['s']!='small' and abs(N[q]['x']-N[q+1]['x'])<1.5: N[q],N[q+1]=N[q+1],N[q]
    return (A.L[g['flat']+3]+'x' if g.get('flat') is not None else '')+''.join(A.notestr(x) for x in N)
def render(s):
    clef,G,L,rub,cost=system(s)
    if cost in(None,'few'): return clef,None,False,cost
    seq=[(g['x'],1,g) for g in G if g['k'] in('g','bar')]+[(r['x'],0,r) for r in rub]; seq.sort(key=lambda t:(t[0],t[1])); out=''; cur=None; buf=''
    def fl():
        nonlocal out,cur,buf
        if cur is not None: out+=L[cur]['t']+'('+buf+')'+(' ' if L[cur]['end'] else '')
        cur=None;buf=''
    for x,k,g in seq:
        if k==0: fl(); out+=('*' if g['t']=='*' else '<i>'+g['t']+'</i>')+'() '; continue
        if g['k']=='bar':
            if cur is not None and any(q[1]==1 and q[2]['k']=='g' and q[0]>x and q[2]['s']==cur for q in seq): buf+=')('+g['b']+')('; continue
            fl(); out=out[:-3]+'('+g['b']+') ' if out.endswith('() ') else out+'('+g['b']+') '; continue
        if g['s']!=cur: fl(); cur=g['s']
        elif buf and not buf.endswith('('): buf+='/'
        buf+=notes(g)
    fl(); return clef,out,not L[-1]['end'],cost
def pieces(items):
    P=[];cur=None
    for it in items:
        if it['k']=='text':
            if it['y']<40: continue
            if cur: P.append(cur); cur=None
            continue
        clef,g,cont,cost=render(it); g0=None
        if g is None: _,g,cont=A.system_gabc(it,None); g0=1
        if cur is None: cur={'page':it['page'],'lab':it['lab'],'clef':clef,'gabc':'('+(clef or 'c4')+') '+g,'cont':cont,'few':g0 or 0,'cost':[cost]}
        else:
            sep='' if cur['cont'] else ' '
            if clef and clef!=cur['clef']: cur['gabc']+=' ('+clef+')'; cur['clef']=clef; sep=' ' if not cur['cont'] else ''
            cur['gabc']+=sep+g; cur['cont']=cont; cur['few']+=g0 or 0; cur['cost'].append(cost)
    if cur: P.append(cur)
    return P
if __name__=='__main__':
    for b in ('a1','a2a','a2b','a3','a4'):
        P=pieces(json.load(open('/tmp/qc/w50/dec/items_%s.json'%b))); json.dump(P,open('/tmp/qc/w50/dec/dp_%s.json'%b,'w'),ensure_ascii=False); print(b,len(P),len(json.load(open('/tmp/wt-push2/tools/chant/pieces/pieces_%s.json'%b))),sum(1 for p in P if p['few']))
