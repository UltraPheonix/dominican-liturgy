# s.py new|live DATE HOUR[,HOUR] [la|en|both] [WIDTH] : show a day of the delivery D2p1 or of origin/main
import sys,json,os,re,subprocess,sqlite3
W='/tmp/wt-push2'
P='/tmp/claude-0/s/397270239298/scratchpad/live09'
def com():
    p=P+'/common.db'
    if not os.path.exists(p):
        os.makedirs(P,exist_ok=True)
        C=json.loads(subprocess.check_output(['git','-C',W,'show','origin/main:data/office1909/common.json']))
        d=sqlite3.connect(p); d.execute('create table c(i text primary key,t text)'); d.executemany('insert into c values(?,?)',[(k,v if isinstance(v,str) else json.dumps(v)) for k,v in C.items()]); d.commit(); d.close()
    return sqlite3.connect(p)
DB=com()
class Day:
    def __init__(s,w,d):
        if w=='new': s.D=json.load(open('/tmp/qc/out/r09a/D2p1b/data/office1909/%s/%s.json'%(d[:4],d[5:])))
        else:
            q=P+'/%s.json'%d
            if not os.path.exists(q):
                open(q,'wb').write(subprocess.check_output(['git','-C',W,'show','origin/main:data/office1909/%s/%s.json'%(d[:4],d[5:])]))
            s.D=json.load(open(q))
    def g(s,i):
        x=(s.D.get('b') or {}).get(i)
        if x is None: x=(s.D.get('p') or {}).get(i)
        if x is None:
            r=DB.execute('select t from c where i=?',(i,)).fetchone(); x=r[0] if r else '?'+str(i)
        return x
if __name__=='__main__':
    a=sys.argv[1:]; D=Day(a[0],a[1]); lang=a[3] if len(a)>3 else 'la'; w=int(a[4]) if len(a)>4 else 400
    print('TITLE',D.D.get('t'))
    for h in a[2].split(','):
        print('######',h)
        for i,r in enumerate(D.D['h'].get(h,[])):
            if lang in('la','both'): print('[%d] '%i+'\n    '.join(x[:w] for x in D.g(r[0]).split('\n')))
            if lang in('en','both') and len(r)>1 and r[1]: print('[%d EN] '%i+'\n    '.join(x[:w] for x in D.g(r[1]).split('\n')))
