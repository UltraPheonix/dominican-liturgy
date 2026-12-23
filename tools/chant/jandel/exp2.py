"""exp2.py: every printed group of notes: its contour, the shapes read, and how often the book prints that contour so"""
import sys,json,collections; sys.path.insert(0,'/tmp/qc/jd')
from exp import run
O=run(); T=collections.defaultdict(collections.Counter); G=[]
for i,(S,D,E,r) in O.items():
    from exp import syl
    q=[c for w in syl(i) for x in w for c in x[1]]; 
    if len(q)!=len(S): print('len',i,len(q),len(S)); continue
    cur=[]
    for z in range(len(S)):
        if S[z][0]=='.' and cur: G.append((i,cur)); cur=[]
        cur.append(z)
    if cur: G.append((i,cur))
    for (ii,c) in G[-1:]: pass
Q={i:[c for w in syl(i) for x in w for c in x[1]] for i in O}
def key(i,c):
    q=Q[i]; S=O[i][0]; return ''.join('d' if S[z][-1]=='d' else 'n' for z in c)+'|'+''.join(('^' if ord(q[b])-ord(q[a])>2 else '/') if q[b]>q[a] else ('v' if ord(q[a])-ord(q[b])>2 else '\\') if q[b]<q[a] else '-' for a,b in zip(c,c[1:]))
for i,c in G: T[key(i,c)][''.join(O[i][0][z][-1] for z in c)]+=1
look=[]; c0=collections.Counter()
fix=0
for i,c in G:
    S,D,E,r=O[i]
    ws=[(z,d[1][1]) for z in c for d in r['d'] if d[0]==z and d[1][0]=='w']
    if not ws: continue
    t=T[key(i,c)]; n=sum(t.values()); s=[S[z][-1] for z in c]
    for z,ch in ws:
        u=list(s); u[c.index(z)]=ch
        if len(c)==1: ok=E.get(z)=='T'
        else: ok=t[''.join(u)]>5*t[''.join(s)] and t[''.join(u)]>=5
        if ok: S[z]=S[z][:-1]+ch; s=u; fix+=1; D.pop(z,None)
print('faint tails taken by the rule',fix)
T.clear()
for i,c in G: T[key(i,c)][''.join(O[i][0][z][-1] for z in c)]+=1

for i,c in G:
    S,D,E,r=O[i]; s=''.join(S[z][-1] for z in c); t=T[key(i,c)]; n=sum(t.values()); share=t[s]/n; dd=[z for z in c if z in D and D[z][1][0]!='w']
    if len(c)==1:
        z=c[0]; e=E.get(z); x=s
        bad=(e=='T' and x=='s') or (e=='s' and x in 'rRlL') or x=='?' or (dd and not e)
        why='single'
    else:
        bad='?' in s or (dd and share<.6) or (n>=30 and share<.05) or (n<30 and dd); why='group'
    c0[(why,bool(bad))]+=1
    if bad: look.append((i,c[0],c[-1],why,round(share,3),n))
print(c0); print(len(look),collections.Counter(x[0] for x in look).most_common(5)); json.dump(look,open('/tmp/qc/jd/look.json','w'))
for k in sorted(T,key=lambda k:-sum(T[k].values()))[:14]: print(k,sum(T[k].values()),T[k].most_common(4))
