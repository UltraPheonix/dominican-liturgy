import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
from pr import rng
T=collections.OrderedDict()
for d in days('2027-02-01','2027-06-10'):
    D=load(d)
    for h in H:
        for r in D['h'].get(h,[]):
            for f,l in lines(txt(D,r[0])):
                if f and 'c' in f: continue
                s=st(l)
                m=None
                if s.startswith('Ant. Salve Reg'): m='Salve'
                elif s.startswith('Ant. Pie Pater'): m='Pie Pater'
                elif s.startswith('℣. Post partum') : m='V Post partum'
                elif s.startswith('℣. Ora pro nobis beáte Pater Dom') and h!='Vespera': m='V Ora pro'
                elif s.startswith('℣. Fiat pax'): m='V Fiat'
                elif s.startswith('℣. Dignáre me'): m='V Dignare'
                if m: T.setdefault((h[:4] if h=='Completorium' else 'Hours',m,'ALL' if re.search('allel[uú][ij]a',s[-14:],re.I) else 'no'),set()).add(d)
for k,v in T.items(): print(k,len(v),rng(v)[:200])
