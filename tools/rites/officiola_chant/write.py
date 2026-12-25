"""write.py: the notes with the words of the book -> tools/rites/officiola_notes.json"""
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from match import *
import gen as G
P=json.load(open('/tmp/loch_pieces.json')); H=json.load(open('/tmp/loch_set.json')); LN={r['id']:{p['id']:p['lines'] for p in r['editions']['1895']['parts']} for r in o.RITES}
from lay import lay, clean
SC={};T={}
def put(key,mode,v):
    x=SC.setdefault(key,dict(mode=mode,src='',v=[]))
    if v not in x['v']: x['v'].append(v)
    return '%s.%d'%(key,x['v'].index(v))
n=0
for r,L in P.items():
    for e in L:
        for v,(p,i) in zip(e['v'],e['lines']):
            l=LN[r][p][i]; v=re.sub(r'\*\s*\(','(',v); z=lay(v,l['la']); z=re.sub(r'^(\([cf]b?\d\)) ',r'\1 '+('<sp>V/</sp>.() ' if l['k']=='V' else '*() ' if l['la'].startswith('⁎') else ''),z); T['%s|%s|%s'%(r,p,nz(clean(l['la'])))]=put('lo'+re.sub(r'\W','',e['id']),e['mode'],z); n+=1
NOAMEN=[]
# the Te Deum: the notes of the Processionary of 1913
TD=json.load(open(W+'data/rites/chant.json'))['td13']; cl0=re.match(r'\([cf]b?\d\)',TD['v'][0])[0]; miss=0
strip=lambda v: nz(re.sub(r"<[^>]*>",'',re.sub(r'\([^()]*\)','',v)))
for r in LN:
    for p,L in LN[r].items():
        on=False
        for l in L:
            if l['k']=='R': on='Te Deum' in l.get('sh','')
            if on and l['k']=='T' and l.get('ve'):
                k=nz(clean(l['la'])); v=[x for x in TD['v'] if strip(x)==k]
                if not v: miss+=1; print('td?',l['la']); continue
                v=v[0] if v[0].startswith('(c') or v[0].startswith('(f') else cl0+' '+v[0]
                T['%s|%s|%s'%(r,p,k)]=put('lotd13',TD['mode'],lay(v,l['la'])); n+=1
for x in H:
    for s,v in zip(x['S'],x['v']):
        am=s.rstrip().endswith('Amen.'); k=nz(s)
        if am and x['amen']: v=re.sub(r'\s*\(::\)\s*$','',v)+' (::) A(%s)men.(%s) (::)'%tuple(x['amen'])
        elif am: NOAMEN.append('%s|%s'%(x['rite'],x['part'])); k=re.sub('amen$','',k)
        T['%s|%s|%s'%(x['rite'],x['part'],k)]=put('lohy'+re.sub(r'\W','',x['id']),x['mode'],re.sub(r'\s+',' ',v)); n+=1
json.dump(dict(scores=SC,lines=T,noamen=NOAMEN),open(W+'tools/rites/officiola_notes.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(n,'lines',len(T),'scores',len(SC),sum(len(x['v']) for x in SC.values()),'bytes',len(json.dumps(SC,ensure_ascii=False)),'no amen',len(NOAMEN))
for k in ('lo6957','lo18472','lo11708','lohy4696'): print(k,*SC.get(k,{}).get('v',[])[:4],sep='\n   ')
