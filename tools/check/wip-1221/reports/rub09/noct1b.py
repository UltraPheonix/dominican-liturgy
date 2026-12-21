import json,re,datetime,unicodedata
from noct1 import J,kind
def na(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
A=json.load(open('facts.json'))
COM=['Beatus vir, qui in sapientia','Beatus vir, qui inventus','Fidelis sermo','De virginibus','A Mileto','Confitebor tibi Domine rex','Existimo quod non','Mulierem fortem']
OUT={}
for d in A:
    if d<'2026-11-01': continue
    M=A[d]['Matutinum'];t=A[d]['t']
    L=[na(l) for l in M.get('Lj') or []]
    c=next((k for k in COM if any(l.startswith(na(k)) for l in L)),None)
    empty=not any(len(l)>60 for l in L)
    md=d[5:]
    if 'translat' in t: k='TRANSL'
    else:
        ks=[kind(b['d']) for b in J.get(md,[]) if b['has2']]
        k='/'.join(ks) or '?'
    OUT[d]=(k,c,empty,t[:60])
if __name__=='__main__':
    for d,(k,c,e,t) in OUT.items():
        if (c or e) and ('SILENT' in k or 'SCRIPT' in k or k in('TRANSL','?')): print(d,'DLMMJVS'[(datetime.date.fromisoformat(d).weekday()+1)%7],k,'|',c or 'EMPTY','|',t)
