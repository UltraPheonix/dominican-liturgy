"""fx/*.txt -> la_fixes.json (dates and src by program)"""
import json,re,sys,datetime,sqlite3
from load import load,occ
from rows import R
from sf import src
na=lambda s:re.sub(r'\W+',' ',s).strip()
def base(x):
    o=occ(x['office'],x['hour'],x['old']); D=sorted({a[0] for a in o})
    if 'Martyrologium' in x['book'] and 'Constit' not in x['book']: D=[d for d in D if d[5:]==x['d'][5:]]
    return D
def origin(x):
    r=[]
    for w,n,of,d,h,s,b,p in R:
        if of!=x['office'] or d not in x['dates']: continue
        S=na(s); O=na(x['old']); W=O.split()
        ov=[v for v in re.findall(r'\w{4,}',S) if v in W] if len(W)<30 else ['x']
        segs=[na(z) for z in re.split(r'\.\.\.|;',s) if len(na(z))>3]
        if O in S or any(z in O for z in segs) or len(ov)>=2: r.append('%s line %d'%(w,n))
    return r
out=[]
for x in load():
    if 'old' not in x: continue
    x['dates']=base(x); rec=dict(office=x['office'],dates=x['dates'],hour=x['hour'],old=x['old'],new=x['new'],book=x['book'],page=x['page'],seen=True)
    nt=x['note']; fl=re.match(r'^\{(.*?)\}\s*',nt); f=fl.group(1).split(',') if fl else []; nt=nt[fl.end():] if fl else nt
    if 'unseen' in f: rec['seen']=False
    if 'hold' in f: rec['apply']=False
    rec['origin']=origin(x) or ['revlat (not in the makers\' lists)']
    rec['verdict']=next((z[2:] for z in f if z.startswith('v:')),'right correction')
    rec['note']=nt; s=[]
    mk=None
    if '1890' in x['book'] and 'Constit' not in x['book']:
        e=datetime.date.fromisoformat(x['d'])+datetime.timedelta(1); mk=e.strftime('%m-%d')
    probe=x['old'] if len(x['old'])<300 else x['old'][:200]
    probe=probe.replace('<c>','').replace('</c>','')
    for q in (probe,):
        for a,b in src(q,12):
            if mk and 'mart1890' in a and mk not in b: continue
            s.append(a+' '+b)
    rec['src']=s; out.append(rec)
key=lambda r:(min([d for d in r['dates'] if d>='2026-12-22'] or ['9']),r['office'],r['hour'])
out.sort(key=key); json.dump(out,open('la_fixes.json','w'),ensure_ascii=False,indent=1)
print(len(out),sum(not r['src'] for r in out),'without src'); 
for r in out:
    if not r['src']: print('  no src',r['dates'][:2],r['hour'],r['old'][:70])
