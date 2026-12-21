import re,os,json,datetime
from hom import na,MO
from added import PG,date,rows,ty
import collections
c=json.load(open('/tmp/qc/part/list_54c.json')); d=json.load(open('/tmp/qc/part/list_54d.json'))
V={}
for l in open('v_all.txt'):
    f=l.rstrip('\n').split('\t')
    if len(f)>=3 and f[0] not in V: V[f[0]]=f[1:]+['']*(4-len(f))
def bp(n):
    x=PG.get(n,'')
    for m in re.finditer(r'\[Page\][^\[]*',x[:400]):
        k=re.findall(r'(?<![\d*])(\d{3,4}|\d{1,3}\*)(?!\d)',m.group(0))
        if k: return k[-1] if len(k)==1 else max(k,key=len)
    return '?'
def w8(t): return ' '.join(re.sub(r'- ','',t).split()[:8])
L=[]; cnt=collections.Counter()
for nm,lst in (('c',c),('d',d)):
    for i,r in enumerate(lst):
        v=V.get('%s%d'%(nm,i))
        if not v: v=['?','not-checked','']
        cnt[v[1]]+=1
        L.append('p. %s (pdf %s) [list_54%s #%d]\t%s\t%s\t%s\t%s'%(bp(r['p']),r['p'],nm,i,w8(r['t']),v[0],v[1],v[2]))
print(sum(cnt.values()),dict(cnt)); print([l for l in L if '\tnot-checked' in l or '\t?\t' in l][:9])
# ---- added rubrics
inlist={(r['p'],na(re.sub('- ','',r['t']))[:28].strip()) for r in c+d}
OV={(12,31):(12,31)}
mv={(3,7):'2027-03-08',(3,25):'2027-04-06',(4,1):'2027-02-04',(4,30):'2027-04-30'}
S={}
def site(k):
    ds=mv.get(k) or '%d-%02d-%02d'%((2026 if k[0]==12 and k[1]>=21 else 2027,)+k)
    if ds not in S:
        f='d/%s.txt'%ds; S[ds]=open(f).readline()[6:].strip() if os.path.exists(f) else ''
    return ds,S[ds]
# name of the feast in the book at that date
def head(n,k):
    for q in (n,n-1,n-2,n-3,n-4,n-5,n-6,n-7,n-8,n-9,n-10):
        x=PG.get(q,'')
        for m in re.finditer(r'(?:Die|DIE)\s+(\d+)\s+([A-Z][a-z]+)([^\[]{0,90}(?:\[(?:Text|Sect)\][^\[]{0,60}){0,3})',x):
            mo=MO.get(na(m.group(2)).strip())
            if mo and (mo,int(m.group(1)))==k: return m.group(3)
    return ''
stop=set('duplex totum classis semiduplex vesperas oratio lectiones lectio martyris confessoris virginis sancti beati pontificis papae episcopi sanctae festo nocturno sociorum ordinis praed apostoli'.split())
def same(h,t):
    a={w[:5] for w in na(h).split() if len(w)>4 and w not in stop}; b={w[:5] for w in na(t.split('~')[0]).split() if len(w)>4}
    return bool(a&b)
hom=collections.defaultdict(list)
for l in open('hom.txt'):
    m=re.match(r'(OK|XX)\s+(\d+) (\S+) \| ([^|]*)',l)
    if m: hom[int(m.group(2))].append((m.group(1),m.group(3),m.group(4).strip()))
