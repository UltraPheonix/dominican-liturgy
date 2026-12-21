# printed pieces of a feast must stand in the same Hour on the site
import pickle,re,sys
import pieces as P
from L import *
H0=[(r'I\. VESPER|j\. VESPER','V1'),(r'MATUTIN|NOCTURN','Matutinum'),(r'AD LAUDES|IN LAUDIBUS|^LAUDES','Laudes'),(r'PRETIOSA|AD PRIMAM','Prima'),(r'AD TERTIAM','Tertia'),(r'AD SEXTAM|SEXTAM ET NONAM','Sexta'),(r'AD NONAM','Nona'),(r'II\. VESPER|ij\. VESPER','Vespera'),(r'COMPLETOR','Completorium')]
skip=re.compile(r'^PER OCTAVAM|^INFRA OCT|DIE INFRA|IN OCTAVA')
def nn(s): return re.sub(r'[^a-z]','',na(s))
def run(i,d,verb=True):
    D=day(d); p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1)); PD=day(p) if p>='2026-11-01' else None
    T={h:nn(hour(D,h)) for h in HR}; T['V1']=nn(hour(PD,'Vespera')) if PD else ''
    cur=None; out=[]; stop=False
    for n,t in P.segs[i][2]:
        u=t.strip('# ')
        if skip.search(u) and i not in (14,29,30,33,116,126): stop=True
        if stop: continue
        if len(u)<60 and u.upper()[:12]==u[:12]:
            for r,h in H0:
                if re.search(r,u):
                    if h=='V1' and re.search('II[.]',u): continue
                    cur=h; break
            continue
        k=P.kind(t)
        if not cur or not k or 'pag.' in t[:140] and k!='TXT': continue
        if k=='VERS': continue
        pb=P.probe(t)
        if len(pb)<14: continue
        if re.match(r'Ad (Memoriam|Compl)',t): continue
        if not P.has(pb,T.get(cur,'')): out.append((cur,n,k,re.sub(r'\s+',' ',t)[:80]))
    return out
if __name__=='__main__':
    for i in sorted(P.K):
        ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
        ds=[d for d in ds if d>='2026-12-21'] or ds
        if i==84: ds=['2027-03-07']
        if not ds: continue
        o=run(i,ds[0])
        o=[x for x in o if not(x[2]=='TXT' and '*' in x[3])]
        if o:
            print('##',i,P.segs[i][0],ds[0],day(ds[0])['t'][0][:40])
            for x in o[:int(sys.argv[1])]: print('    ',*x)
