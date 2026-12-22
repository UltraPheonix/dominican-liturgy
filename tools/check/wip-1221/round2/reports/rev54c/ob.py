from lib import *
import datetime
d=datetime.date(2026,12,31); seen=set()
rx=re.compile(r"(Nativit|Epiph[aá]n|Pasch|Pentec|Ascensi|Assumpti|[OÓ]mnium Sanct|sequ[eé]nti die|[aá]ltera die|post[eé]ra die|Domínica )")
while d<=datetime.date(2027,12,31):
    s=str(d); D=day(s); t='\n'.join(rows(D,'Matutinum'))
    if 'Hódie lætus' in t:
        o=[]
        for L in t.split('\n'):
            if 'Hódie lætus' in L or len(L)<150 or '<n>' in L or 'sancti Evang' in L: continue
            for m in rx.finditer(L): 
                a=L[max(0,m.start()-45):m.end()+22]
                o.append(a)
        if o: print(s[5:],D['t'][0][:28],'|',' // '.join(o[:4]))
    d+=datetime.timedelta(1)
