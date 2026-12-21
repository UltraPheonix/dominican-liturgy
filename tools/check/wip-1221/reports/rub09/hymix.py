"""Hymns: every line on the site against the 1909 volumes (machine reading) and the 1924 Office's data; lists lines that are not in 1909."""
import json,re,glob,sys,collections,difflib
from load import *
W=lambda s:re.findall('[a-z]+',na(re.sub('<[^>]+>',' ',s)).replace('j','i'))
def read(p):
    s=open(p).read()
    try: x=json.loads(s,strict=False);return '\n'.join((y.get('text') or '') for y in x)
    except Exception: return '\n'.join(m.group(1).replace('\\n','\n') for m in re.finditer(r'"text": ?"((?:[^"\\]|\\.)*)"',s))
L9=collections.defaultdict(set);big=[]
for v in('v1','v2'):
    for p in sorted(glob.glob('/tmp/w09/breviarium_1909_%s/*.json'%v)):
        t=read(p);n=v+' '+p[-8:-5].lstrip('0')
        big.append(' '+' '.join(W(re.sub(r'-\s*\n\s*','',t)))+' ')
        for l in t.split('\n'):
            w=tuple(W(l))
            if 2<=len(w)<=9: L9[w].add(n)
BIG='|'.join(big)
idx=collections.defaultdict(set)
for w in L9:
    for x in w:
        if len(x)>3: idx[x].add(w)
H24=set()
for f in sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json')):
    D=json.load(open(f))
    for t in D['b'].values():
        if 'Hymnus' in t[:200]:
            for l in re.split(r'<br>|\n',t): H24.add(tuple(W(l)))
S={}
for d in days():
    X=load(d)
    for h in H:
        for q in rows(X,h):
            if (head(q) or '')!='Hymnus': continue
            inc=None
            for f,l in q:
                if l.startswith(('<h>','<n>')) or 'præparatione' in l: continue
                for x in l.split('<br>'):
                    w=tuple(W(x))
                    if len(w)<2: continue
                    inc=inc or ' '.join(w[:4]);S.setdefault((inc,w),[re.sub('<[^>]+>','',x).strip(),[]])[1].append((d,h))
n=0
for (inc,w),(raw,v) in S.items():
    if ' '+' '.join(w)+' ' in BIG: continue
    c=collections.Counter(z for x in w for z in idx.get(x,()))
    best=max(c,key=lambda z:(difflib.SequenceMatcher(None,' '.join(w),' '.join(z)).ratio()),default=None) if c else None
    r=difflib.SequenceMatcher(None,' '.join(w),' '.join(best)).ratio() if best else 0
    n+=1;print('%s | %s | 1909: %s %s | %.2f | 1924:%s | %d× %s %s'%(inc,raw,' '.join(best or ()),sorted(L9.get(best,()))[:3],r,'yes' if w in H24 else 'no',len(v),v[0][0],v[0][1][:4]))
print(n,'of',len(S))
