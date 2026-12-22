"""the 1909 Martyrology entry read at Prime of a date (site text) and its place in m.pdf; and a word diff with the machine text of the clean copy"""
import pickle,re,sys,difflib,datetime,json
from crop import na,words
MW=pickle.load(open('w/mw.pkl','rb')); I=pickle.load(open('w/idx.pkl','rb'))
SETS=[set(na(w[0]).replace(' ','') for w in p[2]) for p in MW]
def entry(of,d):
    for i,t in I[of][d]['Prima']:
        if t.startswith('<h>Martyrologium'): return i,t
def loc(t):
    q=[na(w).replace(' ','') for w in t.split()]; q=[w for w in q if len(w)>4]; sc=[(sum(w in s for w in q),i+1) for i,s in enumerate(SETS[:330])]
    sc.sort(reverse=True); return sc[:3],len(q)
if __name__=='__main__':
    for d in sys.argv[1:]:
        i,t=entry('1909',d); print('=====',d,i,loc(t)); print(t)
