from g import *
R2=('1954','1909')
print('--- Mercatus es (n.1392/770): days with hymn Christe qui lux at Compline and any kneel note')
for r in R2:
    ok=[];no=[]
    for d in dates():
        L=[x for i,hd,x in lines(r,d,'Completorium')]
        if any('mercatus es' in na(plain(x)) for x in L):
            (ok if any(NOTE.search(x) and 'genua flect' in x and 'mercátus' in x for x in L) else no).append(d)
    print(r,'with',len(ok),'without',len(no),no[:3],no[-3:])
print('--- other hours with mercatus / effusi sanguinis')
for r in R2:
    c={}
    for d in dates():
        for h in HH:
            for i,hd,x in lines(r,d,h):
                if 'mercatus es' in na(plain(x)) and not NOTE.search(x): c.setdefault((h,hd),[]).append(d)
    for k in c: print(r,k,len(c[k]),c[k][0],c[k][-1])
