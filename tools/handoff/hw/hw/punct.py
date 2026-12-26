"""stops: ours against the page's text layer, both books' readings"""
import pickle,sys,difflib,re
sys.path.insert(0,'/tmp/qc/hw'); from plat import *; from marks2 import join
tot=0
for c in D:
    P=join(pickle.load(open('/tmp/qc/hw/marks_%s.pkl'%c,'rb'))); Q=[]
    for w in P:
        if not w[0] or len(w[0])<=1 and w[1].strip() not in('a','e','o'):
            m=re.search(r'[.,:;?!]',w[1]); 
            if Q and m and not Q[-1][1]: Q[-1][1]=m[0]
            continue
        m=re.search(r'([.,:;?!])[^\w]*$',w[1]); Q.append([w[0],m[1] if m else '',w[2],w[1]])
    T=[]
    for b in find(D[c][0]):
        if b['t']!='T' or b.get('pp')=='title': continue
        for x in text(b['la']).split():
            if x.startswith('⟦'): continue
            if N(x): m=re.search(r'([.,:;?!])[^\w]*$',x); T.append([N(x),m[1] if m else '',x])
            elif T and re.match(r'[.,:;?!]',x) and not T[-1][1]: T[-1][1]=x[0]
    if len(sys.argv)>1:
        for i in (100,400,900): T[i][1]='!'
    sm=difflib.SequenceMatcher(None,[t[0] for t in T],[q[0] for q in Q],autojunk=False); d=[]
    for a,b,n in sm.get_matching_blocks():
        for k in range(n):
            if T[a+k][1]!=Q[b+k][1]: d.append((Q[b+k][2],T[a+k][1] or '-',Q[b+k][1] or '-',' '.join(x[2] for x in T[max(0,a+k-3):a+k+3]),T[a+k][2]))
    print('###',c,len(d),'compared',sum(n for a,b,n in sm.get_matching_blocks()),'with a stop',sum(1 for t in T if t[1]),'page stops',sum(1 for q in Q if q[1])); tot+=len(d)
    for x in d: print('  p%d ours %s page %s | %s | at %s'%x)
