#!/usr/bin/env python3
"""flats_cadence.py [--write]: the Passions (gabc/op-passio*.gabc). Joseph, 27 Nov 2026: B flat in every final and in the cadence before
Christ, natural in the mediation. tones.js writes the flat once, before the first B of the cadence; exsurge (Roman) forgets it at the next
word. Here every B from the sign to the next bar of the phrase (; : ::) is flat, a B after that bar natural, and the file says so (FLATS.md).
In the voice of Christ every B is flat (the book has the flat at the clef, Processionarium 1913, p. 437): so the Latin and,
since 27 Dec 2026, the English have the clef cb3 (cb2 where it is c2), and no sign is written before their notes."""
import re,glob,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from flats_write import parse,states,fix,bposition
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gabc/')
def want(body):
    T,_=parse(body); cl=None; st='y'; out=[]; christ=False
    for t,b in T:
        if '✠' in t: christ=True
        elif '<sc>' in t: christ=False
        m=re.match(r'^\s*([cf]b?\d)\s*$',b)
        if m: cl=m[1]; st='y'; continue
        for m in re.finditer(r'([a-m])([xy])|([:;])|([a-mA-M])(?![xy#0-9])',b):
            if m[1]:
                if (ord(m[1])-97-3-bposition(cl))%7==0: st=m[2]
            elif m[3]: st='y'
            elif (ord(m[4].lower())-97-3-bposition(cl))%7==0: out.append(None if christ and 'b' in cl else 'x' if christ else st)      # (the flat at the clef: nothing to add. Till 27 Dec 2026 a natural was written at "de-relinquísti")
    return out
n=k=0
for f in sorted(glob.glob(R+'op-passio*.gabc')):
    s=open(f,encoding='utf-8').read(); h,sep,b=s.partition('%%') if '%%' in s else ('','',s); w=want(b); a=[x[2] for x in states(b)]; assert len(a)==len(w),f
    c=sum(x!=y for x,y in zip(a,w) if y); nb=fix(b,w)
    if nb!=b:
        n+=1; k+=c
        if '--write' in sys.argv: open(f,'w',encoding='utf-8').write(h+sep+nb)
print(n,'files,',k,'notes that sounded natural and are flat')
