import re,json,sys
s=open('/tmp/wt-push2/data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
def en(k):
    out=[]
    for b in D[k]['blocks']:
        if b['t']=='R': continue
        g=open('/tmp/wt-push2/gabc/%s.gabc'%b['id'],encoding='utf-8').read().split('%%\n')[1]; g=re.sub(r'\([^)]*\)','',g)
        for m in re.finditer(r'(<sc>(.)\.</sc>|✠)?([^<✠]*)',g):
            v={'c':'C','s':'S'}.get(m[2] or '','X' if m[1] else None); t=' '.join(m[3].split())
            if v and not(out and out[-1][0]==v): out.append([v,t])
            elif out: out[-1][1]+=' '+t
            elif t: out.append(['C',t])
    return out
def la(f):
    t=open('/tmp/wt-push2/tools/hw39/%s_parts.txt'%f,encoding='utf-8').read(); t=re.sub(r'\{[^}]*\}','',t); out=[['C','']]
    for w in re.split(r'(✠|(?<![A-Za-z])[CS](?= ))',t):
        if w in('✠','C','S'):
            v='X' if w=='✠' else w
            if out[-1][0]!=v: out.append([v,''])
        else: out[-1][1]+=' '+' '.join(w.split())
    return [o for o in out if o[1].strip()]
A,B=la(sys.argv[2]),en(sys.argv[1]); LA=sum(len(x[1])+8 for x in A); LB=sum(len(x[1])+8 for x in B)
import functools
sys.setrecursionlimit(100000)
pa=[0];pb=[0]
for x in A: pa.append(pa[-1]+(len(x[1])+8)/LA)
for x in B: pb.append(pb[-1]+(len(x[1])+8)/LB)
@functools.lru_cache(None)
def f(i,j):
    if i==len(A) and j==len(B): return 0,None
    best=(1e9,None)
    if i<len(A) and j<len(B) and A[i][0]==B[j][0]:
        c=f(i+1,j+1)[0]+abs(pa[i]-pb[j])*20+abs(len(A[i][1])-len(B[j][1])*LA/LB)/200; best=min(best,(c,'m'))
    if i<len(A): best=min(best,(f(i+1,j)[0]+1.5,'a'))
    if j<len(B): best=min(best,(f(i,j+1)[0]+1.5,'b'))
    return best
i=j=0
while (i,j)!=(len(A),len(B)):
    o=f(i,j)[1]
    if o=='m': i+=1;j+=1
    elif o=='a': print('ONLY LATIN ',i,A[i][0],A[i][1][:110],'| before it in English:',B[j-1][1][-70:]); i+=1
    else: print('ONLY ENGLISH',j,B[j][0],B[j][1][:110],'| before it in Latin:',A[i-1][1][-70:]); j+=1
