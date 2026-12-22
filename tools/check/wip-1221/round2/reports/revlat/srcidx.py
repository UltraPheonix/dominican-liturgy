"""strings of the builders' sources -> w/src.db (file, path, text)"""
import json,os,sqlite3,glob
R='/tmp/wt-push2/'; db='/tmp/qc/out/revlat/w/src.db'
if os.path.exists(db): os.remove(db)
c=sqlite3.connect(db); c.execute('create table s(f text,k text,t text)')
SKIP=('/dry/','en_todo','xcheck','en24.json','ocr_json/perfect','/orig/')
fs=[]
for b in ('tools/b09','tools/office','tools/b24'):
    for d,_,F in os.walk(R+b):
        for f in F:
            p=os.path.join(d,f)
            if any(s in p for s in SKIP) or '__pycache__' in p: continue
            if f.endswith(('.json','.py','.tsv','.txt','.js')): fs.append(p)
def walk(x,k=''):
    if isinstance(x,str): yield k,x
    elif isinstance(x,dict):
        for a,b in x.items():
            if isinstance(a,str) and len(a)>25: yield k+'/(key)',a
            yield from walk(b,k+'/'+str(a)[:40])
    elif isinstance(x,list):
        for i,b in enumerate(x): yield from walk(b,k+'/%d'%i)
n=0
for p in fs:
    r=p[len(R):]
    try: raw=open(p,encoding='utf-8').read()
    except Exception as e: print('no',r,e); continue
    if p.endswith('.json'):
        try: J=json.loads(raw)
        except Exception as e: c.execute('insert into s values(?,?,?)',(r,'(raw)',raw)); continue
        rows=[(r,k,t) for k,t in walk(J) if len(t)>5]
        c.executemany('insert into s values(?,?,?)',rows); n+=len(rows); del J
    else: c.executemany('insert into s values(?,?,?)',[(r,'line %d'%(i+1),l) for i,l in enumerate(raw.split('\n')) if len(l)>5])
c.commit(); print(n,c.execute('select count(*) from s').fetchone())
