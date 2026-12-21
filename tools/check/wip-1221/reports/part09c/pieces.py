# for every feast page: is each printed piece (antiphon, chapter, hymn strophe, responsory, versicle, prayer, lesson) on the site's day (that day's Hours + Vespers/Compline of the eve)?
import pickle,re,sys
from L import *
segs=pickle.load(open('segs.pkl','rb'))
K={1:'sabaudia',2:'benefactis',3:'andreae apostoli',4:'a vercellis',5:'xaverii',6:'barbarae',7:'nicolai ep',8:'ordinatio s. ambrosii',10:'conceptio immaculata',11:'lauretanae',13:'luciae',14:'octava conceptionis',15:'sebastiani maggi',19:'exspectatio partus',20:'sylensis',21:'thomae apostoli',22:'mancini',23:'stephani protom',24:'ioannis apostoli et ev',25:'ss. innocentium mm',26:'thomae ep. et mart',27:'silvestri',29:'octava s. stephani',30:'octava s. ioannis',33:'octava ss. innocentium',34:'gundisalvi',35:'hilarii',36:'nominis iesu',37:'quinzanis',38:'antonii abbatis',39:'romana s. petri',40:'andreae a peschiera',41:'fabiani',42:'agnetis virg. et mart',43:'s. vincentii mart',44:'raymundi',45:'marcolini',46:'conversio s. pauli',47:'margaritae de hung',48:'chrysostomi',49:'translatio s. thomae aq',50:'salesii',52:'martinae',54:'nolasco',55:'ignatii ep',56:'purificatio',57:'blasii',58:'corsini',59:'agathae',60:'dorotheae',61:'romualdi',62:'de matha',63:'scammacca',64:'scholasticae',65:'desponsatio b',66:'reginaldi',67:'catharinae de ric',68:'iordani saxonis',69:'gregorii papae x',70:'septem confess',71:'ripafracta',72:'alvari',74:'aimonis',75:'antiochena',76:'petri damiani',77:'matthiae',78:'constantii',79:'villanae',80:'christophori a med',81:'susonis',82:'casimiri',83:'a pisis',84:'NONE',85:'ioannis de deo',86:'francis cae romanae|franciscae romanae',87:'de ieremia',88:'gregorii magni',90:'patritii',91:'sibyllinae',92:'s. ioseph conf. sponsi b',93:'benedicti abb',94:'sansedoni',95:'gabrielis arch',96:'annuntiatio b',99:'francisci de paula',100:'stigmat',101:'s. ambrosii ep',102:'ferrerii',103:'pavonii',104:'neyrot',105:'leonis magni',106:'de castello',107:'gonzalez',108:'hermenegildi',109:'gambacurtae',110:'monte politiano',111:'bartholomaei mart',112:'georgii',113:'coronae spineae',114:'marci evang',115:'dominici et gregorii',116:'octava s. agnetis',117:'pauli a cruce',118:'s. catharinae senensis virg',119:'philippi et iacobi',120:'athanasii',121:'inventio s',122:'monicae',123:'pii quinti',124:'ante portam',126:'octava s. catharinae senensis',127:'apparitio s. mich',128:'nazianzeni',129:'antonini ep',130:'stanislai',131:'lusitania',133:'alberti a berg',134:'aegidii conf',135:'conversio s. augustini',136:'nepomuceni',137:'abellon',139:'venantii',140:'petri caelestini',141:'columbae',142:'bernardini',143:'servatii',144:'grignon|montfort',145:'auxilium christ',146:'translatio s. p. n. dom',147:'philippi neri',148:'petri sanz',149:'mariae bartholomaeae',150:'guillelmi',151:'salomonii',152:'navarrete',153:'sadoc',154:'translatio s. petri mart',155:'caraccioli',156:'norberti',157:'angelae',158:'dianae',159:'ioannis dominici',160:'barnabae'}
T={d:na((day(d).get('t') or [''])[0]) for d in dates()}
def nn(s): return re.sub(r'[^a-z]','',na(s))
def text(d):
    D=day(d); p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1)); s=''
    for h in HR: s+=nn(hour(D,h))
    if p>='2026-11-01':
        P=day(p)
        for h in ('Vespera','Completorium'): s+=nn(hour(P,h))
    return s
def kind(t):
    if re.match(r'(Aña|Super Psalmos Aña|Ad (Magnif|Bened)[a-z]* Aña|\d\. )',t): return 'ANT'
    if re.match(r'(R|K|Rv|R̄|℟)\W* ?[ivx]*\.',t): return 'RESP'
    if re.match(r'[A-ZÆŒ]{2,}',t): return 'HYM' if len(t)<230 and ':' not in t[:60] and len(t)>60 and re.search(r', [A-ZÆ]|[a-z] [A-ZÆ][a-z]',t) else 'TXT'
    if re.match(r'(V|Y|F|X|℣)\W* ',t): return 'VERS'
    return ''
def probe(t):
    t=re.sub(r'^(Super Psalmos Aña\.?|Ad (Magnificat|Benedictus)[^A]{0,40}Aña\.?|Aña\.?|\d\.|[RKX℟v̄Ṙ]+\W* ?[ivx]*\.|[VYFX℣]\W* )\s*','',t)
    t=re.split(r' Psalm(us|i) | T\. P\.',t)[0]
    return nn(t)
def has(p,s):
    if len(p)<12: return True
    c=[p[i:i+14] for i in range(0,min(len(p)-13,90),7)] or [p[:14]]
    return sum(x in s for x in c)>=max(1,len(c)*0.34)
if __name__=='__main__':
    sel=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='all' else sorted(K)
    for i in sel:
        ds=[d for d,t in T.items() if any(k in t for k in K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
        ds=[d for d in ds if d>='2026-12-21'] or ds
        if i==84: ds=['2027-03-07']
        if not ds: print('##',i,segs[i][0],segs[i][1][:50],'NO DAY'); continue
        d=ds[0]; s=text(d); miss=[]; tot=0
        for n,t in segs[i][2]:
            k=kind(t)
            if not k or k=='TXT' and len(t)<40: continue
            tot+=1
            if not has(probe(t),s): miss.append((n,k,t[:95]))
        print('##',i,segs[i][0],segs[i][1][:46],(segs[i][2][0][1] if segs[i][2] else '')[:26],'->',d,'pieces',tot,'missing',len(miss))
        for m in miss[:60]: print('     ',*m)
