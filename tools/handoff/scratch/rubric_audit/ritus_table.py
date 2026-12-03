# Build the Ritus servandus table rows for rubric_audit.md from paras.tsv + ordorefs.txt + manual verdicts.
import re, collections
R='/home/claude/dominican-liturgy/'
paras=[l.rstrip('\n').split('\t') for l in open(R+'tools/handoff/scratch/rubric_audit/paras.tsv',encoding='utf8')]
refs=collections.defaultdict(list); cur=None
for l in open('/tmp/ra/ordorefs.txt',encoding='utf8'):
    if l.startswith('## '): cur=l[3:].strip()
    elif cur:
        m=re.match(r'\s+ORDO\.(\w+)(?:\.(lines|adv))?',l); refs[cur].append(m.group(1) if m else '?')
PAGEFIX={'praeparatio-i-1':'26','modus-p-1':'28','modus-i-2':'28','modus-i-3':'28','modus-ii-2':'29','modus-iii-3':'30','modus-vi-2':'31','modus-vii-3':'31','modus-ix-4':'32','modus-xi-3':'34','modus-xi-4':'34','modus-xii-2':'35','modus-xii-3':'35','modus-xiii-1':'35','modus-xiv-3':'36','modus-xv-1':'36','modus-xv-3':'37','varia-v-1':'39','communio-p-1':'45'}
MAN={
'praeparatio-i-1':('N.A.','','confession and prayers before Mass (personal)'),
'praeparatio-ii-1':('N.A.','','sacristy: reading the Mass, washing the hands'),
'praeparatio-ii-2':('N.A.','','preparing the chalice in the sacristy (the site\'s "Praeparatio calicis" follows ii-8/9 at the altar)'),
'praeparatio-ii-3':('NOT IMPL.','vesting prayers only in data/rubtext.js (the rubrics page)','vesting prayers (Impone, Dealba, Praecinge) are not on the Mass page; optional (they are said privately in the sacristy)'),
'praeparatio-ii-4':('NOT IMPL.','as ii-3',''),'praeparatio-ii-5':('NOT IMPL.','as ii-3',''),
'praeparatio-ii-6':('N.A.','','going to the altar'),'praeparatio-ii-7':('N.A.','','reverence on the way'),
'modus-p-1':('N.A.','','note on the Missal\'s lettering'),
'modus-vii-1':('OK','data/ordo.js offerDial (Dominus vobiscum, Oremus); not cited by ref',''),
'varia-i-3':('OK','ordo.js genuflexion directions (Et incarnatus, Verbum caro, etc.)',''),
'varia-ii-1':('N.A.','','advice to avoid Mass before the exposed Sacrament'),
'varia-ii-2':('NOT IMPL.','mrank.js day() has no exposition case','on days of exposition outside its feast the solemn Mass is of the Blessed Sacrament (or a memoria in the Mass of the day); the page offers the "exp" circumstance for ceremonies only'),
'varia-ii-11':('OK','ordo.js tab/exp lines at the Low form',''),
'varia-v-1':('OK','ordo.js "in a clear and audible voice" / "secretly" directions (foot, Offertory, Canon)',''),
'varia-v-2':('OK','as varia-v-1',''),
'varia-vi-1':('N.A.','','server\'s dress and bearing'),'varia-vi-2':('N.A.','','server prepares the altar'),
'varia-vi-3':('OK','ordo.js chalice section: the server says "Benedicite" (if !req)',''),'varia-vi-9':('N.A.','','server\'s attention'),
'ministri-i-1':('N.A.','','vesting of the ministers'),'ministri-i-2':('N.A.','','acolytes prepare the altar'),
'ministri-i-3':('NOT IMPL.','','number of candles by the day (2 at votives/Simplex, 4 Sundays and Doubles, 6 at great solemnities): no direction on the Conventual/Solemn page; easy to add as one rubric line by rank'),
'ministri-ii-4':('OK (link)','processions.html; RULINGS 2 Dec night: the Mass page links the Processions page on days with a procession','the Sunday procession after the Asperges itself is not on the Mass page'),
'ministri-xi-3':('N.A.','','incensing relics/images on the altar'),
'ministri-xii-2':('OK','ordo.js Orate fratres line',''),
'communio-p-1':('N.A.','','tabernacle and pyx'),'communio-p-2':('N.A.','','chapter exhortation'),'communio-p-3':('N.A.','','number of hosts'),
'communio-p-4':('N.A.','','hosts to be consecrated'),
'communio-p-5':('OK','ordo.js commConv (Communion of the brethren in the convent), Conventual form; data/friars.js',''),
'communio-p-6':('OK','ordo.js commConv: Confiteor, Misereatur, absolution',''),
'communio-p-7':('OK','ordo.js commConv',''),'communio-p-8':('OK','ordo.js commConv',''),'communio-p-9':('OK','ordo.js commConv (the communion cloth)',''),
'communio-p-10':('OK','ordo.js commConv/commSimple',''),
'communio-p-11':('OK','ordo.js: no blessing after Communion within Mass (Mass continues)',''),
'communio-p-12':('N.A.','','outsiders; Communion after Mass'),'communio-p-13':('N.A.','','remaining hosts'),
'communio-p-14':('N.A.','','ablution wine (custom)'),'communio-p-15':('N.A.','',''),'communio-p-16':('N.A.','',''),
'communio-p-17':('NOT IMPL.','no code marks the general-Communion days','the friars\' Communion days (Sundays of Advent and Lent, Christmas, ... feasts of Our Lady, All Saints, St Dominic and the Saints of the Order): the Conventual page could show the Communion of the brethren on these days only'),
'communio-p-18':('N.A.','',''),
}
rows=[]; cnt=collections.Counter()
for i,pg,la,en in paras:
    if not re.match(r'(praeparatio|modus|varia|ministri|communio)-',i): continue
    pg=PAGEFIX.get(i,pg)
    if i in MAN: v,ev,note=MAN[i]
    elif i in refs:
        secs=sorted(set(refs[i])); v='OK'; ev='data/ordo.js %s (%d direction%s cite it)'%(', '.join(secs),len(refs[i]),'' if len(refs[i])==1 else 's'); note=''
    else: v,ev,note='?','','NOT CLASSIFIED'
    cnt[v.split(' ')[0]]+=1
    rows.append('| %s | %s | %s | %s | %s |'%(i,pg,v,ev,note))
print('\n'.join(rows)); print(cnt)
