import pickle,sys,re,collections,json
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
def bare(l): return re.sub(r'^\s*(\d+:\d+[a-z]?|Ant\.|Aña\.|℣\.|℟\.)\s*','',strip(l)).strip()
ENW=set('the and of to with is are was shall be by at in on for when said let after before until then all choir say lord sing is not it that as from or if'.split())
LAW=set('et est ad non cum sed ut dicatur dicantur dicto fiat sequitur sequenti deinde post ante finito finita inchoetur hora horam laudes vesperas completorium matutinum primam tertiam sextam nonam memoria de fratres chorus choro omnes dominus domine dóminus sine neque nec vel in a ab ex per pro qui quae quod secundum secúndum cap tertia'.split())
def isLat(t):
    ws=re.findall(r"[^\W\d_]+",t.lower())
    if not ws: return False
    le=sum(1 for w in ws if w in LAW); ee=sum(1 for w in ws if w in ENW)
    acc=len(re.findall('[áéíóúǽ]',t.lower()))
    return le+acc>ee
res=collections.defaultdict(lambda:{'places':[],'rite':None})
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        for i in range(min(len(la),len(en))):
            if len(bare(la[i]))<=3 or 'English in prep' in en[i]: continue
            if bare(la[i])!=bare(en[i]): continue
            t=strip(la[i])
            if t in('Amen.','℟. Amen.') or 'in præparatione' in t or 'Martyrologium Ordinis' in t or 'Constitutiones, in Mart' in t: continue
            if re.fullmatch(r'(\d )?[A-Z][a-z]+\.? \d+[:\d,\-–]*',t): continue
            if not isLat(t): continue
            for a in v['at']:
                if a[0]>='2026-12-21': res[(rite,t)]['places'].append((a[0],a[1],a[2],i))
out=[]
for (rite,t),d in res.items():
    isn=False
    out.append({'rite':rite,'text':t[:160],'n':len(d['places']),'days':len({p[0] for p in d['places']}),'first':sorted(d['places'])[:3]})
out.sort(key=lambda x:(x['rite'],-x['days']))
json.dump(out,open('same_latin_in_en.json','w'),ensure_ascii=False,indent=1)
print(len(out))
for x in out: 
    if x['days']>=1 and x['rite']=='1909' and x['days']>=2 or x['rite']=='1954': print(x['rite'],x['days'],x['first'][0],x['text'][:100])
