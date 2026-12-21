import json,os,re,datetime as D,unicodedata
W='/tmp/wt-qc/data/office/'
HRS=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium']
COMMON=json.load(open(W+'common.json'))
def na(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('æ','ae').replace('Æ','Ae').replace('œ','oe').replace('Œ','Oe').replace('j','i').replace('J','I')
def nk(s):
    s=re.sub(r'<br>|<[^>]*>',' ',s); return re.sub(r'[^a-z]+',' ',na(s).lower()).strip()
def dates():
    d=D.date(2026,11,1)
    while d<=D.date(2027,12,31):
        yield d; d+=D.timedelta(1)
def raw(d): return json.load(open(W+d.strftime('%Y/%m-%d.json')))
FL=re.compile(r'^⟦([a-z]*)⟧')
class Day: pass
_c={}
def day(d):
    if d in _c: return _c[d]
    j=raw(d); x=Day(); x.d=d; x.t=j['t']; x.title,_,x.rank=j['t'][0].partition(' ~ '); x.src=j.get('src'); x.h={}; x.tv=j.get('tv')
    x.fin=j.get('fin')
    for h in HRS:
        rows=[]
        for la,en in j['h'].get(h,[]):
            t=j['b'].get(la) or COMMON.get(la) or (COMMON.get('b') or {}).get(la)
            rows.append(t if isinstance(t,str) else str(t))
        x.h[h]=rows
    _c[d]=x; return x
def lines(row):
    out=[]
    for l in row.split('\n'):
        m=FL.match(l); f=m.group(1) if m else ''
        out.append((f,l[m.end():] if m else l))
    return out
def blocks(x,h):
    """list of (heading, [(flag,text)])  a new block at each <h>"""
    b=[]; cur=('',[])
    for r in x.h[h]:
        for f,l in lines(r):
            m=re.match(r'<h>(.*?)</h>',l)
            if m:
                if cur[1] or cur[0]: b.append(cur)
                cur=(m.group(1),[])
                rest=l[m.end():]
                if rest.strip(): cur[1].append((f,rest))
            else: cur[1].append((f,l))
    b.append(cur); return b
def txt(x,h,rub=False):
    o=[]
    for r in x.h[h]:
        for f,l in lines(r):
            if not rub and l.startswith('<n>'): continue
            o.append(l)
    return '\n'.join(o)
