#!/usr/bin/env python3
"""Read-only toolbox for the checkers.
 q.py show RITE DATE HOUR[,HOUR] [la|en|both] [WIDTH]   the Office as on the site (RITE 1954|1909; Hours: Matutinum Laudes Prima Tertia Sexta Nona Vespera Completorium)
 q.py title RITE FROM TO                                  titles of the days
 q.py find 1924 REGEX [A B]                               search the book's machine text (pdf pages A-B); accents and case ignored
 q.py find 1909.1|1909.2 REGEX [A B]                      same, 1909 vol. 1 / vol. 2
 q.py page 1924|1909.1|1909.2 N                           machine text of pdf page N
 q.py img 1924|1909.1|1909.2 N OUT.png [x0 y0 x1 y1]      picture of pdf page N (optional crop, fractions 0-1): the authority; Read it
 q.py rub 1924|1909 REGEX                                 search the general rubrics of that edition only (never mix them)
 q.py ordo 1944|1913 MM-DD                                the printed Ordo's entry (1944 for the 1954 Office; 1913 for the 1909)
"""
import sys,json,re,glob,os,unicodedata,datetime
W='/tmp/wt-qc'
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def src(b): return '/home/claude/b1924/breviarium_1924/p%04d.json' if b=='1924' else '/tmp/w09/breviarium_1909_v%s/p%%04d.json'%b[-1]
def pg(b,n):
    p=src(b)%n
    return lj(p) if os.path.exists(p) else []
import sqlite3
DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True) if os.path.exists('/tmp/qc/t/cache.db') else None
class Com:
    def __init__(s,r): s.r=r
    def get(s,k,d=None):
        x=DB.execute('select t from c where r=? and i=?',(s.r,k)).fetchone(); return x[0] if x else d
def day(r,d):
    if DB: return json.load(open('%s/%s/%s.json'%(W+('/data/office1909' if r=='1909' else '/data/office'),d[:4],d[5:]))),Com(r)
    base=W+('/data/office1909' if r=='1909' else '/data/office'); C=json.load(open(base+'/common.json')); D=json.load(open('%s/%s/%s.json'%(base,d[:4],d[5:]))); return D,C
a=sys.argv[1:]
if not a: print(__doc__); sys.exit()
c=a[0]
if c=='show':
    D,C=day(a[1],a[2]); B=D.get('b') or {}; P=D.get('p') or {}; lang=a[4] if len(a)>4 else 'la'; w=int(a[5]) if len(a)>5 else 400
    print('TITLE',D.get('t'),'src',D.get('src'))
    g=lambda i:B.get(i) or P.get(i) or C.get(i) or '?%s'%i
    for h in a[3].split(','):
        print('######',h)
        for i,r in enumerate(D['h'].get(h,[])):
            if lang in('la','both'): print('[%d] '%i+'\n    '.join(x[:w] for x in g(r[0]).split('\n')))
            if lang in('en','both') and len(r)>1: print('[%d EN] '%i+'\n    '.join(x[:w] for x in g(r[1]).split('\n')))
elif c=='title':
    d=datetime.date.fromisoformat(a[2]); e=datetime.date.fromisoformat(a[3])
    if DB:
        for x,t in DB.execute('select d,t from t where r=? and d between ? and ? order by d',(a[1],a[2],a[3])): print(x,datetime.date.fromisoformat(x).strftime('%a'),t)
        sys.exit()
    while d<=e: print(d,d.strftime('%a'),' / '.join(day(a[1],str(d))[0].get('t') or [])[:200]); d+=datetime.timedelta(1)
elif c=='find':
    b=a[1]; rx=re.compile(na(a[2])); A=int(a[3]) if len(a)>3 else 1; Z=int(a[4]) if len(a)>4 else 2200; k=0
    if DB:
        for n,t in DB.execute('select p,t from n where b=? and p between ? and ? order by p',(b,A,Z)):
            for m in rx.finditer(t):
                print('pdf',n,'…'+t[max(0,m.start()-60):m.end()+110]); k+=1
                if k>=40: print('(40 shown)'); sys.exit()
        sys.exit()
    for n in range(A,Z+1):
        t=na(' '.join(re.sub(r'-\n','',x.get('text') or '').replace('\n',' ') for x in pg(b,n)))
        for m in rx.finditer(t):
            print('pdf',n,'…'+t[max(0,m.start()-60):m.end()+110]); k+=1
            if k>=40: print('(40 shown)'); sys.exit()
elif c=='page':
    for x in pg(a[1],int(a[2])): print('[%s] %s'%(x.get('category'),x.get('text')))
elif c=='img':
    import pymupdf
    b,n,out=a[1],int(a[2]),a[3]
    if b=='1924':
        R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
        i=next(i for i,(x,y) in enumerate(R) if x<=n<=y); f='/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1); n0=n-R[i][0]
    else:
        f=glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%('prior' if b[-1]=='1' else 'posterior'))[0]; n0=n-1
    p=pymupdf.open(f)[n0]; r=p.rect; clip=None
    if len(a)>7: x=[float(v) for v in a[4:8]]; clip=pymupdf.Rect(r.x0+x[0]*r.width,r.y0+x[1]*r.height,r.x0+x[2]*r.width,r.y0+x[3]*r.height)
    px=p.get_pixmap(dpi=150 if not clip else 220,clip=clip); px.save(out); print(out,px.width,px.height)
elif c=='rub':
    ed=a[1] if a[1] in('1924','1909') and len(a)>2 else None; rx=re.compile(na(a[2] if ed else a[1]))
    for f in [W+'/tools/office/rubrics/rubricae_generales_1924.md']+sorted(glob.glob(W+'/tools/office/rubrics/text/1909-*.txt')):
        if ed and ('1909-' in f)!=(ed=='1909'): continue
        for i,l in enumerate(open(f)):
            if rx.search(na(l)): print(os.path.basename(f),i+1,l.strip()[:700])
elif c=='ordo':
    if a[1]=='1944':
        O={o['date'][5:]:o for o in json.load(open(W+'/tools/ordo44/ordo1944b.json'))}; o=O.get(a[2]); print(o and (o.get('text') or json.dumps(o,ensure_ascii=False))[:2500])
    else:
        J=json.load(open('/home/claude/labels/labels_ordo_1913/%s.json'%a[2])); print('\n'.join(str(b[2]) if isinstance(b,list) else str(b) for b in J['blocks'])[:2500])
