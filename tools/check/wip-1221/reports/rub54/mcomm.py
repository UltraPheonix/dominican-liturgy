from memfer import *
from collections import defaultdict
T={}
def K(s): return nk(s).replace('ant ','',1)[:26]
A={
'CONF':{'v1':'Confessor Domini','v2':'Similabo eum viro','l':'Euge serve bone et fidelis','V1':'Amavit eum','VL':'Iustus germinabit',
  'Lv1':[('Similabo eum viro','Amavit eum'),('Domine quinque talenta','Iustum deduxit'),('Ecce vere Israelita','Iustus ut palma')],
  'Lv2':[('Confessor Domini','Amavit eum'),('Iste Sanctus digne','Iustum deduxit'),('Ecce vere Israelita','Iustus ut palma')],
  'Ll':[('Beatus ille servus','Iustus ut palma'),('Fidelis servus et prud','Iustum deduxit'),('Serve bone et fidelis','Amavit eum')]},
'MART':{'v1':'?','v2':'?','l':'?',
  'Lv1':[('Iste est','Gloria et honore'),('','Posuisti Domine super'),('','Magna est gloria')],
  'Lv2':[('Hic est','Gloria et honore'),('Laetabitur iustus','Posuisti Domine super'),('Qui mihi ministrat','Magna est gloria')],
  'Ll':[('Qui sequitur me','Magna est gloria'),('Si quis','Posuisti Domine super'),('Volo Pater','Gloria et honore')]},
'MMS':{'v1':'Gaudent in caelis','v2':'Absterget','l':'?',
  'Lv1':[('Absterget','Laetamini in Domino'),('Iustorum autem','Exsultent iusti'),('Martyres Domini','Iusti autem')],
  'Lv2':[('Gaudent in caelis','Laetamini in Domino'),('Hi sunt qui venerunt','Exsultent iusti'),('Martyres Domini','Iusti autem')],
  'Ll':[('Cum palma','Iusti autem'),('Corpora Sanctorum','Exsultent iusti'),('Martyrum chorus','Laetamini')]},
'VIRG':{'v1':'Ista est Virgo sapiens','v2':'Accinxit','l':'?',
  'Lv1':[('Accinxit','Diffusa'),('Haec est Virgo sapiens et una','Specie tua'),('Media nocte','Adiuvabit')],
  'Lv2':[('Ista est','Diffusa'),('Veniente Sponso','Specie tua'),('Media nocte','Adiuvabit')],
  'Ll':[('Haec est Virgo sapiens quam','Adiuvabit'),('Veni sponsa','Specie tua'),('Tunc surrexerunt','Diffusa')]},
}
if __name__=='__main__':
    # collect antiphons for all sanctoral memoriae
    c=defaultdict(list)
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        for h in('Laudes','Vespera'):
            for hd,a,v,r,cc,ls in memo(x,h):
                if a and re.search(r'Memoria (de )?(S\.|SS\.|B\.|BB\.|Impress|Sept)',hd): c[(h[:4],nk(a[0]).replace('ant ','',1)[:40],nk(v[0])[2:40])].append((str(d)[2:],hd[8:40]))
    for k,v in sorted(c.items()): print(k,len(v),v[:3])