BR=[(1880,r'Super Psalmos|unius Virginis, pag. 110','22 Nov 2027 Vespers: report A3'),(1879,r'Homilia','22 Nov 2027: report A2'),(1881,r'Scriptura curr','23 Nov 2027: report A4'),(1883,r'unius Martyris, pag. 51|Super Ps','23 Nov 2027 Vespers: report A5'),(1054,r'ceteris ut in ij Vesperis','6 Dec 2027 Vespers: report A6'),
(1432,r'Scriptura curr|currenti','26 June 2027: report A7'),(1382,r'Trinitatem|TRINITATEM|Completorium et ad Horas','24 May 2027: report A10 (also rub54 no. 1)'),(1703,r'Horas minores|Completorium','25 Sept 2027: report A10 (also rub54 no. 1)'),(1686,r'fine Hymn|Strop','15 Sept 2027: report A1 (also rub54 no. 12)'),(1675,r'Stroph|fine Hymni','14, 15 Sept 2027: report A1 (also rub54 no. 12)'),
(1140,r'Prosa','1 Feb 2027 Vespers: report A13'),(1430,r'Zachar|Ultima verba|omittuntur','24 June 2027 Lauds: report B1'),(1553,r'Justus ut palma|aliquo Confessore','7, 9 Aug 2027 Lauds: report B4'),(1483,r'Capitula','6 July 2027 Terce, Sext, None: report A16 (also rub54 no. 14)'),(1129,r'XXXX',''),(1175,r'Capitula, R','12 Feb 2027: report A17'),(1322,r'XXXX','')]
T2=[]; ac=collections.Counter(); seen=set()
how={'hom':'hom.py: Gospel of lesson vij (iij in Paschaltide) compared','mem':'memo.py: the Memoria is there at the Hours named','lec1':'src1.py: source of each I-Nocturn lesson and RR.','pasch':'Paschaltide: division of lessons, Alleluia, one Nocturn (mat.py)','hor':'hp.py, tab.py: psalms of Compline and the Hours','vers':'versn2.py','cap':'lh.py: chapters and RR. of the Hours','ps':'v2.py, vp.py, mat.py: psalms and antiphon of the Hour','hym':'pv.py, hyl.py: last strophes','or':'read: prayer the same at Lauds, Hours, Vespers','gos':'not compared here; rub54 no. 26 tested the Pretiosa Gospels','other':'prop.py/prop3.py: the text referred to is on the day'}
for n,x in rows:
    if x.startswith('…') : continue
    k=(n,na(re.sub('- ','',x))[:28].strip())
    if k in inlist or k in seen: continue
    seen.add(k)
    t=next((a for a,p in ty if re.search(p,x)),'other'); dt=date(n,x)
    acc=re.search(r'(?i)^(Mihi autem abs|Mihi abs|Fratres, Mihi|Multi dicunt|Die 30 Jun|Ita et Paulus|Hinc est enim|Dic nobis|Dicant item|Ne quis|Abyssus|Quid, nisi|Bene fund|Vidi supra|Sic psalmum|Fiant aures|Amen, amen|Propter quod|dicitur: Ave|DIE INFRA|IN COMMEM|Nisi|Dicant|P\.<|None D|In carne|Grátia super)',x)
    if acc: v,e,g='not-a-rubric','text or heading','-'
    elif n>=2046: v,e,g='not-checked','not on a day of the Office: Office of the Dead, grace at table, sacraments, prayers for the dying, index, supplement','-'
    elif n>1905:
        g='Commons (used through the year)'
        if re.search('plures Memorias|Versiculi autem hoc ordine',x): v,e='not-checked','the day pages use it on 17 or more days; tested by rub54 (nos. 17-19), which finds it broken'
        else: v,e='ok',how[t]+' (tested on the days that use this Common, not line by line)'
    else:
        if dt is None: v,e,g='not-checked','no date found','-'
        else:
            ds,ti=site(dt); h=head(n,dt); g='%s: %s'%(ds,ti[:46])
            b=next((z for z in BR if z[0]==n and re.search(z[1],x)),None)
            if b: v,e,g='BROKEN',b[2],b[2].split(':')[0]
            elif t=='cond': v,e='none-in-range','a condition not met in 2026-27, or only where the feast has a higher rank'
            elif h and not same(h,ti): v,e='none-in-range','in 2027 the feast is moved, or has only a Memoria (its Memoria tested by memo.py)'
            elif t=='gos': v,e='not-checked',how[t]
            else: v,e='ok',how[t]
    ac[v]+=1
    T2.append('p. %s (pdf %s) [added]\t%s\t%s\t%s\t%s'%(bp(n),n,w8(x),g,v,e))

