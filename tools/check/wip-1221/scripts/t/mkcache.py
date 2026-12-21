import sqlite3,json,glob,os,re,sys
src=open('/tmp/qc/t/q_backup.py').read().split("a=sys.argv[1:]")[0]; exec(src)
p='/tmp/qc/t/cache.tmp'
if os.path.exists(p): os.remove(p)
c=sqlite3.connect(p); c.execute('create table c(r text,i text,t text,primary key(r,i)) without rowid'); c.execute('create table t(r text,d text,t text,primary key(r,d)) without rowid'); c.execute('create table n(b text,p int,t text,primary key(b,p)) without rowid')
for r,b in (('1954','office'),('1909','office1909')):
    C=json.load(open(W+'/data/%s/common.json'%b)); C=C.get('b',C) if isinstance(C.get('b'),dict) else C
    c.executemany('insert or ignore into c values(?,?,?)',((r,k,v) for k,v in C.items() if isinstance(v,str)))
    for f in sorted(glob.glob(W+'/data/%s/20*/*.json'%b)):
        D=json.load(open(f)); c.execute('insert into t values(?,?,?)',(r,f[-15:-5].replace('/','-'),' / '.join(D.get('t') or [])[:200]))
for b in ('1924','1909.1','1909.2'):
    for n in range(1,2201):
        L=pg(b,n)
        if L: c.execute('insert into n values(?,?,?)',(b,n,na(' '.join(re.sub(r'-\n','',x.get('text') or '').replace('\n',' ') for x in L))))
c.commit(); print([c.execute('select count(*) from '+x).fetchone()[0] for x in 'ctn']); c.close(); os.replace(p,'/tmp/qc/t/cache.db')
