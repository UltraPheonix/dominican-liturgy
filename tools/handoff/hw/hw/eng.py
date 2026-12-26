"""the Dominican Passion tones on English words, as in Joseph's Matthew"""
import re,json,sys,collections
sys.path.insert(0,'/tmp/qc/hw')
from st1 import E,UN,key,words
import sh
H=json.load(open('/tmp/qc/hw/stress_en.json'))
UNS=set(UN)-{'art','o'}|{'there','nor','because','when','then','while'}
UNS-={'when','then','while','because','there'}
def stress(cur):
    S=[0]*len(cur); M=[False]*len(cur)
    for w in words(cur):
        q=key(''.join(cur[i][0].strip() for i in w))
        if len(w)==1: S[w[0]]=0 if q in UNS else 1; M[w[0]]=True; continue
        b=re.sub(r"'s$|s'$",'',q); p=H.get(q) or H.get(b)
        if not p or len(p)!=len(w):
            e=E.get(q) or E.get(b); 
            if isinstance(e,str):
                x=e.split('|'); n=len(x[0].split('-')); 
                if n==len(w): p=[0]*n; p[int(x[1])]=1; 
                if n==len(w) and len(x)>2 and int(x[2])>=0: p[int(x[2])]=2
        if not p or len(p)!=len(w): raise Exception('stress? %s %s %s'%(q,len(w),E.get(q)))
        for i,z in zip(w,p): S[i]=z
    return S,M
