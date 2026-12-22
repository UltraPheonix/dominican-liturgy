import sys,re,difflib,datetime,json
from ent import *
S=open('/tmp/mart/m.xml',encoding='utf-8',errors='replace').read(); O=re.split(r'<OBJECT ',S)[1:]
import html
def ptext(pg):
    out=[]
    for li in re.split(r'<LINE>',O[pg-1])[1:]:
        out+= [html.unescape(html.unescape(m.group(1))) for m in re.finditer(r'<WORD coords="[^"]*">([^<]+)</WORD>',li)]
    J=[];i=0
    while i<len(out):
        w=out[i]
        while re.search(r'\w[-­]$',w) and i+1<len(out): i+=1; w=w[:-1]+out[i]
        J.append(w); i+=1
    return J
k=lambda w:na(w).replace(' ','')
fold=lambda s:re.sub(r'[ltij1f]','i',re.sub('[ceo]','c',re.sub(r'rn|m','nn',s)))
def ediff(d,of='1909'):
    i,t=entry(of,d); L=[l for l in t.split('\n') if not re.match(r'<h>|<r>|⟦|Et álibi',l)]
    a=[w for l in L[1:] for w in re.sub(r'<[^>]+>','',l).split() if k(w)]
    (sc,q)=loc(' '.join(a)); p=sc[0][1]; P=[x for x in (p-1,p,p+1)]
    b=[(w,x) for x in P for w in ptext(x) if k(w)]
    sm=difflib.SequenceMatcher(None,[k(w) for w in a],[k(w) for w,_ in b],autojunk=False); ops=[o for o in sm.get_opcodes()]
    res=[]
    for op,x,y,u,v in ops:
        if op=='equal' or (x in(0,len(a)) and y==x) : continue
        if op=='insert' and (x==0 or x==len(a)): continue
        s1=''.join(k(w) for w in a[x:y]); s2=''.join(k(w) for w,_ in b[u:v])
        if x==0 and len(s2)>len(s1)+6: s2=s2[-len(s1)-2:]
        if y==len(a) and len(s2)>len(s1)+6: s2=s2[:len(s1)+2]
        r=difflib.SequenceMatcher(None,fold(s1),fold(s2),autojunk=False).ratio()
        if r<.8: res.append((' '.join(a[max(0,x-1):x]),' '.join(a[x:y]),' '.join(w for w,_ in b[u:v])[:160],b[min(u,len(b)-1)][1],round(r,2)))
    return sc[:2],res
if __name__=='__main__':
    d=datetime.date.fromisoformat(sys.argv[1]); e=datetime.date.fromisoformat(sys.argv[2])
    while d<=e:
        try: sc,res=ediff(str(d))
        except Exception as x: print(d,'ERR',x); d+=datetime.timedelta(1); continue
        print('==',d,sc); [print('   ',*r,sep=' | ') for r in res]; d+=datetime.timedelta(1)
