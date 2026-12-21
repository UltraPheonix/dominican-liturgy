from facts import *
# 144 octave of Corpus Christi hours identical to feast
def hsig(d,h): 
    D=load(d); return [[l for f,l in L if '⟨' not in l] for L in rws(D,h)]
F={h:hsig('2027-05-27',h) for h in 'PTSNC'}
for d in days('2027-05-28','2027-06-03'):
    for h in 'TSNC':
        G=hsig(d,h)
        if G!=F[h]:
            a=[x for r in F[h] for x in r]; b=[x for r in G for x in r]
            print(d,h,'diff',[x[:80] for x in b if x not in a][:4],'missing',[x[:80] for x in a if x not in b][:4])
# 188 / 212
def first_ants(D,h):
    o=[]
    for L in rws(D,h):
        if (head(L) or '').startswith(('Memoria','Canticum','Commem')): break
        for f,l in L:
            if l.startswith('<r>Ant'): 
                t=strip(l)[5:]
                if t not in o: o.append(t)
    return o
k=lambda s:na(re.sub(r'\W+',' ',s)).strip()[:40]
bad=0
for d in days('2027-04-17','2027-11-30'):
    D=load(d); L_=first_ants(D,'L'); V_=first_ants(D,'V'); H_={h:first_ants(D,h) for h in 'PTSN'}
    t=title(D)
    msg=[]
    if len(L_)==5:
        for h,i in zip('PTSN',(0,1,2,4)):
            if not H_[h] or k(H_[h][0])!=k(L_[i]): msg.append('%s: %s <> L%d %s'%(h,(H_[h] or ['-'])[0][:40],i+1,L_[i][:40]))
    else: msg.append('Lauds ants %d'%len(L_))
    v=V_[0] if V_ else '-'
    if L_ and k(v)!=k(L_[0]): msg.append('V: '+v[:45])
    if msg: print(d,t[:45],'|',' ; '.join(msg)[:260])
