import json,re
B=json.load(open('/tmp/p9/rub/blocks.json')); C=json.load(open('/tmp/p9/rub/corr.json'))
T=[b['t'] for b in B]
notes=[]
for i,a,b,n in C:
    if a=='$$': continue
    if i==376: T[i]='### § XLIII — De […] De[…]'; notes.append((i,n)); continue
    if a not in T[i]:
        hits=[j for j,t in enumerate(T) if a in t]
        if len(hits)!=1: raise SystemExit('miss %d %r %s'%(i,a,hits))
        i=hits[0]
    T[i]=T[i].replace(a,b,1)
    if n: notes.append((i,n))
# Modus terminandi (pdf 73-74), read on the page images; the scan is damaged; [] = letters supplied, [℟.] = the sign not visible
MT={400:"In Officio de Tempore et in Officio de Sanctis, sic concludendæ sunt Orationes, nisi aliter notetur.",
401:"Ubi in fine alicuj[u]s Orationis, legeris particulam *Per.*, si Oratio prima fuerit, vel ultima, vel sola, eam ita conclude: *Per Dóminum nostrum Jesum Christum Filium tuum, qui tecum vivit et regnat in unitáte Spiritus sancti Deus: per ómnia sæcula sæculórum.* [℟.] *Amen.* — Si vero particulam *Per.* post Orationem intermediam legeris, Oratio hac breviore clausula terminanda est: *Per Christum Dóminum nostrum.* [℟.] *Amen.*",
402:"Ubi legeris. *Per eúmdem.*, si Oratio prima fuerit, v[e]l ultima, [ve]l sola, eam [ita] conclude: *Per eúmdem Dóminum nostrum Jesum Christum Filium tuum, qui tecum vivit et regnat in unitáte Spiritus sancti Deus: per ómnia sæcula sæculórum.* [℟.] *Amen.* — Si vero verba *Per eúmdem* post Orationem intermediam leger[is]. Oratio hac breviore cl[a]usula terminanda est: *Per eúmdem Christum Dóminum nostrum.* [℟.] *Amen.*",
403:"Ubi legeris *Qui tecum vivit.*, si Oratio prima fuerit, vel ultima, vel [s]ola, e[a]m ita conclude: *Qui tecum vivit et regnat in unitáte Spiritus sancti Deus: per ómnia sæcula sæculórum.* ℟. *Amen.* — Si vero verba *Qui tecum vivit.* post Orationem intermediam legeris. Oratio ha[c] breviore clausula terminanda [est:] *Qui tecum vivit et regnat per ómnia sæcula sæculórum* ℟. *Amen.*",
404:"Ubi legeris *Qui vivis.*, si Oratio prima fuerit, vel ultima vel sola, eam ita conclude: *Qui vivis et regnas cum Deo Patre in unitate Spíritus sancti Deus: per ómnia sæcula sæculorum.* ℟. *Amen.* — Si vero verb[a] *Qui vivis.* post Orationem intermediam legeris, Oratio hac breviore clausula terminanda [es]t: *Qui vivis et regnas per ómnia sæcula sæculorum.* [℟.] *Amen.*",
405:"Ubi post particulam *Per.*, post verba *Per eúmdem.*, verba *Qui tecum vivit.*, aut p[os]t verba *Qui vivis.*, legeris *in unitáte ejúsdem.* si Oratio prima fuerit, vel ultima, [v]el sola, inter verbum conclusionis *unitáte* et nomen *Spíritus sancti.* insere pronomen *ejúsdem.* [Si] vero Oratio intermedi[a] fuerit, e[a]m ut supra, pro casum varie[t]ate breviore formula conclude, Spiritus [sa]ncti mentione pr[…]is omissa in con[c]lusi[one].",
"405b":"Præter Orationes intermedias, de quibus modo dictum est, breviore etiam clausula, juxta easdem regulas terminantur alia quædam Orationes, signanter illæ quæ post Antiphonam *Salve Regina.* et post Antiphonam de S. P. N. Dominico aut de alio Sancto Ordinis sive loci in fine Completorii dicuntur. Similiter Orationes in *Pretiósa.*, et fere quæcumque dicuntur extra et præter Officium diei. Item Oratio prima et Orationes intermediæ in Vesperis et Laudibus Officii parvi de beata Virgine Maria (in quo tamen Oratio ultima Vesperarum et Laudum et Orationes ad Primam, Tertiam, Sextam, Nonam et Completorium longiore clausula terminantur.",
406:"Quando vero plures Orationes continuantur absque interpositis Antiphonis aut Versic[u]lis, vel non præmisso *Orémus*, tunc Oratio prima et Orationes intermediæ nulla terminantur clausula. sed sola ultima Oratio longiore vel breviore clausula terminatur, secundum quod loco suo notatum fuerit, ut fit in Officio Defunctorum, in Litaniis Sanctorum, in Orationibus pro Domino Papa et Benefactoribus, in Orationibus post Antipho[n]as *Salve Regína.* et *Pie Pater Dominice.*, terminatis Horis diei (excepto Completorio) recitari solitis, et in quibusdam aliis.",
407:"Oratio *Réspice, quæsumus,* in Vesperis Feriæ quartæ post Dominicam in Ramis palmarum longiore clausula terminatur; sed triduo sequenti absque ulla clausula absolvitur.",
408:"Exceptiones hic non positas suis locis notatas invenies"}
for k,v in MT.items():
    if k=='405b': continue
    T[k]=v
notes.append((405,'pdf 73: the scan is damaged; letters in [ ] supplied where the rest of the word is legible; "pr[…]is omissa" not legible; [℟.] where the sign is not visible (printed in red?)'))
# hyphenation remnants
T=[re.sub(r'(\w)- (?=[a-zæœáéíóú])',r'\1',t) for t in T]
T=[re.sub(r'(\w)-(?=[a-zæœáéíóú])',lambda m: m.group(1),t) if not t.startswith('<table') else t for t in T]
json.dump({'T':T,'notes':notes,'MT405b':MT['405b']},open('/tmp/p9/rub/final_blocks.json','w'),ensure_ascii=False)
print('ok',len(T),len(notes))
