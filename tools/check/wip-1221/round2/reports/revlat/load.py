"""read fx/*.txt; expand the dates by program; report what does not match"""
import glob,re,sys,json
sys.path.insert(0,'/tmp/qc/out/revlat')
from ff import I
def load(files=None):
    out=[]
    for f in files or sorted(glob.glob('/tmp/qc/out/revlat/fx/*.txt')):
        of=hr=bk=None; d=pg=None
        for n,l in enumerate(open(f,encoding='utf-8'),1):
            l=l.rstrip('\n')
            if not l.strip(): continue
            if l.startswith('@'):
                a=[x.strip() for x in l[1:].split('|')]; of,hr=a[0].split()[:2]; bk=a[1]; continue
            if l.startswith('# '):
                a=[x.strip() for x in l[2:].split('|')]; d=a[0]; pg=a[1] if len(a)>1 else ''; h2=a[2] if len(a)>2 else hr; continue
            if l.startswith('%'): out.append(dict(f=f,n=n,office=of,d=d,hour=h2,book=bk,page=pg,comment=l[1:].strip())); continue
            if ' => ' not in l: print('BAD',f,n,l[:80]); continue
            old,new=l.split(' => ',1); note=''
            if ' | ' in new: new,note=new.split(' | ',1)
            old,new=old.replace('\\n','\n'),new.replace('\\n','\n')
            out.append(dict(f=f,n=n,office=of,d=d,hour=h2,book=bk,page=pg,old=old,new=new.strip() if new.strip() else '',note=note.strip()))
    return out
def occ(of,hr,old):
    return [(d,h,i,t.count(old)) for d,H in sorted(I[of].items()) for h,rows in H.items() if hr in(h,'*') for i,t in rows if old in t]
if __name__=='__main__':
    n=0
    for x in load(sys.argv[1:] or None):
        if 'old' not in x: continue
        o=occ(x['office'],x['hour'],x['old']); D=sorted({a[0] for a in o}); n+=1
        if x['d'] not in D: print('NOT FOUND',x['d'],x['old'][:90])
        elif any(a[3]>1 for a in o): print('TWICE',x['d'],x['old'][:60],[a for a in o if a[3]>1][:3])
        elif len(D)>1: print('dates',x['old'][:50],D)
    print(n)
