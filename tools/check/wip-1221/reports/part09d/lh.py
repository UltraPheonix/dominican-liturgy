from facts import *
import glob
from mont import lj as LJ
cal=[l.rstrip('\n').split('|') for l in open('/tmp/wt-qc/tools/b09/calendar1909.txt') if re.match(r'\d\d-\d\d\|',l)]
T={}
for d in days('2027-01-01','2027-12-31'):
    T[d]=title(load(d))
k=lambda s:na(re.sub(r'[^\w ]+',' ',re.sub(r'\(.*?\)','',s))).split('~')[0]
k2=lambda s:' '.join(na(re.sub(r'[^\w ]+',' ',s)).split())
day9={}
for md,t,r in cal:
    if r in('Memoria',''): continue
    for d,tt in T.items():
        if k2(re.sub(r'\(.*?\)','',tt).split('~')[0])==k2(t): day9.setdefault(md,[]).append(d)
MO=dict(JANUARII=1,FEBRUARII=2,MARTII=3,APRILIS=4,MAII=5,JUNII=6,JULII=7,AUGUSTI=8,SEPTEMBRIS=9,SEPTEMBERIS=9,OCTOBRIS=10,NOVEMBRIS=11,NOVEMBERIS=11,DECEMBRIS=12,NOV=11,AUG=8,SEPT=9)
def rom(s):
    s=s.upper();v=dict(I=1,V=5,X=10,L=50);t=0
    for i,c in enumerate(s): t+= -v[c] if i+1<len(s) and v[s[i+1]]>v[c] else v[c]
    return t
cur=None; out=[]; seen=0
def lect(d,n):
    D=load(d)
    for L in rws(D,'M'):
        if head(L)=='Lectio '+n: return k2(' '.join(strip(l) for f,l in L if '<n>' not in l and 'Jube' not in l and 'Benedictio' not in l and l!='<r>℟.</r> Amen.'))
    return ''
for n in range(478,1112):
    for x in LJ('/tmp/w09/breviarium_1909_v2/p%04d.json'%n):
        t=re.sub(r'-\s*\n\s*','',x.get('text') or ''); t=re.sub(r'\s+',' ',t)
        m=re.match(r'[#\s]*(EADEM )?DIE ([IVXLC]+)\.? ([A-Z]+)',t)
        if m and x.get('category')!='Page-header' and m.group(3) in MO: 
            try: cur='%02d-%02d'%(MO[m.group(3)],rom(m.group(2)))
            except Exception: pass
        for m in re.finditer(r'(Lectiones|Homilia in Evangelium) (.{5,80}?)\.? (?:ut in|de) Comm?uni ([^,]*), pag\.? ?([\dI\*]+)',t):
            seen+=1; kind=m.group(1); inc=k2(m.group(2)); ds=day9.get(cur,[])
            for d in ds[:2]:
                L=lect(d,'j' if kind=='Lectiones' else 'vij')
                w=inc.split(); ok=' '.join(w[:3]) in L
                if not ok: out.append((n,cur,d,T[d][:40],kind,m.group(2)[:50],m.group(3)[:30],'SITE:',L[:110]))
            if not ds: out.append((n,cur,None,kind,m.group(2)[:50]))
print('rubrics',seen,'mismatch',len(out))
for o in out: print(o)
print('-----')
B=[]
for o in out:
    if o[2] is None or o[4]!='Homilia in Evangelium' or o[-1]=='' : continue
    L=o[-1]; inc=o[5].replace('Re-sp','Resp').replace('Confí-teor','Confíteor').replace('prælia','prœlia')
    if ' '.join(k2(inc).split()[:2]) in L: continue
    if o[0]==807: B.append(('2027-08-26','S. Philíppi Benítii',o[0],inc)); continue
    if o[0]==877: continue
    B.append((o[2],o[3].split('~')[0].strip(),o[0],inc.strip(' .,')))
B.sort(); json.dump(B,open('hom_bad.json','w'),ensure_ascii=False)
import collections
g=collections.defaultdict(list)
for b in B: g[re.sub(r'pusillus|pusíllus','pusillus',b[3].replace('proficiscens','proficíscens'))].append((b[0][5:],b[2]))
print(len(B),len({b[0] for b in B}))
for k_,v in g.items(): print(k_,len(v),' '.join('%s(%d)'%x for x in v))
