from lib import *
import functools
def clean(t): return re.sub(r'\s+',' ',re.sub(r'<br>',' ',re.sub(r'</?[a-z]>','',t))).strip()
def T(row,flags='',rub=False):
    o=[]
    for f,l in lines(row):
        if not rub and l.startswith('<n>'): continue
        o.append(clean(l))
    return [z for z in o if z]
def head(row):
    m=re.match(r'(?:⟦[a-z]*⟧)?<h>(.*?)</h>',row); return m.group(1) if m else ''
def rows(x,h): return x.h[h]
def find(x,h,hd):
    return [r for r in x.h[h] if any(re.match(hd,m) for m in re.findall(r'<h>(.*?)</h>',r))]
def rubs(x,h): return [clean(l) for r in x.h[h] for f,l in lines(r) if l.startswith('<n>') and '⟨' not in l]
def ps(x,h): 
    o=[]
    for r in x.h[h]:
        for f,l in lines(r):
            m=re.match(r'(?:<h>)?(?:<r>)?(Psalmus \d+[^<]*|Canticum [^<]*)',l)
            if m: o.append(m.group(1).strip())
    return o
def psn(x,h):
    o=[]
    for p in ps(x,h):
        m=re.match(r'Psalmus (\d+)(?:, (\w+))?',p); o.append((m.group(1)+(('.'+m.group(2)) if m.group(2) else '')) if m else 'C:'+p[9:22])
    return o
def ants(x,h,upto=None):
    o=[]
    for r in x.h[h]:
        for f,l in lines(r):
            c=clean(l)
            if c.startswith('Ant. '): o.append(c[5:])
    return o
def sec(x,h,hd):
    r=find(x,h,hd); return T(r[0]) if r else None
def mems(x,h): return [ (re.findall(r'<h>(.*?)</h>',r)[0],T(r)) for r in x.h[h] if re.search(r'<h>Memoria',r)]
def temporal(x): return bool(re.match(r'(Dominica|Feria|Sabbat|In Vigilia Nativ|In Vigilia Epiph|Sabbatum)',x.title)) 
def hymns(x):
    o=[]
    for h in HRS:
        for r in find(x,h,'Hymnus'): 
            t=T(r)[1:]; o.append((h,t))
    return o
