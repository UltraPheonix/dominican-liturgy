"""Shared reader: turns every day of data/office1909 into plain rows (Latin only, flags split off)."""
import json,re,datetime,unicodedata,sys
B='/tmp/wt-qc/data/office1909'
C=json.load(open(B+'/common.json'))
H=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium']
def days(a='2026-11-01',z='2027-12-31'):
    d=datetime.date.fromisoformat(a);e=datetime.date.fromisoformat(z)
    while d<=e:
        yield str(d);d+=datetime.timedelta(1)
def load(d): return json.load(open('%s/%s/%s.json'%(B,d[:4],d[5:])))
def txt(D,i):
    b=D.get('b') or {};p=D.get('p') or {}
    return b.get(i) or p.get(i) or C.get(i) or '?%s'%i
FL=re.compile(r'^⟦([a-z]+)⟧')
def lines(t):
    out=[]
    for l in t.split('\n'):
        m=FL.match(l);f=''
        if m: f=m.group(1);l=l[m.end():]
        out.append((f,l))
    return out
def rows(D,h): return [lines(txt(D,r[0])) for r in D['h'].get(h,[])]
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
def head(row):
    for f,l in row:
        m=re.match(r'<h>(.*?)</h>',l)
        if m:return m.group(1)
    return None
def title(D): return ' / '.join(D.get('t') or [])
def wd(d): return datetime.date.fromisoformat(d).weekday() # 0=Mon 6=Sun
