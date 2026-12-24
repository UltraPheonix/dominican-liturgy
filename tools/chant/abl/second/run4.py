import sys; sys.path.insert(0,'/tmp/qc/abl'); import run as RR; from run import *; from cbars import cmpb
"""the other pieces printed with notes in the book of 1927"""
F={}
for f in sorted(glob.glob('/tmp/wt-push2/gabc/*.gabc')):
    s=open(f,encoding='utf-8').read(); m=re.search(r'^book:(.*)$',s,re.M)
    if not m or 'Triduo ante Pascha (1927)' not in m[1] or 'op-abl' in f or 'set to the' in m[1] or 'tone and ending' in m[1]: continue
    t=m[1].split('Pascha (1927)')[-1]; n=re.search(r'pp?\. *(\d+)(?:-(\d+))?',t)
    if n: a=int(n[1]); z=int(n[2] or a); z=z if z>=a else int(str(a)[:len(str(a))-len(n[2])]+n[2]); F[f]=(a,z)
if __name__=='__main__':
    with Pool(4) as po: po.starmap(page,[(1,p) for p in sorted({q for a,z in F.values() for q in range(a,z+1)})])
    out=[]
    for f,(a,z) in F.items():
        RR.PG[f]=(a,z)
        try: g,r,o=one(f)
        except Exception as e: print(os.path.basename(f),'ERR',e); continue
        o=[x for x in o if not(x[0]=='page' and x[4]>=12)]; S=[s for p in range(a,z+1) for s in page(1,p)]
        try: d=cmpb(f,r,S)
        except Exception as e: d=[('ERR',str(e))]
        out.append((f,(a,z),{k:r[k] for k in ('T','G','D','R','q','b')},o,d)); print(os.path.basename(f)[:-5],(a,z),len(r['G']),'%.3f'%r['q'],len(o),'bars',len(d))
    pickle.dump(out,open('/tmp/qc/abl/c.pkl','wb'))
