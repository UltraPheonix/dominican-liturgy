import sys,json,re
import asm
from ven_run import L
t=asm.VEN.split('\n'); v=[x.strip() for x in t if x.strip()]; print(len(v),[x[:12] for x in v])
F='Christus natus est nobis: Veníte, adorémus.'; H='Veníte, adorémus.'
R=[F,F,H,F,H,F,H]
T=F
for x,r in zip(v,[F,H,F,H,F,H+' '+F]): T+=' '+x+' '+r
o,c,m=asm.run(L((13,1,0),(15,0,8)),T); print(c,m)
json.dump(o,open('V_IVB.json','w'),ensure_ascii=False,default=str)
for x in o: print(x['at'],x.get('clef'),x.get('cost'),x.get('warn'),x.get('g',x.get('err')))
