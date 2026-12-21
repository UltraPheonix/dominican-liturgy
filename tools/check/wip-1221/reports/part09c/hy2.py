from L import *; from C import hymn; from M import table
COM=('iste confessor','deus tuorum','virginis proles','sanctorum meritis','huius obtentu','iesu redemptor','iesu corona','martyr dei','aeterna christi','pia mater')
f=lambda d,h:na((hymn(day(d),h) or ['-'])[0])[:32]
c=lambda x:any(x.startswith(k) for k in COM)
for d in dates('2026-12-21','2027-12-31'):
    D=day(d); t=(D.get('t') or [''])[0]
    p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1))
    v2=f(d,'Vespera'); can=next((k for k in table(D,'Vespera') if k['h'].startswith('Canticum')),{}); 
    m,l,v1=f(d,'Matutinum'),f(d,'Laudes'),f(p,'Vespera')
    prop=[not c(x) and x!='-' for x in (v1,m,l)]
    if 'Totum' in t and c(v2): print(d,t[:46],'| Iv',v1[:22],'| M',m[:22],'| L',l[:22],'| IIv',v2[:22],'| Magn',(can.get('ant') or '')[:44])
