import sys,re
exec(open('tests.py').read().split("R=collections")[0])
W={'1954':{'Matutinum':'2027-04-29','Laudes':'2027-01-03','Vespera':'2026-12-26 2026-12-29 2027-01-14 2027-01-15 2027-01-21 2027-04-08 2027-04-09 2027-04-22 2027-08-09 2027-08-10 2027-10-13 2027-11-22 2027-12-26 2027-12-29'},
'1909':{'Matutinum':'2027-04-09 2027-04-10 2027-04-15 2027-04-21 2027-04-29','Laudes':'2027-01-15 2027-04-03','Vespera':'2026-11-12 2026-11-18 2026-12-26 2026-12-29 2027-01-02 2027-01-21 2027-01-31 2027-04-09 2027-04-15 2027-04-21 2027-05-11 2027-05-12 2027-06-15 2027-08-09 2027-08-10 2027-08-13 2027-09-11 2027-11-12 2027-11-18 2027-12-26 2027-12-29'}}
for rite in W:
    for d,H in days(rite):
        for h,s in W[rite].items():
            if d in s.split():
                cells=H[h]; out=[]
                for i in sorted(cells):
                    L=[x for f,x in cells[i]]
                    if h!='Matutinum' and any('Canticum' in x for x in L[:1]): break
                    vs=[re.sub(r'\s+',' ',x)[:55] for x in L if re.match(r'℣\.',x)]
                    if vs: out.append((i,L[0][:25],vs[-1]))
                print(rite,d,h[:4],out[-1] if h!='Matutinum' else out[2:5])
