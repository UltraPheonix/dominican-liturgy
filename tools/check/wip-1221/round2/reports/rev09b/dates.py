import re,glob,os,sys
from s import Day
Q={'gav':'Viso Dómino','inv':r'And when He is come, He will guide you','crea':'He is our Creator','31':'31 They that','pers':'And life everlasting upon all','acc':'hath strengthened her arm(, alleluia)?\\.$','joseph':'List to our|Christendom','deitas':'Te summa Déitas','quaes':'Only sin can this destroy','glor':'Father, unto thee we raise','jul':'Hail, alleluia'}
R={k:{} for k in Q}
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]; D=Day('new','2027-'+d)
    for h,rows in D.D['h'].items():
        for r in rows:
            t=D.g(r[0])+'\n'+(D.g(r[1]) if len(r)>1 and r[1] else '')
            for k,q in Q.items():
                if k=='gav' and 'Because it is towards' not in t: continue
                if re.search(q,t,re.M): R[k].setdefault(h[:4],[]).append(d)
for k,v in R.items():
    print(k); 
    for h,l in v.items(): print('  ',h,len(l),' '.join(sorted(set(l)))[:330])
