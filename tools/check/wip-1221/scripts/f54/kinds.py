import json,collections,re
D=json.load(open('/tmp/f54/last_diff.json')); X=collections.OrderedDict()
sp=lambda s: re.sub(r' (?=[:;,!?])','',s)
def kind(c,p,q,v):
    s=p+'\n'+q; hrs={x[11:] for x in v}
    if hrs=={'Comp'} and ('llelúia, Allelúia' in q or 'manus tuas' in s or 'commend my spirit' in s or 'Alleluia, Alleluia' in q): return '15 Compline, In manus tuas with double Alleluia'
    if sp(p)==sp(q): return 'C space before a stop'
    if p.replace('..','.')==q: return 'C double stop'
    if any(w in q for w in ('pleading','Hujus obténtu','Vírginis festum','triumphs are rehearsing','co-equal','By her prayers')): return 'A1 hymn Vírginis Proles'
    if 'apparuísti hódie' in q: return 'C Epiphany last strophe'
    if 'Mémores erunt' in q or 'They shall remember' in q: return 'B1 27 Dec Sext'
    if 'Sub throno' in q or 'Beneath the throne' in q: return 'A2 28 Dec R. vij'
    if 'Defúncto Heróde' in q or 'When Herod was dead' in q: return 'B2 5 Jan Pretiosa Gospel'
    if 'Veni elécta' in q or 'Come, O My chosen' in q: return '18 2 Jan Memoria B. Zdislava'
    if v[0][5:10]=='12-24' : return 'A3 24 Dec prostrations'
    if v[0][5:15]=='12-25 Laud': return 'B4 25 Dec Lauds chapter directions'
    if hrs=={'Prim'}: return 'B3 Martyrology'
    return '?? '+c+v[0]+p[:60]+' > '+q[:60]
for (c,p,q),v in D:
    k=kind(c,p,q,v); X.setdefault(k,{'LA':[],'EN':[]})[c]+=v
json.dump(X,open('/tmp/f54/kinds.json','w'))
for k,z in X.items(): print(k,'| LA',len(z['LA']),'EN',len(z['EN']),'| days',len({x[:10] for x in z['LA']+z['EN']}))
