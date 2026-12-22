import sqlite3,re,unicodedata,json,sys,s,datetime,collections,difflib
def na(t):
    t=t.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('&','et')
    t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)).lower().replace('j','i').replace('v','u')
    t=re.sub(r'-\s+','',t)
    return re.sub(r'[^a-z]+','',t)
DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True)
TX={};OFF={}
for b in('1909.1','1909.2'):
    cur='';off=[]
    for p,t in DB.execute('select p,t from n where b=? order by p',(b,)):
        off.append((len(cur),p)); cur+=na(t)
    TX[b]=cur;OFF[b]=off
import bisect
def page(b,i): 
    o=OFF[b]; return o[bisect.bisect_right(o,(i,99999))-1][1]
def find(x,near=None):
    n=na(x)
    if len(n)<6: return None
    r=[]
    for b in TX:
        i=TX[b].find(n)
        while i>=0 and len(r)<30: r.append((b[-1],page(b,i))); i=TX[b].find(n,i+1)
    return r
def clean(l):
    l=re.sub(r'^⟦\w+⟧','',l); l=re.sub(r'<r>.*?</r>','',l) if re.match(r'^<r>(Ant|℣|℟|℟\.br|Benedictio)\.</r>',l) else l
    return re.sub(r'<[^>]+>',' ',l).strip()
