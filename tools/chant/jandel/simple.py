"""simple.py: the habit of 1862 as one short rule, tried on the 1,378 pieces read from the book"""
import json,re,collections,sys
W='/tmp/wt-push2/'; D=json.load(open(W+'data/chant/j62.json')); T=json.load(open(W+'data/chant/office.json'))
kind=collections.defaultdict(set)
for k,v in T.items(): kind[v[0]].add('hy' if k.startswith('hy') else 'iv' if k.startswith('iv') else 're' if k.startswith(('re','rb')) else 'an')
def words(i):
    g=open(W+'data/chant/op/'+i+'.gabc',encoding='utf-8').read().split('%%')[-1]; ws=[[]]; k=0
    for t,n in re.findall(r'([^()]*)\(([^()]*)\)',g):
        if re.fullmatch(r'[cf]b?\d|::|:|;|,|;\d|,\d|',n.strip()): continue
        q=[c.lower() for c in re.findall(r'[a-mA-M](?![xy#])',n)]; t=re.sub(r'<[^>]*>','',t)
        if re.match(r'\s',t) or not ws[-1]: ws.append([])
        if t.strip() or not ws[-1]: ws[-1].append([t.strip(),list(q),k])
        else: ws[-1][-1][1]+=q
        k+=len(q)
    return [w for w in ws if w],k
def acc(w):
    a=[bool(re.search('[áéíóúýǽ]',x[0].lower())) for x in w]
    if any(a): return a
    if len(w)==1: return [True]
    if len(w)==2: return [True,False]
    return [None]*len(w)
def rule(q,gaps,dia,a,low):
    """q pitches of one syllable, gaps before notes, diamonds, a = accented (or monosyllable)"""
    n=len(q); o=['s']*n; s=0
    while s<n:
        e=s+1
        while e<n and not gaps[e]: e+=1
        for m in range(s,e):
            if dia[m]: o[m]='d'; continue
            nx=m+1<e; pv=m>s
            if e-s==1: o[m]=('r' if a else 's') if n==1 else ('r' if m==0 or True else 's')
            elif nx and dia[m+1] and q[m+1]<q[m]: o[m]='r'
            elif not pv and nx and q[m+1]<q[m]: o[m]='l'
            elif not nx and pv and not dia[m-1] and q[m-1]<q[m] and ord(q[m])-ord(q[m-1])<=2: o[m]='r'
        s=e
    return o
if __name__=='__main__':
    C=collections.defaultdict(collections.Counter); up=collections.defaultdict(collections.Counter); single=collections.Counter(); ven=collections.Counter(); conf=collections.Counter()
    for i,sh in D.items():
        S=re.findall(r'\.?[srRlLd]',sh); ws,k=words(i)
        if k!=len(S): continue
        for w in ws:
            A=acc(w)
            for (t,q,z),a in zip(w,A):
                n=len(q); x=[s[-1] for s in S[z:z+n]]; gaps=[s[0]=='.' or j==0 for j,s in enumerate(S[z:z+n])]; dia=[c=='d' for c in x]
                for c,b in zip(q,x):
                    if b in 'rRlL': up[c][b in 'RL']+=1
                if a is None: a=False if n==1 else True
                r=rule(q,gaps,dia,a,None); kd='/'.join(sorted(kind.get(i,{'-'})))
                for j in range(n):
                    if dia[j]: continue
                    g=x[j].lower()==r[j]; C[kd][g]+=1; C['all'][g]+=1
                    if n==1: C['one note'][g]+=1; 
                    elif (gaps[j] and (j+1==n or gaps[j+1])): single[(x[j].lower(),'first' if j==0 else 'last' if j==n-1 else 'mid',bool(A[0] is not None and a))]+=1; C['single in melisma'][g]+=1
                    else: C['group'][g]+=1; conf[(r[j],x[j].lower())]+=1
                if n==1 and int(i.split('-')[1])<60 and i[1]=='1': ven[('mono' if len(w)==1 else 'acc' if a else 'no',x[0].lower())]+=1
    for k,v in C.items(): print(k,sum(v.values()),round(v[True]/sum(v.values()),4))
    print(single.most_common(20)); print('Venite',ven); print(conf); print({c:round(up[c][True]/sum(up[c].values()),2) for c in sorted(up)})
