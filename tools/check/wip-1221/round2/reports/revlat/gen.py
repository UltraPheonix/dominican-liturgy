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
    if 'misprint' in f: rec['misprint']=True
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
    if not s:
        P='tools/b09/fix/tempora_pasch.json /days/pent56/none/resp/0'; M='tools/b09/fix/s_machine09.json '
        MAN={'ad beneM':'only in the data of this day: portion 6 of tools/b09/fix/constitutions1890.json is clean','dicétes':'tools/b09/read09/pretiosa1909.json /65/g/2','<r>Psa1m':M+'/Festum SS. Cordis Jesu/non/cap/0','<r>Ecc1i. 39':M+'/Festivitas SS. Rosarii B. Mariæ Virg./laud.cap/0, tert/cap/0, sext/cap/0','<r>Ecc1i. 24':M+'/Festivitas SS. Rosarii B. Mariæ Virg./non/cap/0','<r>?':M+'/Festivitas SS. Rosarii B. Mariæ Virg. (chapter of Vespers)'}
        s=[v for k,v in MAN.items() if x['old'].startswith(k)]
        if not s and 'firmát sunt' in x['old']: s=[P]
        if not s and 'virginitáti sancta' in x['old']: s=[M+'/Festivitas SS. Rosarii B. Mariæ Virg./v1.magn']
        if not s and x['office']=='1954': s=['tools/office/fix24.py, list FIX (a new pair; the reading of the page itself is outside the repository)']
    rec['src']=s; out.append(rec)
key=lambda r:(min([d for d in r['dates'] if d>='2026-12-22'] or ['9']),r['office'],r['hour'])
out.sort(key=key); json.dump(out,open('la_fixes.json','w'),ensure_ascii=False,indent=1)
near=lambda r:min([d for d in r['dates'] if d>='2026-12-22'] or ['2028'])
a=[r for r in out if near(r)<='2027-03-31']; b=[r for r in out if near(r)>'2027-03-31']
json.dump(a,open('la_fixes_1.json','w'),ensure_ascii=False,indent=1); json.dump(b,open('la_fixes_2.json','w'),ensure_ascii=False,indent=1); print('portion 1:',len(a),'portion 2:',len(b))
print(len(out),sum(not r['src'] for r in out),'without src'); 
for r in out:
    if not r['src']: print('  no src',r['dates'][:2],r['hour'],r['old'][:70])
