# loader: days of the 1909 Office as plain text
import json,datetime,re,unicodedata
W='/tmp/wt-qc/data/office1909'
C=json.load(open(W+'/common.json'))
HR=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium']
def day(d): return json.load(open('%s/%s/%s.json'%(W,d[:4],d[5:])))
def txt(D,i): 
    B=D.get('b') or {}; P=D.get('p') or {}
    return B.get(i) or P.get(i) or C.get(i) or '?%s'%i
def hour(D,h,en=False): return '\n'.join(txt(D,r[1 if en else 0]) for r in D['h'].get(h,[]) if len(r)>(1 if en else 0))
def dates(a='2026-11-01',b='2027-12-31'):
    x=datetime.date.fromisoformat(a); e=datetime.date.fromisoformat(b)
    while x<=e: yield str(x); x+=datetime.timedelta(1)
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.sub(r'\s+',' ',re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩',' ',s))
def wd(d): return datetime.date.fromisoformat(d).weekday() # 0 Mon
def rank(D): return (D.get('t') or [''])[-1]
