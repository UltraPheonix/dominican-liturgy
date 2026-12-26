import re,json,sys,difflib,unicodedata,collections
sys.path.insert(0,'/tmp/qc/hw'); from plat import *
def fold(w): return N(w)
def load(p): return open(p,encoding='utf-8',errors='ignore').read()
M=load('/tmp/claude-0/s/397270239298/scratchpad/m39ocr.txt'); M2=load('/tmp/qc/mw/m39pdf.txt')
H=load(W+'tools/handoff/scratch/hs1890.txt')
def toks(t):
    t=re.sub(r'(?:\xad|-|¬)\s*\n\s*','',t); return [(fold(x),x) for x in t.split() if fold(x)]
MT,M2T,HT=toks(M),toks(M2),toks(H)
def gidx(T,n=3):
    d=collections.defaultdict(list)
    for i in range(len(T)-n+1): d[tuple(x[0] for x in T[i:i+n])].append(i)
    return d
def align(T,X,name):
    """our words T against witness X, by anchors of 3 words, nearest; report where our words are not there"""
    ix=gidx(X); cov=[None]*len(T); last=None
    for i in range(len(T)-2):
        L=ix.get(tuple(x[0] for x in T[i:i+3]))
        if L:
            for q in range(3): cov[i+q]=1
    return cov
for c,(k,bk) in D.items():
    B=find(k); T=[(fold(x),x) for b in B if b['t']=='T' and b.get('pp')!='title' for x in text(b['la']).split() if not x.startswith('⟦') and fold(x)]
    C=[align(T,X,n) for X,n in ((MT,'39'),(M2T,'39b'),(HT,'90'))]
    bad=[i for i in range(len(T)) if not (C[0][i] or C[1][i])]; bad2=[i for i in range(len(T)) if not C[2][i]]
    both=[i for i in bad if not C[2][i]]
    print('###',c,len(T),'words; not in the 1939 reading',len(bad),'; not in 1890',len(bad2),'; in neither',len(both))
    # groups in neither
    g=[]; 
    for i in both:
        if g and i-g[-1][-1]<=1: g[-1].append(i)
        else: g.append([i])
    for x in g: print('   ',' '.join(t[1] for t in T[max(0,x[0]-3):x[0]]),'[',' '.join(T[i][1] for i in x),']',' '.join(t[1] for t in T[x[-1]+1:x[-1]+4]))
