import pickle,sys,re,json,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
CASES=[
 ('EN-ANT-WRONG','Ant. Quid molésti estis huic mulíeri',None),
 ('EN-ANT-WRONG','Ant. Mittens hæc múlier in corpus meum',None),
 ('EN-ANT-WRONG','Ant. Ipsi vero in vanum quæsiérunt ánimam meam, introíbunt',None),
 ('EN-ANT-WRONG','Ant. Alliga Dómine in vínculis',None),
 ('EN-ANT-WRONG','Ant. Valeriánus in cubículo Cæcíliam',None),
 ('EN-ANT-WRONG','Ant. Cæcília fámula tua Dómine quasi apis',None),
 ('EN-ANT-WRONG','Ant. Est secrétum Valeriáne',None),
 ('EN-ANT-WRONG','Ant. Veníte, exsultémus Dómino: (\*|Jubilémus)',None),
 ('EN-ANT-WRONG','Ant. Veníte exsultémus Dómino: (\*|Jubilémus)',None),
 ('EN-ANT-WRONG','Ant. Puéllæ saltánti imperávit mater',None),
 ('EN-ANT-WRONG','Ant. Natívitas tua Dei Génitrix Virgo gáudium annuntiávit',None),
 ('EN-ANT-WRONG','Ant. Qui de terra est de terra lóquitur',None),
 ('EN-ANT-WRONG','Ant. Ambulans Jesus juxta mare Galilææ',None),
 ('EN-VERSE-WRONG','℟. Et osténde fáciem tuam, et salvi érimus',None),
 ('EN-VERSE-WRONG','℣. Stella, quam víderant Magi in Oriénte, antecedébat',None),
 ('EN-VERSE-WRONG','℟. Et illic iter, quo osténdam illi salutáre Dei',None),
 ('EN-TRUNC','℟. Et vitam ætérnam ómnibus persuadére, allelúia',None),
 ('EN-TRUNC','℟. Cujus non sum dignus corrígiam calceaménti sólvere',None),
 ('EN-TRUNC','℟. Víndica Dómine sánguinem Sanctórum tuórum, \* Qui effúsus est',None),
 ('EN-STRAY','Ant. Juste et pie vivámus, exspectántes beátam spem',None),
 ('EN-NOALLEL','℟.?(br\.)? ?In manus tuas, Dómine, \* Comméndo spíritum meum. Allelúja',None),
 ('EN-ALLEL-EXTRA','Ant. Nos autem gloriári opórtet in Cruce Dómini',None),
 ('EN-ALLEL-EXTRA','Ant. O magnum pietátis opus',None),
 ('EN-LATIN','Stéphanus autem',None),
 ('EN-LATIN','Benedictio. (Oret voce pia|In omni tribulatióne|Ad societátem cívium)',None),
 ('EN-LATIN-1909','Lætábor ego super elóquia',None),
 ('EN-LATIN-1909','De ore leónis',None),
 ('EN-LATIN-1909','Sub tuum præsídium confúgimus, sancta Dei Génitrix: nostras deprecatiónes ne despícias in necessitátibus, sed a perículis cunctis líbera nos semper, Virgo benedícta. Allelúja',None),
]
out=[]
for tag,pat,_ in CASES:
    for rite in ('1954','1909'):
        sh=load(rite)[2]; places=set(); ex=None
        for k,v in P[rite].items():
            la=expand(v['la'],sh); en=expand(v['en'],sh)
            if len(la)!=len(en): continue
            for i,l in enumerate(la):
                t=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|^⟦\w*⟧','',l)
                te=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|^⟦\w*⟧','',en[i])
                if tag.startswith('EN-LATIN'): hit=re.search(pat,te)
                else: hit=re.search(pat,t)
                if not hit: continue
                if tag=='EN-ANT-WRONG' and 'English in prep' in te: continue
                if ex is None: ex=(t[:160],te[:160])
                for a in v['at']:
                    places.add((a[0],a[1],a[2],i))
        if places:
            fut=sorted(p for p in places if p[0]>='2026-12-21')
            out.append({'tag':tag,'rite':rite,'latin_pattern':pat,'example':ex,'n_places_all':len(places),'n_places_from_2026-12-21':len(fut),'places_from_2026-12-21 (date,hour,row,line)':fut})
            print(tag,rite,pat[:50],len(places),len(fut),ex[1][:70] if ex else '')
json.dump(out,open('cases.json','w'),ensure_ascii=False,indent=1)
