from facts import *
P=[x for x in [('2027-04-20','2027-04-27'),('2027-04-30','2027-05-07'),('2027-06-24','2027-07-01'),('2027-06-29','2027-07-06'),('2027-06-29','2027-07-04'),('2027-08-04','2027-08-11'),('2027-08-15','2027-08-22'),('2027-08-28','2027-09-04'),('2027-10-04','2027-10-11'),('2027-11-01','2027-11-08'),('2026-11-01','2026-11-08')] if len(sys.argv)<2 or x[1] in sys.argv[1:]]
def sig(D,h):
    o=[]
    for L in rws(D,h):
        hd=head(L) or ''
        if hd.startswith(('Memoria','Incipit','Conclus','Martyr','Commem','Ad Pret','Confit')): continue
        if h=='P' and hd=='Lectio': continue
        for f,l in L:
            if '<n>' in l or '⟨' in l or l.startswith('§'): continue
            s=re.sub(r'\s+',' ',strip(l.replace('<br>',' ')))
            if s: o.append(s)
    return o
k=lambda s:na(re.sub(r'\W+',' ',s)).strip()
for a,b in P:
    A,B_=load(a),load(b); print('=====',a,title(A)[:40],'->',b,title(B_)[:40])
    for h in 'MLPTSNV':
        x,y=sig(A,h),sig(B_,h); kx={k(z)[:60] for z in x}; ky={k(z)[:60] for z in y}
        dy=[z[:62] for z in y if k(z)[:60] not in kx]; dx=[z[:62] for z in x if k(z)[:60] not in ky]
        if h=='M': dy=[z for z in dy if z.startswith(('Ant','℟','℣'))][:8]; dx=[z for z in dx if z.startswith(('Ant','℟','℣'))][:8]
        if dy or dx: print(' ',h,'only octave day:',dy[:7],'\n     only feast:',dx[:7])
