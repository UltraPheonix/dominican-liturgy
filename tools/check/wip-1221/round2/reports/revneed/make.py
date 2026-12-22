# makes table.tsv and fixes.json of the second reading of "Wear / Have ready / Who may give it"
import json,re
D='/tmp/wt-rit/data/rites/'; O='/tmp/qc/out/revneed/'
N=json.load(open(D+'need.json')); B=json.load(open(D+'blessings.json'))
C='Cæremoniale 1869'
F={}; T=[]
def r(i,row,now,v,new,q,pg):
    T.append([i,row,now or '(nothing)',v,new,q,pg])
    if v=='no': F.setdefault(i,{})[row]=new
# ---- rites
a=N['anointing']
r('anointing','wear',a['wear'],'no','Surplice and violet stole; the two candle-bearers: surplices','indutus Superpelliceo cum Stola violacea … duobus Ceroferariis in Superpelliceis','1913 p. 166; 1930 p. 162')
r('anointing','have',a['have'],'no','The holy Oil, six balls of cotton wool or linen in a vessel, holy water, a cross without its staff, two candles, a lantern; for washing the fingers: salt, bread, water in a clean vessel, and a towel','Aquam benedictam, cereos, laternam cum lumine, et Crucem sine hasta … in aliquo vase bombacium … in sex globulos distinctum; vel tot particulas panni linei … cum sale et pane, et abluat digitos aqua in vase mundo, tergatque manutergio ad hoc ibidem a Sacrista præparato','1913 pp. 166, 169; 1930 pp. 162, 165')
r('anointing','who','','no','The Prelate, or the priest charged with it','Prælatus, vel ille cui injunctum fuerit (the same words as for Viaticum, where the list has them)','1913 p. 166; 1930 p. 162')
r('anointing@num=more','have','(as for one)','no','… six balls of cotton wool or linen for each …','mutentur globuli bombacii, seu gossypii, vel panni in qualibet detersione (the book speaks of one sick person; six for each follows from it)','1913 p. 168; 1930 pp. 163-164')
r('anointing@comm=yes','have','(nothing on Communion)','no','add: For Communion: another priest to bring it, two candle-bearers, a small bell, a vessel for washing the fingers, a purificator','exeat Sacerdos aliquis … cum duobus Ceroferariis et aliquibus Fratribus, uno ex eis deferente nolam, adferat Communionem; abluat digitos in vas ad hoc præparatum, eosque Purificatorio tergat','1913 pp. 173, 165; 1930 pp. 170, 161')
r('anointing@death=yes','who','(nothing on the faculty)','no','The Prelate, or the priest charged with it; for the blessing at the hour of death he needs the faculty from the Apostolic See','ab iis qui facultatem habent a Sede apostolica; 1930 has it only in the formula: facultáte mihi ab Apostólica Sede tribúta','1913 p. 171; 1930 p. 169')
r('dying','have','Holy water','no','Holy water (Processionarium of 1930)','Mox Infirmum et lectum ejus et cubiculum aspergat Aqua benedicta. The book of 1913 has no sprinkling in this rite; in 1930 only the whole rite has it, not the shortened forms','1930 p. 167; 1913 pp. 171-173')
r('dying','wear','','no','A stole (Cæremoniale 1869, n. 543)','Neither Processionarium names a vestment. Cærem.: [Stola] Item ad Benedictiones, excepta Benedictione Itinerantium et Mensæ',C+' p. 152, n. 543')
r('dying','who',N['dying']['who'],'yes','','ab iis qui facultatem habent a Sede apostolica (rubric of 1913 only; 1930: in the formula)','1913 p. 171; 1930 p. 169')
r('confession','wear',N['confession']['wear'],'yes','','n. 543 ad ministrandum Sacramentum Pœnitentiæ in Ecclesia; n. 567 Stola coloris violacei; n. 571 Item dum audiunt confessiones in Ecclesia (Cappam)',C+' pp. 152, 160, 161')
r('general@occ=leo','who','','no','The Superiors of the Order, or religious deputed by them; to sisters, their confessor, or another priest delegated by the Ordinary','a Superioribus Ordinis vel ab aliis Religiosis ab ipsis deputatis. (Sorores ab earum Confessario, vel ab alio Sacerdote … ab Ordinario tamen delegato). The short rubric leaves out who gives it to the friars','Formularium 1913 p. 67')
r('general','who','(setting: Given by)','yes','','dicat Prælatus; before an election: qui præest','Brev. 1909 pp. 212*-213*; Form. p. 71')
v=N['viaticum']
r('viaticum','wear',v['wear'],'no','Camisia, surplice and stole (the colour of the Mass of the day, never black: Cæremoniale 1869, n. 566); to carry the Blessed Sacrament, the long veil on the shoulders. The candle-bearers: surplices','indutus Camisia et Superpelliceo cum Stola … præcedentibus Ceroferariis indutis superpelliceis … imposito sibi prius super humeros oblongo velo decenti; n. 566: stola coloris convenientis cum Missa diei, numquam autem colore nigro','1913 p. 163; 1930 p. 158; '+C+' p. 160')
r('viaticum','have',v['have'],'yes','','in Pyxide … cooperta proprio suo cooperculo (vel Calice cooperto patena) et mappula munda; Umbella, seu Baldachino; laternam … nolam; Aquam benedictam et ampullas cum vino et aqua; Corporale … mensam coopertam linteo mundo … duo candelabra … Crucifixi; vas ad hoc præparatum, Purificatorio','1913 pp. 163-165; 1930 pp. 158-161')
r('viaticum','who',v['who'],'yes','','Prælatus, vel ille cui injunctum fuerit','1913 p. 163; 1930 p. 158')
r('viaticum@via=ord','have',v['have'],'no','A pyx with its lid, or a chalice and paten, and a clean cloth; a light and a small bell, carried by the server. In the sickroom: holy water, a vessel for washing the fingers, a purificator, a table with a clean cloth and a corporal, two candles and a crucifix','Sacerdos cum uno acolytho omnia peragat, ut supra … Acolytho, qui portet lumen et nolam … Aqua benedicta et vas pro ablutione in cella Infirmi præparentur. (The page itself leaves out the canopy and the procession here)','1930 p. 161')
r('viaticum@via=ord','who',v['who'],'no','A priest, with one server','Sacerdos cum uno acolytho','1930 p. 161')
r('viaticum@via=ord','wear',v['wear'],'no','Camisia, surplice and stole (the colour of the Mass of the day, never black: Cæremoniale 1869, n. 566); to carry the Blessed Sacrament, the long veil on the shoulders','omnia peragat, ut supra (no candle-bearers: one server only)','1930 p. 161; '+C+' p. 160')
c=N['commendation']
r('commendation','wear',c['wear'],'yes','','1930: Stolam violaceam; Sacerdote cum Stola nigra. 1913: “Stolam”, “cum Stola”, no colour; violet: Cærem. n. 567; black for the dead: n. 563','1930 pp. 171, 180; 1913 pp. 174, 182; '+C+' pp. 159-160')
r('commendation','note','','no','The book of 1913 says only “a stole”. The colours are those of the book of 1930; the Cæremoniale of 1869 (nn. 563, 567) has them too.','1913: a Sacerdote cum Stola incipiente; 1930: cum Stola nigra incipiente','1913 pp. 174, 182; 1930 pp. 171, 180')
r('commendation','have',c['have'],'no','A cross and holy water. After death, also the thurible and candles, the habit for the body, and a bier','Est autem sepeliendus Frater cum Tunicella, Caligis, Soccis, Tunica, Cingulo, Scapulari, Cappa, et Caputio … Est etiam habendum proprium Feretrum … Sacrista vero provideat de Thuribulo et Cereis','1913 pp. 174, 185-186; 1930 pp. 171, 183')
b=N['burial']
SEP='Sacerdos et Diaconus ferens Libellum, et Subdiaconus induti Albis cum Stolis et Manipulis … quatuor Fratres … induti Albis sine Stolis et Manipulis … Stolas cum Libellis Processionalibus Sacerdotibus distribuere; Cappam, seu Pluviale nigrum. Cærem. gives the maniple to all three (n. 541), the stole to priest and deacon only (nn. 543, 544); cappas in toto Officio sepulturæ (n. 570)'
SP='1913 pp. 188-193, 303; 1930 pp. 186-191, 301; '+C+' pp. 152-153, 161'
r('burial','wear',b['wear'],'no','To carry the body to the church, a stole. At the burial, the priest and the deacon: alb, stole and maniple; the subdeacon: alb and maniple; the candle-bearers: surplices; the four who carry the body: albs; the other priests: stoles. At the later exequies, a black cope',SEP,SP)
r('burial@dead=extf','wear',b['wear'],'no','To receive the body, a stole. At the burial, the priest and the deacon: alb, stole and maniple; the subdeacon: alb and maniple; the candle-bearers: surplices; the other priests: stoles. At the later exequies, a black cope','as for a friar, excepto quod ad eorum Corpora deferenda non ponantur Fratres','1913 pp. 211, 221; 1930 pp. 209, 219')
r('burial@dead=ext','wear',b['wear'],'no','To receive the body, a stole. For the burial itself the book names no vestments. At the later exequies, a black cope','aliquis Sacerdos habens stolam; in the Office itself only “Sacerdos”: no albs, no deacon','1913 pp. 221-224; 1930 pp. 219-223')
r('burial@dead=chi','wear',b['wear'],'no','The book names no vestments','Hebdomadarius … dicat; nothing on what he wears, no deacon, no later exequies','1913 pp. 225-228; 1930 pp. 223-227')
r('burial','have',b['have'],'no','Holy water, a thurible, the cross and two candles; the Processionals. At the later exequies, also a pall for the grave','Aqua benedicta, Thuriferarius, Ceroferarii, Crux; Stolas cum Libellis Processionalibus; tumulum Defuncti panno aliquo cooperiat, et duos cereos … Crucem et Aquam benedictam','1913 pp. 189-192, 302-303; 1930 pp. 187-190, 300-301')
r('burial@dead=chi','have',b['have'],'yes','','Corpus aspergat et thurificet … præcedente Cruce, et … Acolythis (keep the old wording: no later exequies here)','1913 pp. 226-228; 1930 pp. 225-227')
CAP='Item, tam qui recipiendus est ad habitum vel professionem, quam qui recipit, Cappam deferant'
r('habit','have',N['habit']['have'],'yes','','Vestiarius portans vestes præparatas … aspergat eum Aqua benedicta, Sacrista ei aspersorium deferente','1913 pp. 148, 150; 1930 pp. 153-155')
r('habit','wear','','no','The cappa: the one who receives, and the one who is received (Cæremoniale 1869, n. 571)',CAP+' (the Processionarium names no vestment)',C+' p. 161')
r('profession','have',N['profession']['have']+' (+ “The new scapular” in 1913 and for temporary vows)','yes','','liber Constitutionum super manus utriusque ponatur … benedicat Scapulare novum … aspergatur Aqua benedicta; solemn, 1930: excepto quod non benedicitur Scapulare','1913 pp. 151-152; 1930 pp. 156-157')
r('profession','wear','','no','The cappa: the one who receives, and the one who is professed (Cæremoniale 1869, n. 571)',CAP,C+' p. 161')
r('veil','have',N['veil']['have'],'yes','','Ceroferariis … duabus Sororibus … deferentes Cereos accensos … super aliquo pulvinari a Sacrista præparato. No holy water in this rite; no vestment named','1913 pp. 153, 157')
# ---- blessings
L={} # overrides (id,row) -> (new, quote, page)
FA='Benedictiones, quæ sequuntur ab Episcopis, Prælatis, vel aliis facultatem habentibus impertiendæ sunt. * Prælati regulares possunt tantummodo pro servitio propriarum Ecclesiarum'
for i in ('param','mappa','corpor','tabern'): L[i,'who']=('Bishops, Prelates (those of an Order only for their own churches), and others who have the faculty',FA+' (“aliis”: the book does not say “priests”)','Form. p. 46')
PR='Hæc et subsequens benedictio sunt juris Prælatorum, vel ab iis facultatem habentium'
L['vestim','who']=('Prelates, and those who have faculty from them',PR+' (footnote of the blessing of the habit and of the small scapular of St Dominic; “subsequens” is the veil). Not in the Breviary: say so, as for the water of St Vincent','Form. p. 42 (image seen)')
L['velum','who']=('Prelates, and those who have faculty from them',PR+' (the note stands on p. 42, not 43 as the data says)','Form. p. 42 (image seen)')
L['rosar','note']=('In the shorter form the stole and the holy water may be left out.','Stola et aqua benedicta adhiberi possunt ad libitum: only after the Formula brevior; the longer form has Sacerdos stolam deferens … Aspergantur aqua benedicta','Form. p. 128; Brev. 1924 p. 184*; Brev. 1909 pp. 216*-217*')
L['dompasc','who']=('The parish priest, or another priest who has the faculty from him','Parochus, seu alius Sacerdos ab ipso facultatem habens','Form. p. 29')
L['papa','who']=('A priest to whom letters of the Holy See give the power','lectis alta voce litteris Apostolicis quibus Indulgentia conceditur una cum potestate Benedictionem Apostolicam super populum effundendi (the short rubric leaves the power out)','Brev. 1909 p. 214* (image seen)')
L['papa','have']=('The letters of the Holy See that grant the indulgence and the power to give this blessing, and their translation','litteris Apostolicis … et in vulgarem sermonem conversis','Brev. 1909 p. 214*')
OPT={('exit','who'):'may add: The Prelate, or another priest',('adv','who'):'may add: The Prelate, or another priest',('prel','who'):'may add: The highest priest of the house',('conc','who'):'may add: The one who presides at the Chapter (Form. p. 42: a Prælato danda)',('tert','who'):'may add: To one person, after sacramental absolution: any confessor'}
OQ={'exit':'a Prælato, aut ab aliquo Sacerdote','adv':'a Prælato aut ab aliquo Sacerdote','prel':'Sacerdos, qui major est inter Fratres domus','conc':'qui tenet Capitulum','tert':'potest dari a quolibet Confessario'}
seen={}
short=lambda s:re.sub(r'.*?(pp?\. ?[^ ]+).*',r'\1',s)
book=lambda s:'Form. ' if s.startswith('Form') else 'Brev. 1909 ' if '1909' in s else 'Brev. 1924 '
KEY={'wear':r'(?i)stola','have':r'(?i)aqu[aæ]|sal |reliqui|candel|cere[oi]|imago','who':r'(?i)facultat|quilibet|juris|uti valent|episcopis','note':r'(?i)libitum'}
for ed,e in B['editions'].items():
    for p in e['parts']:
        rows=dict(p['need'])
        for k in ('wear','have','who','note'):
            now=rows.get(k,''); o=L.get((p['id'],k))
            if not now and not o:
                if (p['id'],k) in OPT and ed=='1909': r(p['id'],k,'','yes',OPT[p['id'],k],OQ[p['id']]+' (the first rubric already says it)',book(p['lines'][0]['src'])+short(p['lines'][0]['src']))
                elif k=='wear' and p['id'] in('mensa','coll','exit','adv','itin','via','prel') and ed=='1909': r(p['id'],k,'','yes','','no stole: excepta Benedictione Itinerantium et Mensæ',C+' n. 543')
                elif k=='wear' and ed=='1909': r(p['id'],k,'','yes','','the book names no vestment here','')
                continue
            q=[l for l in p['lines'] if l['k']=='R' and re.search(KEY[k],l['la'])]
            qs=' … '.join(dict.fromkeys(l['la'][:110] for l in q[:3])) or p['la']; pg=', '.join(dict.fromkeys(book(l['src'])+short(l['src']) for l in q[:3]))
            sg=(p['id'],k,now)
            if sg in seen: seen[sg][6]+=('; ' if seen[sg][6] else '')+pg if 'image' not in seen[sg][6] and not o else ''; continue
            if o: r(p['id'],k,now,'no',*o)
            else: r(p['id'],k,now,'yes','',qs,pg)
            seen[sg]=T[-1]
            if p['id']=='aqpet' and k=='have': T[-1][6]='Brev. 1909 p. 219*; Brev. 1924 p. 186* (the title)'; T[-1][6]=T[-1][6].rstrip('; ')
F['burial@dead=chi']['have']=b['have']   # (the row of the rite changes, a child keeps the old one)
json.dump(F,open(O+'fixes.json','w'),ensure_ascii=False,indent=1)
open(O+'table.tsv','w').write('\n'.join('\t'.join(x) for x in [['id','row','now','verdict','corrected wording','rubric','page']]+T)+'\n')
print(len(T),sum(x[3]=='no' for x in T),len({x[0] for x in T if x[0] in {p['id'] for p in B['editions']['1909']['parts']}}))
