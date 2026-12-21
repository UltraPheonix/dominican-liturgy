"""stream both Offices; note lines with number, text line access"""
import sys,json,re,glob,os,sqlite3,datetime
W='/tmp/wt-qc'
DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True)
HH='Matutinum Laudes Prima Tertia Sexta Nona Vespera Completorium'.split()
def com(k):
    x=DB.execute('select t from c where r=? and i=?',('1909',k)).fetchone(); return x[0] if x else None
def day(r,d):
    D=json.load(open('%s/%s/%s.json'%(W+('/data/office1909' if r=='1909' else '/data/office'),d[:4],d[5:])));B=D.get('b') or {};P=D.get('p') or {}
    H={}
    for h,rows in D['h'].items():
        H[h]=[(B.get(x[0]) or P.get(x[0]) or com(x[0]) or '?').split('\n') for x in rows]
    return D,H
def dates(a='2026-11-01',b='2027-12-31'):
    d=datetime.date.fromisoformat(a);e=datetime.date.fromisoformat(b)
    while d<=e: yield str(d); d+=datetime.timedelta(1)
def plain(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>|⟦\w*⟧','',s)).strip()
NOTE=re.compile(r'⟨(\w+)⟩')
def easter(y):
    a,b,c=y%19,y//100,y%100;d,e=divmod(b,4);g=(8*b+13)//25;h=(19*a+b-d-g+15)%30;i,k=divmod(c,4);l=(32+2*e+2*i-h-k)%7
    m=(a+11*h+22*l)//451;mo,da=divmod(h+l-7*m+114,31);return datetime.date(y,mo,da+1)
