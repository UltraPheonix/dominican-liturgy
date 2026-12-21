from mem import *
import collections
sys_=0
def mainv(d,h):
    pv=''
    for L in rws(load(d),h):
        hd=head(L) or ''
        if hd.startswith('Canticum: '): return pv,([strip(l)[5:] for f,l in L if l.startswith('<r>Ant')]+['-'])[0]
        for f,l in L:
            if l.startswith('<r>℣') and 'adjutórium' not in l: pv=strip(l)[3:]
    return pv,''
K=[('Conf',('justus germinabit','amavit eum')),('Mart',('corona aurea','gloria et honore')),('MM',('mirabilis deus','laetamini in domino')),('Virg',('adducentur regi','diffusa est'))]
n=lambda s:na(re.sub(r'\W+',' ',s)).strip()
res=collections.defaultdict(list)
for d in days('2026-11-01','2027-12-31'):
    for h in 'LV':
        v,a=mainv(d,h); M=mems(d,h)
        vs=[n(m[2])[:18] for m in M]; mv=n(v)[:18]
        for nm,ks in K:
            for k in ks:
                k=k[:18]; c=sum(x.startswith(k) for x in vs); m_=mv.startswith(k)
                if h=='L' and c and (m_ or c>1): res[('L',nm)].append(d+('*' if c>1 else ''))
                if h=='V' and c>1: res[('V',nm)].append(d)
for k,v in sorted(res.items()): 
    f=[x for x in v if x[:10]>='2026-12-21']; print(k,len(v),'from today',len(f)); print('   ',' '.join(x[2:] for x in f)[:900])
json.dump({str(k):v for k,v in res.items()},open('dupv.json','w'))