MAN=[
('p. 1610 (pdf 1686)','V. Qui passus es coram Vírgine María. — In fine Hymnorum','15 Sept 2027 Prime, Terce, Sext, None','BROKEN','image; report A1'),
('p. 1803 (pdf 1879)','Homilia in Evangelium Símile erit regnum cælórum decem virgínibus','22 Nov 2027 Matins','BROKEN','image; report A2'),
('p. 1805 (pdf 1881)','Lectiones de Scriptura currenti cum suis RR. de Tempore','23 Nov 2027 (and 2026) Matins','BROKEN','image; report A4'),
('p. 1356 (pdf 1432)','Lectiones de Scriptura currenti, cum suis RR.','26 June 2027 Matins','BROKEN','image; report A7'),
('p. 971 (pdf 1045)','S. Francisci Xaverii: no I Nocturn printed','3 Dec 2027 (and 2026) Matins','BROKEN','image; report A8'),
('p. 1327 (pdf 1405)','BB. Dianæ etc.: no I Nocturn printed; "Omnia de Communi"','9 June 2027 Matins','not-checked','image seen; doubtful which rubric wins; report A9'),
('p. 1627 (pdf 1703)','Ad Completorium et ad Horas minores Psalmi cum suis Antiphonis','25 Sept 2027 Prime-None','BROKEN','image; report A10 (also rub54 no. 1)'),
('p. 1448 (pdf 1524)','Super Psalmos Ant. O beáte Jacóbe ... Ad Magnificat Ant. O lux','24 July 2027 Vespers','BROKEN','image; report A14'),
('p. 975 (pdf 1049)','Ad Magnificat Ant. O Pastor ætérne','5 Dec 2027 (and 2026) Vespers, Memoria','BROKEN','image; report A15'),
('p. 995 (pdf 1069)','Ad Magnificat Ant. In tua patiéntia','12 Dec 2027 (and 2026) Vespers, Memoria','BROKEN','image; report A15'),
('p. 1407 (pdf 1483)','Capitula, RR. et VV. de Comm. Apostolorum p. 38*','6 July 2027 Terce, Sext, None','BROKEN','image; report A16 (also rub54 no. 14)'),
('p. 1243 (pdf 1321)','V. Oráte pro nobis beáti Domínice et Gregóri, allelúia','25, 26 Apr 2027 Vespers, Memoria','BROKEN','image; report B6'),
('p. 1304 (pdf 1382)','POST TRINITATEM ... (Alleluia left out)','23 May 2027 Vespers, Memoria','BROKEN','image; report B5'),
('pdf 2129','MUTANDA ET CORRIGENDA (whole page)','17, 18 Apr, 3, 4 July, 7 Nov 2027','BROKEN','image; report B3'),
]
for z in MAN: T2.append('%s [added]\t%s\t%s\t%s\t%s'%z); ac[z[3]]+=1
T2=[x for x in T2 if not re.search(r'pdf 1320\).*Litaniæ in Choro',x)]+['p. 1242 (pdf 1320) [added]\tLitaniæ in Choro dicendæ sunt ante Missam conventualem\t25 Apr 2027\tBROKEN\tsee c124, report B2']
T2=[re.sub(r'\tok\tprop.py.*','\tnone-in-range\tEaster is on 28 March',x) if 'Si Litaniæ occurrant' in x else x for x in T2]
T2=[re.sub(r'\tok\tprop.py.*','\tnot-a-rubric\theading',x) if 'NISI ALITER NOTETUR' in x else x for x in T2]
ac=collections.Counter(x.split('\t')[3] for x in T2)
print(sum(ac.values()),dict(ac))
open('ledger.tsv','w').write('page\trubric (first words)\tdays governed\tverdict\thow checked or evidence\n'+'\n'.join(L+T2)+'\n')
