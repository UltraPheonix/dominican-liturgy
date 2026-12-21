import sys,re; from L import *
from C import hymn
CL=[('Apost',r'Exsúltet cælum láudibus|Ætérna Christi múnera\W+Apost|In omnem terram|Constítues eos|Nimis honoráti|Annuntiavérunt|Jam non estis|Per manus autem|Ibant Apóst'),
('Mart1',r'Deus tuórum mílitum|Martyr Dei|Glória et honóre|Posuísti|Magna est glória|Justus ut palma|Beátus vir, qui suffert'),
('Marts',r'Sanctórum méritis|Rex glorióse|Ætérna Christi múnera\W+Et|Lætámini|Exsúltent justi|Justi autem|Justórum ánimæ|Mirábilis Deus|Exsultábunt'),
('Conf',r'Iste Conféssor|Jesu Redémptor|Amávit eum|Justum dedúxit|Justus germinábit|Diléctus Deo|Ecce sacérdos'),
('Virg',r'Vírginis Proles|Jesu coróna|Diffúsa est|Spécie tua|Adjuvábit eam|Adducéntur|Elégit eam')]
def cls(s):
    for n,r in CL:
        if re.search(r.replace('j','[ji]').replace('J','[JI]'),s): return n
    return '('+s[:16]+')'
def part(D,h):
    ls=[re.sub('<br>',' ',re.sub('⟦[^⟧]*⟧','',x)) for x in hour(D,h).split('\n')]; ls=[x for x in ls if '<n>' not in x]
    i=next((k for k,x in enumerate(ls) if x.startswith('<h>Capit')),None)
    if i is None: return None
    ls=[re.sub('<[^>]+>','',x).strip() for x in ls[i+1:]]
    cap=next((x for x in ls if len(x)>25),''); br=next((x[6:] for x in ls if x.startswith('℟.br')),'')
    vs=[x[3:] for x in ls if x.startswith('℣') and 'Glória Patri' not in x and 'Dóminus vob' not in x]
    e=next((k for k,x in enumerate(ls) if x.startswith('Cantic') or x.startswith('Oratio')),len(ls)); v=[x[3:] for x in ls[:e] if x.startswith('℣')and 'Glória Patri' not in x]
    return cap,br,(v[-1] if v else '')
if __name__=='__main__':
  for d in dates(sys.argv[1],sys.argv[2]):
    D=day(d); t=D['t'][0]
    if re.search(r'Feria|Dominica|Sabbat',t.split('~')[0]) and 'O.P' not in t: continue
    o=[]
    for h in ('Matutinum','Laudes'):
        o.append(h[0]+':'+cls((hymn(D,h) or [''])[0].replace('<br>',' ')))
    for h in ('Laudes','Tertia','Sexta','Nona'):
        p=part(D,h)
        if p: o.append(h[0]+':'+'/'.join(cls(x) if x else '-' for x in p))
    print(d[5:],t.split('~')[0][:38],'|',' '.join(o))
