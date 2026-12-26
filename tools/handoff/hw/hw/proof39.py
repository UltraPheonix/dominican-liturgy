"""proof39.py KEY A B: the 1939 day against the machine reading of the Missal, files A..B of m39pages: what the page has and we have not, and the reverse"""
import re,sys,json,unicodedata,difflib
sys.path.insert(0,'/tmp/qc/hw'); from dd import J
def N(w):
    w=w.lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i').replace('v','u')
    return ''.join(c for c in unicodedata.normalize('NFD',w) if c.isalpha() and ord(c)<128)
def ours(k):
    out=[]
    def w(B):
        for b in B:
            if b['t'] in 'TRHLIF' and b.get('la') and not b.get('x'):
                for x in re.sub(r'[{}*^✠|]',lambda m:' ' if m[0] in '|✠' else '',b['la']).split():
                    if N(x): out.append((N(x),x,b['t']))
            if b.get('blocks'): w(b['blocks'])
    for s in J['1939'][k]: w(s['blocks'])
    return out
def theirs(a,b):
    out=[]
    for n in range(a,b+1):
        t=open('/tmp/wt-push2/tools/sources/m39pages/%d.txt'%n,encoding='utf-8').read().replace('\xad\n','').replace('­\n','').replace('-\n','')
        for x in t.split():
            if N(x): out.append((N(x),x,n))
    return out
if __name__=='__main__':
    k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); O=ours(k); T=theirs(a,b); print(k,len(O),'ours',len(T),'page')
    # index of page 4-letter-tolerant: use bag of joined text for fuzzy search
    tj=''.join(x[0] for x in T); oj=''.join(x[0] for x in O)
    def grams(s,n=9): return {s[i:i+n] for i in range(len(s)-n+1)}
    TG=grams(tj); OG=grams(oj)
    def runs(X,G,lab):
        j=''.join(x[0] for x in X); pos=[]; p=0
        cov=[False]*len(j)
        for i in range(len(j)-8):
            if j[i:i+9] in G:
                for q in range(i,i+9): cov[q]=True
        res=[];cur=[]
        for w,o,tg in X:
            c=sum(cov[p:p+len(w)])/len(w); p+=len(w)
            if c<.5: cur.append((o,tg))
            else:
                if cur: res.append(cur)
                cur=[]
        if cur: res.append(cur)
        for r in res:
            L=sum(len(N(x[0])) for x in r)
            if L>=int(sys.argv[4] if len(sys.argv)>4 else 12): print(lab,r[0][1],' '.join(x[0] for x in r)[:300])
    runs(T,OG,'PAGE ONLY'); runs(O,TG,'OURS ONLY')
