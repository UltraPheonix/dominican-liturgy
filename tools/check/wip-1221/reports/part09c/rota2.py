# §XXXII n.6 and the Commons' own rubrics (p. 39*, 46*, 48*, 53*, 61*, 63*, 68*, 76*, 78*, 87*, 95*, 97*): order of antiphons and versicles for memoriae of the same Common as the Office
import pickle,re,collections
from L import *; from M import table
def n(s): return re.sub(r'[^a-z ]','',na(s))[:200]
X={
'Conf':dict(ben='euge serve bone',m1='confessor domini',m2='similabo eum',L=['domine quinque talenta','beatus ille servus','fidelis servus','ecce vere israelita','serve bone'],sup='iste sanctus',V=['amavit eum','iustum deduxit','iustus ut palma'],lv='iustus germinabit'),
'Mart':dict(ben='qui vult venire',m1='hic est vere martyr',m2='iste est qui pro lege',L=['qui me confessus','qui sequitur me','si quis','qui mihi ministrat','volo pater'],sup='laetabitur',V=['gloria et honore','posuisti domine','magna est gloria'],lv='corona aurea'),
'Virg':dict(ben='veni electa mea',m1='ista est virgo sapiens',m2='accinxit fortitudine',L=['haec est virgo sapiens et una','haec est virgo sapiens quam','veni sponsa christi','media nocte','tunc surrexerunt'],sup='veniente sponso',V=['diffusa est','specie tua','adiuvabit eam'],lv='adducentur'),
'Marts':dict(ben='isti sunt sancti qui pro dei',m1='gaudent in caelis',m2='absterget deus',L=['iustorum autem animae','cum palma','corpora sanctorum','martyres domini','martyrum chorus'],sup='hi sunt',V=['laetamini in domino','exsultent iusti','iusti autem'],lv='mirabilis deus')}
tot=collections.Counter(); rows=[]
for d in dates('2026-11-01','2027-12-31'):
    D=day(d)
    for H in ('Laudes','Vespera'):
        T=table(D,H); can=next((k for k in T if k['h'].startswith('Canticum')),None)
        if not can: continue
        ca=n(can.get('ant') or '')
        for c,x in X.items():
            if H=='Laudes':
                if not ca.startswith(x['ben']): continue
                want=[x['L'][1],x['L'][2],x['L'][4]]; wv=x['V'][::-1]
            elif ca.startswith(x['m1']): want=[x['m2'],x['L'][0],x['L'][3]]; wv=x['V']
            elif ca.startswith(x['m2']): want=[x['m1'],x['sup'],x['L'][3]]; wv=x['V']
            else: continue
            allv=x['V']+[x['lv']]; allant=[x['ben'],x['m1'],x['m2'],x['sup']]+x['L']
            i=0
            for k in T:
                if not k['h'].startswith('Memoria'): continue
                a=n(k.get('ant') or ''); v=n(k.get('v') or '')
                if not any(a.startswith(y) for y in allant): continue
                ok=a.startswith(want[min(i,2)]); okv=v.startswith(wv[min(i,2)]); tot[H,c,'ok' if ok and okv else 'bad']+=1
                if not(ok and okv): rows.append((d,H[0],c,(D.get('t') or [''])[0][:24],k['h'][8:36],i+1,'' if ok else a[:22]+' -> '+want[min(i,2)],'' if okv else v[:18]+' -> '+wv[min(i,2)]))
                i+=1
print(tot)
for r in rows: print(*r,sep=' | ')
