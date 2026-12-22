import json,os,sqlite3,datetime,re
def loader(base):
    C=None
    if False:
        DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True)
        def com(i):
            r=DB.execute("select t from c where r='1909' and i=?",(i,)).fetchone(); return r[0] if r else None
    else:
        C=json.load(open(base+'/common.json')); com=C.get
    def day(d):
        D=json.load(open('%s/%s/%s.json'%(base,d[:4],d[5:]))); b=D.get('b') or {}; p=D.get('p') or {}
        def g(i):
            x=b.get(i)
            if x is None: x=p.get(i)
            if x is None: x=com(i)
            return x if x is not None else '?'+i
        return D['t'],{h:[g(r[0]) for r in v] for h,v in D['h'].items()}
    return day
def days(a='2026-11-01',b='2027-12-31'):
    d=datetime.date.fromisoformat(a); e=datetime.date.fromisoformat(b)
    while d<=e:
        yield str(d); d+=datetime.timedelta(1)
