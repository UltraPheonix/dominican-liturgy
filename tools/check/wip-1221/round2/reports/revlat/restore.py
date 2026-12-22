"""builds la_restore.json and la_additions_en.json and proves them on /tmp/wt-a with la_additions applied (in memory)"""
import json,re,sys,datetime
sys.path[:0]=['w']
from a import I,cell
ADD=json.load(open('la_additions.json')); ALA='\nEt álibi :'; AEN='\nAnd elsewhere, '
# ---------- English of the entries set in by la_fixes (moved) and la_additions
Z="At Cremona in Insubria, Saint Anthony Mary Zaccaria, Confessor, Founder of the Clerks Regular of Saint Paul and of the Angelic Virgins: whom, distinguished for all virtues and miracles, Leo the Thirteenth enrolled among the Saints. His body is venerated at Milan in the Church of Saint Barnabas. A double feast."
TK="In eastern Tonkin, the blessed Martyrs Ignatius Delgado and Dominic Henares, Bishops, of the Order of Preachers. Who, when the tyrant Minh Mang stirred up persecution, were condemned to lose their heads: the former, however, before he could be dragged to the last punishment, died, worn out by sickness and troubles. In the same persecution there suffered twenty-four other Martyrs: of whom nine professed the Institute of the Friars Preachers, and eight the Third Order of our holy Father Dominic. A double feast."
RC="At Nuremberg in Germany, blessed Raymund of Capua. Who was confessor to Saint Catherine of Siena: and soon after, made Master General of the Order, devoted himself with all zeal even until death to restoring religious discipline among his own, and to defending the Apostolic authority. A double feast."
AB="At Aix in Provence, blessed Andrew Abellon, Confessor, of the Order of Preachers, distinguished for his preaching of the divine word and his zeal for regular discipline: who after his death was renowned for miracles. A double feast."
GM="In the village of Saint-Laurent-sur-Sèvre, in the diocese of Luçon, blessed Louis Mary Grignion de Montfort, Confessor, of the Third Order of Penance of Saint Dominic; founder of the twin Congregation of the Missionaries of the Society of Mary and of the Daughters called of Wisdom: whom, renowned for virtues and miracles, Pope Leo the Thirteenth enrolled in the list of the Blessed. A double feast."
FC="At Fuzhou, a city of the empire of the Chinese, five blessed Martyrs of the Order of Preachers, Peter Sanz, Bishop of Mauricastrum and Vicar Apostolic of the Province of Fujian, Francis Serrano, Bishop elect of Tipasa, John Alcober, Joachim Royo and Francis Diaz. After immense labours undergone in spreading and defending the faith; after long imprisonment and countless dire torments: Peter by the cutting off of his head, and the others by having their throats stopped or strangled, attained the palm of triumph. A double feast."
DI="At Bologna in Emilia, blessed Diana d'Andalò, Virgin, of the Order of Preachers. Who, while still living in the world, made the vow of virginity and religion in the hands of the holy Patriarch Dominic; and after his death, having bravely overcome the most grievous assaults of her family, founded the Monastery of Saint Agnes at that city, in which she lived most holily for thirteen years: and after death was renowned for miracles. In the same place, the blessed Virgins of the same Order, Cecilia and Amata. Who were received to the habit and profession by Saint Dominic himself in the Roman Monastery of Saint Sixtus; and afterwards were sent to Bologna by Pope Honorius the Third: and as there they were the companions and helpers of blessed Diana in ordering the Monastery of Saint Agnes duly and holily, so also after death, sharing a tomb with her, they gloriously rested. A double feast."
IN="At Rome, blessed Innocent the Fifth, Pope, formerly Brother Peter of Tarentaise of the Order of Preachers: excelling in learning and holiness. Who, Archbishop of Lyons, then Cardinal Bishop of Ostia; and at last Supreme Pontiff: laboured with gentle prudence to guard the freedom of the Church and the concord of Christians. In life and after death he was renowned for many miracles. A double feast."
JV="At Montpellier in Gallia Narbonensis, the birthday of blessed John of Vercelli, sixth Master of the Order of Preachers: distinguished for learning and virtues. Who both restored sacred discipline in his houses: and, as arbiter of peace, in the name and by the authority of the Roman Pontiff, laboured untiringly to reconcile kings and cities. A double feast."
def first(d): return cell('1909',d)[2].split('\n')[2]
AE=[]
def pre(ds,t):
    for d in ds:
        if d in I['1909']:
            L=cell('1909',d)[2].split('\n'); k=next(i for i,l in enumerate(L[2:],2) if not l.startswith(('⟦','<')) and len(l)>250 or 'in preparation' in l); f=L[k]
            q='\n'+f[:60]; AE.append(dict(office='1909',dates=[d],hour='Prima',en_old=q,en_new='\n'+t+' '+f[:60]))
pre(['2027-07-04'],Z); pre(['2027-07-10'],TK); pre(['2027-10-04'],RC); pre(['2027-05-16'],AB); pre(['2027-05-22'],GM); pre(['2027-05-26'],FC); pre(['2027-06-08'],DI); pre(['2027-06-22'],"On Mount Ararat, the passion of ten thousand holy martyrs, who were crucified. A double feast."); pre(['2026-12-01','2027-12-01'],JV)
def sub(ds,o,n):
    for d in ds: AE.append(dict(office='1909',dates=[d],hour='Prima',en_old=o,en_new=n))
sub(['2027-06-21'],"\nOn Mount Ararat, the passion of ten thousand holy martyrs, who were crucified. A double feast. ","\n"+IN+" ")
sub(['2027-10-14'],"of the stricter observance. A double feast. At Rome","of the stricter observance. A wholly double feast. At Rome")
sub(['2026-11-14','2027-11-14'],"for various miracles. A double feast. On the","for various miracles. A wholly double feast. On the")
sub(['2026-12-01','2027-12-01'],"gave back her spirit. A simple feast. In Africa","gave back her spirit. Commemoration. In Africa")
sub(['2027-10-04'],"the pirate Manucha. A simple feast. ","the pirate Manucha. Commemoration. ")
R=[]; M9='Martyrologium O.P. 1890'; EL='Elogia recentiora Ordinis Fratrum Prædicatorum Martyrologio addenda (bound with the Martyrology of 1890)'
def days(of,feast):
    out=[]
    for d in I[of]:
        t=datetime.date.fromisoformat(d)+datetime.timedelta(1)
        if t.strftime('%m-%d')==feast: out.append(d)
    return out
def rec(of,dates,old,new,eo,en,book,page,kind,note='',lines=None,seen=True):
    R.append(dict(office=of,dates=dates,hour='Prima',old=old,new=new,en=lines or [],en_old=eo,en_new=en,book=book,page=page,verdict=kind,seen=seen,note=note))
N=lambda x:'<n>%s</n>'%x
def after(feast,L,book,page,kind):
    """lines after the paragraph: L=[(la,en)]"""
    la=''.join('\n'+N(a) for a,b in L); e=''.join('\n'+N(b) for a,b in L)
    rec('1909',days('1909',feast),ALA,la+ALA,AEN,e+AEN,book,page,kind,lines=[N(b) for a,b in L])
def top(d,L,book,page,kind,note=''):
    """lines directly after the line of the day and the moon"""
    a,b=cell('1909',d)[1].split('\n')[1],cell('1909',d)[2].split('\n')[1]
    rec('1909',[d],'\n'+a+'\n','\n'+a+'\n'+''.join(x+'\n' for x,y in L),'\n'+b+'\n','\n'+b+'\n'+''.join(y+'\n' for x,y in L),book,page,kind,note,lines=[y for x,y in L])
# ---------- 1. the notices "Sabbato ..."
SB=[(['2027-08-14'],['2027-08-21'],'p. 175 (IA pdf 188)','Sabbato ante Dominicam infra Octavam Assumptionis beatæ Mariæ Virginis, post pronuntiationem Lunæ legitur quod sequitur :','In Judæa : sancti Jóachim patris beatíssimæ Vírginis genitrícis Dei Maríæ, cujus natális est tértio décimo Kaléndas Aprílis. Festum totum Duplex.','22 August 2027 is a Sunday and the octave day: Breviary 1909, Rubr. gen. (vol. 1 pdf 58): "Si tamen dies octava Assumptionis B. Mariæ Virg. in Dominica evenerit, in ea festum S. Joachim celebretur"'),
(['2027-09-07'],['2027-09-11'],'p. 197 (IA pdf 209)','Sabbato ante Dominicam infra Octavam Nativitatis beatæ Virginis, post pronuntiationem Lunæ legitur quod sequitur :','Solémnitas sanctíssimi Nóminis Maríæ : quam Innocéntius Undécimus, Póntifex Máximus, ob insígnem victóriam ejúsdem Vírginis præsídio de Turcis Viénnæ in Austria reportátam, celebrári jussit. Festum totum Duplex.','Sunday 12 September 2027'),
(['2027-09-30'],['2027-10-02'],'p. 215 (IA pdf 227)','Sabbato ante Dominicam primam Octobris, post pronuntiationem Lunæ, legitur :',None,'Sunday 3 October 2027'),
([],['2026-11-07','2027-11-13'],'p. 243 (IA pdf 253)','Sabbato ante Dominicam II. Novembris, post pronuntiationem Lunæ, legitur :','Festum Patrocínii beatíssimæ semper vírginis Maríæ. Festum totum Duplex.','Sundays 8 November 2026 and 14 November 2027; printed after the entry of 6 November, taken out there by la_fixes')]
for wrong,right,pg,rub,txt,why in SB:
    if wrong:
        t=cell('1909',wrong[0]); m=re.search(r' Sabbato ante Dominicam[^\n]*',t[1]).group(0); e=re.search(r' On the Saturday before[^\n]*',t[2]).group(0)
        if txt is None: txt=m.split('legitur : ',1)[1]
        rec('1909',wrong,m+ALA,ALA,e+AEN,AEN,M9,pg,'taken from the wrong day',why)
        er,ee=e.strip().split(' is read: ',1); er+=' is read:'
    else: er,ee='On the Saturday before the second Sunday of November, after the announcing of the Moon, the following is read:','The Feast of the Patronage of the most blessed Mary ever Virgin. A wholly double feast.'
    for d in right: top(d,[(N('☞ '+rub),N('☞ '+er)),(txt,ee)],M9,pg,'set on its right day',why)
# ---------- 2. the side notes
S=[('01-27','p. 19',[('Alias Reatrii.','Otherwise: Reatrius.')]),('01-29','p. 21',[('Ejus natalis est Lugduni quinto Kalendas Januarii.','His birthday is at Lyons on the fifth of the Kalends of January.')]),
('01-31','p. 23',[('Obdormivit Octavo Kalendas Januarii.','He fell asleep on the eighth of the Kalends of January.')]),('02-03','p. 26',[('Suecos','The Swedes')]),('02-08','p. 29',[('Quintæ','Quinta')]),
('02-21','p. 39',[('Olim xvi Kal. Martii celebr.','Formerly kept on the sixteenth of the Kalends of March.')]),('02-25','p. 42',[('Alias Quarti.','Otherwise: the Fourth.')]),('03-04','p. 47',[('Alias in persecutione Valeriani.','Otherwise: in the persecution of Valerian.')]),
('03-09','p. 50',[('Alias in rigens stagnum missi.','Otherwise: cast into a freezing pool.')]),('03-18','p. 57',[('Alias Frigdiani.','Otherwise: Frigdian.')]),('03-25','p. 61',[('Pronuntiatis his verbis, prosternant se Fratres, et facto signo a Prælato surgant.','When these words have been pronounced, let the Friars prostrate themselves, and, when the Prelate has given the sign, let them rise.')]),
('03-31','p. 65',[('Hujus meminit Amos 7. 10.','Of him Amos makes mention, 7. 10.'),('Ozias.','Ozias.')]),('04-03','p. 67',[('Antea Kalend. Aprilis celebr.','Formerly kept on the Kalends of April.')]),('04-16','p. 77',[('xviii Kalendas Maii antea celebr.','Formerly kept on the eighteenth of the Kalends of May.')]),
('04-18','p. 79',[('Alias Messappiæ.','Otherwise: at Messappia.')]),('05-05','p. 93',[('Alias Leocátæ','Otherwise: at Leocata')]),('05-11','p. 97-98',[('Natalis est Octavo Idus Maii.','His birthday is on the eighth of the Ides of May.'),('Alias restituit','Otherwise: restored')]),
('05-19','p. 104',[('Filiæ S. Pudentis','The daughter of S. Pudens')]),('05-22','p. 106',[('Ejus festum tertio Idus Maii antea celebr.','His feast was formerly kept on the third of the Ides of May.')]),('05-29','p. 112',[('In vita S. Ambrosii.','In the Life of S. Ambrose.')]),
('06-13','p. 124',[('Alias Tryphillii.','Otherwise: Tryphillius.')]),('07-07','p. 141',[('Cujus fuit nonus Magister Generalis.','Whose ninth Master General he was.')]),('07-13','p. 146',[('Alias et infantuli.','Otherwise: and little children.')]),('07-16','p. 149',[('VII Idus Augusti','The seventh of the Ides of August')]),
('07-17','p. 149',[('Alias Beturii.','Otherwise: Beturius.'),('Alias Lætantii.','Otherwise: Lætantius.'),('Alias Bessiæ.','Otherwise: Bessia.')]),('07-24','p. 155',[('Ejus natalis fuit pridie idus Julii.','His birthday was on the day before the Ides of July.')]),('08-14','p. 174',[('Cujus natalis est nonis Augusti.','Whose birthday is on the Nones of August.')]),
('08-18','p. 177',[('Hujus dies natalis fuit decimoseptimo Kalendas Septembris.','His birthday was on the seventeenth of the Kalends of September.')]),('08-20','p. 179',[('Dies translationis.','The day of his translation.')]),('09-07','p. 195',[('Cujus natalis fuit prid. nonas Septembris.','Whose birthday was on the day before the Nones of September.')]),
('10-01','p. 214',[('Dies natalis est XII. Kalend. Octobr.','The birthday is on the twelfth of the Kalends of October.')]),('10-15','p. 226',[('Natalis est Idibus Octobr. sed celebratur XVI. Kal. Novembris.','Her birthday is on the Ides of October, but it is kept on the sixteenth of the Kalends of November.')]),
('10-20','p. 229',[('Fuit Nonis Octobr.','It was on the Nones of October.'),('Horum natalis fuit Nonis Octobris.','Their birthday was on the Nones of October.')]),('10-22','p. 231',[('Alias Antonino.','Otherwise: Antoninus.')]),('11-13','p. 248',[('Natalis dies fuit heri.','His birthday was yesterday.')]),
('11-27','p. 260',[('Alias Rhegium in Gallia Narbonensi.','Otherwise: Rhegium in Gallia Narbonensis.')]),('12-03','p. 264',[('Natalis fuit IV. Nonas Decembris','His birthday was on the fourth of the Nones of December')]),('12-15','p. 273',[('Natalis dies est Kalendis Augusti.','His birthday is on the Kalends of August.')]),
('12-29','p. 284',[('Epist. ad Episcopos Galliæ ex 5. codice Archivii Arelatensis Romæ edit.','Epistle to the Bishops of Gaul, from the 5th codex of the Archive of Arles, published at Rome.')])]
for f,p,L in S: after(f,[('* '+a,'* '+b) for a,b in L],M9,p,'side note of the margin')
rec('1909',days('1909','07-13'),'erant Lectóres infántuli','erant Lectóres * infántuli',None,None,M9,'p. 146 (IA pdf 159)','printed star','the star of the side note, lost on the site')
rec('1909',days('1909','09-03'),'Festum Duplex.* Romæ','Festum Duplex. Romæ',None,None,M9,"p. 192 (IA pdf 205)",'not printed',"the star is a pen mark in Joseph's copy (local pdf 70); the clean copy has none and no side note")
# ---------- 3. decrees, directions, Gospels of the slips and the supplement
P=lambda n:', page %d.'%n
after('02-17',[('Evang. Ecce nos relíquimus. pag. 333.','Gospel: Behold we have left. page 333.')],EL,'p. 1 (IA pdf 440)','direction')
after('05-17',[('Evangelium. Secundum Lucam. In illo témpore : Dixit Jesus discípulis suis : Sint lumbi vestri præcíncti, et lucérnæ ardéntes in mánibus vestris, et vos símiles homínibus exspectántibus dóminum suum, quando revertátur a núptiis : ut cum vénerit, et pulsáverit conféstim apériant ei. Tu autem.','Gospel. According to Luke. At that time: Jesus said to his disciples: Let your loins be girt, and lamps burning in your hands, and you yourselves like to men who wait for their lord, when he shall return from the wedding: that when he cometh and knocketh, they may open to him immediately. But thou.')],EL,'p. 6 (IA pdf 445)','Gospel of the supplement')
after('05-23',[('Evang. Designávit Dóminus., pag. 333.','Gospel: The Lord appointed., page 333.')],EL,'p. 2 (IA pdf 441)','direction')
after('05-27',[('Temp. Paschali Evang. Ego sum vitis, vos pálmites., pag. 332. Post Trinit. Evang. Videns Jesus., pag. 332.','In Paschal time, Gospel: I am the vine; you the branches., page 332. After Trinity, Gospel: Jesus seeing., page 332.')],EL,'p. 2 (IA pdf 441)','direction')
after('06-09',[('Evang. Símile erit regnum cælórum decem virgínibus., pag. 334.','Gospel: The kingdom of heaven shall be like to ten virgins., page 334.')],EL,'p. 3 (IA pdf 442)','direction')
def tn(f,la,en,pg,bk=EL):
    for d in days('1909',f): top(d,[(N(la),N(en))],bk,pg,'direction')
tn('06-22','Omisso elogio Decem millium crucifixorum, primo loco dicatur :','The elogium of the Ten Thousand crucified being omitted, in the first place let there be said:','p. 3 (IA pdf 442)')
after('06-22',[('Evang. Homo péregre., pag. 333.','Gospel: A man going into a far country., page 333.')],EL,'p. 3 (IA pdf 442)','direction')
tn('06-23','Primo loco dicatur :','In the first place let there be said:','p. 3 (IA pdf 442)')
after('06-23',[('Evang. Cum audiéritis prælia., pag. 331.','Gospel: When you shall hear of wars., page 331.')],EL,'p. 3 (IA pdf 442)','direction')
tn('07-05','Primo loco dicatur :','In the first place let there be said:','p. 3 (IA pdf 442)')
after('07-05',[('Evang. Secúndum Marcum. In illo témpore : dixit Jesus discípulis suis. Quisquis non recéperit regnum Dei velut párvulus : non intrábit in illud. Et cum egréssus esset in viam : procúrrens quidam genu flexo ante eum, rogábat eum. Tu autem.','Gospel. According to Mark. At that time: Jesus said to his disciples. Whosoever shall not receive the kingdom of God as a little child: shall not enter into it. And when he was gone forth into the way: a certain man running up and kneeling before him, asked him. But thou.')],EL,'p. 4 (IA pdf 443)','Gospel of the supplement')
SL="the slip pasted in Joseph's copy"
tn('07-11','Elogium Martyrologio Ord. Præd. inserendum.','Elogium to be inserted in the Martyrology of the Order of Preachers.','p. 145 (local pdf 45 right)',SL)
after('07-11',[('(Ex Decreto S. Rit. Congr. d. d. 24 Novembris 1900).','(By Decree of the Sacred Congregation of Rites, given 24 November 1900).'),('Evang. Videns Jesus turbas., pag. 332.','Gospel: Jesus seeing the multitudes., page 332.')],SL+'; '+EL,'p. 145 (local pdf 45 right); p. 4 (IA pdf 443)','decree and direction')
for d in days('1909','10-05'): top(d,[(N('Elogium Martyrologio Ord. Præd. inserendum. Tertio Nonas Octobris.'),N('Elogium to be inserted in the Martyrology of the Order of Preachers. The third of the Nones of October.')),(N('Primo loco dicatur :'),N('In the first place let there be said:'))],SL+'; '+EL,'p. 219 (local pdf 83 right); p. 4 (IA pdf 443)','direction')
after('10-05',[('(Ex Decret. S. Rit. Cong. die 24 Julii 1899).','(By Decree of the Sacred Congregation of Rites, 24 July 1899).'),('Evang. Sint lumbi., pag. 333.','Gospel: Let your loins be girt., page 333.')],SL+'; '+EL,'p. 219 (local pdf 83 right); p. 5 (IA pdf 444)','decree and direction')
E15=[x for x in R if x['verdict']=='side note of the margin' and '10-14' in x['dates'][0]][0]
def more(x,L):
    la=''.join('\n'+N(a) for a,b in L); e=''.join('\n'+N(b) for a,b in L); x['new']=x['new'][:-len(ALA)]+la+ALA; x['en_new']=x['en_new'][:-len(AEN)]+e+AEN; x['en']+=[N(b) for a,b in L]; x['book']+='; '+EL; x['page']+='; p. 5 (IA pdf 444)'
more(E15,[('Post elogium sanctæ Teresiæ, dicatur : Festum totum Duplex.','After the elogium of Saint Teresa, let there be said: A wholly double feast.'),('Evang. Confíteor tibi Pater., ut in Communi Confessoris, pag. 333.','Gospel: I confess to thee, O Father., as in the Common of a Confessor, page 333.')])
for d in days('1909','11-06'): top(d,[(N('Elogium Martyrologio Ordinis Prædicatorum inserendum. (Die 6 Novembris)'),N('Elogium to be inserted in the Martyrology of the Order of Preachers. (On 6 November)'))],SL,'p. 242 (local pdf 97 left)','direction')
after('11-06',[('Evangelium Videns Jesus turbas. de Communi plurimorum Martyrum.','Gospel: Jesus seeing the multitudes. of the Common of several Martyrs.')],SL,'p. 242 (local pdf 97 left)','direction')
after('11-15',[('Post elogium beati Alberti Magni Confessoris, dicatur : Festum totum Duplex.','After the elogium of blessed Albert the Great, Confessor, let there be said: A wholly double feast.')],EL,'p. 5 (IA pdf 444)','direction')
for d in days('1909','12-02'): top(d,[(N('Elogium Martyrologio inserendum die secunda Decembris.'),N('Elogium to be inserted in the Martyrology on the second day of December.'))],SL,'p. 265 (local pdf 108 right)','direction')
after('12-02',[('Evangelium Sint lumbi., de Communi unius Confessoris.','Gospel: Let your loins be girt., of the Common of one Confessor.'),('In tabella Obituum, die xxiv. Novembris, delenda sunt hæc verba : Obitus venerábilis Fratris Joánnis de Vercéllis, sexti Magístri Ordinis.','In the table of the Deaths, on 24 November, these words are to be struck out: The death of the venerable Brother John of Vercelli, sixth Master of the Order.')],EL,'p. 7 (IA pdf 446)','direction')
# ---------- 4. other pieces
rec('1909',days('1909','07-12'),'Paterniáni Epíscopi. ✠\n','Paterniáni Epíscopi. ✠ Anniversarium etc.\n',None,None,M9,'p. 145 (IA pdf 158)','left out by me','the English of the whole entry is still "in preparation" in the tree: it must end "Saint Paternian, Bishop. ✠ The Anniversary, etc."')
for d in days('1909','02-23'): top(d,[(N('In anno Bissextili omittitur Vigília sancti Matthíæ Apóstoli, quia transfertur in sequentem diem, quæ est 24.'),N('In a leap year the Vigil of Saint Matthias the Apostle is omitted, because it is transferred to the following day, which is the 24th.'))],M9,'p. 40 (IA pdf 55)','rubric')
for d in days('1909','02-24'): top(d,[(N('In anno Bissextili bis pronuntiatur : Sexto Kaléndas Mártii : et eadem Luna, scilicet die 24. et 25. Prima die, idest 24. hoc modo, Sexto Kaléndas Mártii : Luna quota fuerit. Deinde : Vigília sancti Matthíæ Apóstoli. Item : commemorátio plurimórum sanctórum Mártyrum et Confessórum, atque sanctárum Vírginum.'),N('In a leap year there is announced twice: The sixth of the Kalends of March: and the same Moon, namely on the 24th and on the 25th day. On the first day, that is the 24th, in this manner, The sixth of the Kalends of March: the Moon, whatever it shall be. Then: The Vigil of Saint Matthias the Apostle. Likewise: the commemoration of very many holy Martyrs and Confessors, and holy Virgins.'))],M9,'p. 41 (IA pdf 56)','rubric')
rec('1909',days('1909','01-01'),'\n<r>℟.</r> Deo grátias.\n⟦f⟧<n>Martyrologium','\n<r>℟.</r> Deo grátias.\n'+N('Sic semper terminatur Lectio Martyrologii')+'\n⟦f⟧<n>Martyrologium','\n<r>℟.</r> Thanks be to God.\n⟦f⟧<n>Martyrologium','\n<r>℟.</r> Thanks be to God.\n'+N('Thus the Lesson of the Martyrology always ends')+'\n⟦f⟧<n>Martyrologium',M9,'p. 2 (IA pdf 17)','rubric',lines=[N('Thus the Lesson of the Martyrology always ends')])
M25='Martyrologium S.O.P. 1925'
rec('1954',['2027-07-21'],'Sanctórum fastis adscrípsit.\n','Sanctórum fastis adscrípsit, et Summus Pontifex Ioannes vigesimus tertius universalis Ecclesiae Doctorem declaravit.\n','enrolled in the list of the Saints.\n','enrolled in the list of the Saints, and the Supreme Pontiff John the Twenty-third declared a Doctor of the universal Church.\n',M25,'pdf 107 left, typewritten slip','last words of the slip, left out on the site')
rec('1954',['2027-04-27'],None,None,'in the diocese of Luçon, Louis Mary Grignion de Montfort, Confessor, of the Third Order of Penance of Saint Dominic, founder of the twin Congregations of the Missionaries of the Society of Mary and of the Daughters of Wisdom.','in the diocese of Luçon, Saint Louis Mary Grignion de Montfort, Confessor, of the Third Order of Penance of Saint Dominic, founder of the twin Congregation of the Missionaries of the Society of Mary and of the Daughters called of Wisdom; whom Pius the Twelfth enrolled in the catalogue of the Saints.',M25,'(English only)','the English left out "sancti" and "quem Pius Duodécimus Sanctórum catálogo adscrípsit"')
ORD='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth twenty-first twenty-second twenty-third twenty-fourth twenty-fifth twenty-sixth twenty-seventh twenty-eighth twenty-ninth thirtieth'.split()
moon=lambda d:ORD.index(re.search(r'(?i:the) ([a-z]+(?:[- ][a-z]+)?) day of the moon',cell('1909',d)[2].split('\n')[1]).group(1).replace(' ','-'))+1
# ---------- 4a. six days of 2026 (1954) whose English is that of another book, with years and remarks in brackets which the Latin has not: the English of 2027, made from this Latin, is put in
import crop
LU={}
for D9 in I['1954']:
    if D9 in I['1909'] and D9[:4]=='2027':
        l=cell('1954',D9)[1].split('\n')[1]
        if ' Luna ' in l and 'day of the moon' in cell('1909',D9)[2].split('\n')[1]: LU.setdefault(moon(D9),l.split(' Luna ')[1].rstrip('.'))
for d in ('2026-11-08','2026-11-10','2026-11-22','2026-11-27','2026-11-28','2026-12-16'):
    a=cell('1954',d); b=cell('1954',d.replace('2026','2027')); la,lb,ea,eb=[x.split('\n') for x in (a[1],b[1],a[2],b[2])]; k=d=='2026-11-28'
    f=lambda L:[crop.na(re.sub('<[^>]*>','',l)).replace(' ','') for l in L]
    dl=lb[1].split(' Luna')[0]+' Luna '+LU[int(re.search(r'the (\d+)',ea[1]).group(1))]+'.'
    m=re.search(r'(the [a-z]+(?:[- ][a-z]+)?) day of the moon',cell('1909',d)[2].split('\n')[1]).group(1); n0=re.search(r'the (\d+)\w\w day',ea[1]).group(1)
    e1=re.sub(r'[Tt]he [a-z]+(?:[- ][a-z]+)? day of the moon',lambda x:x.group(0)[0]+m[1:]+' day of the moon',eb[1]); print(d,la[1],'|',dl,'|',e1,'|',n0)
    N1=[e1]+(['The first Sunday of the Advent of our Lord Jesus Christ.'] if k else [])+eb[2:-1]; assert len(N1)==len(la)-2 and ea[0]==eb[0] and ea[-1]==eb[-1],d
    L1=[dl]+([re.sub('<[^>]*>','',la[2])] if k else [])+lb[2:-1]; assert len(L1)==len(la)-2,(d,len(L1),len(la))
    rec('1954',[d],'\n'.join(la[1:-1]),'\n'.join(L1),'\n'.join(ea[1:-1]),'\n'.join(N1),M25,'pdf of the day','another text replaced','the text of 2027 (proved against the page) and its English')
# ---------- 4b. ranks printed in the Martyrology of 1925 which are not blotted out; the site left out all ranks
RK=json.load(open('w/rk2.json')); EK={'Memoria.':'Commemoration.','Festum Duplex.':'A double feast.','Festum Semiduplex.':'A semidouble feast.','Festum Totum Duplex.':'A wholly double feast.'}
RP={h['i']:h for h in json.load(open('w/rk.json'))}; OTHER={41:'Festum Duplex.',44:'Festum Semiduplex.',48:'Festum Semiduplex.',52:'Festum Semiduplex.',70:'Festum Semiduplex.'}; seenk=set()
for k in dict.fromkeys(x[0] for x in RK):
    if k==6: continue
    q=OTHER.get(k,'Memoria.'); X=[x for x in RK if x[0]==k]; h=RP[k]; e=X[-1][6]
    for x in X: assert x[5][-30:]==X[-1][5][-30:],x
    for x in X:
        if x[2] in ('2026-11-08','2026-11-10','2026-11-22','2026-11-27','2026-11-28','2026-12-16'): x[5],x[6]=X[-1][5],e
    for e in dict.fromkeys(x[6] for x in X):
     Y=[x for x in X if x[6]==e]
     rec('1954',[x[2] for x in Y],X[0][5]+'\n',X[0][5]+' '+q+'\n',e+'\n',e+' '+EK[q]+'\n',M25,'pdf %d %s'%(h['p'],'LR'[h['s']]),'rank printed in the book, left out on the site')
rec('1954',['2027-05-06'],'et Mártyris; qui prídie hujus diéi corónam martýrii consecútus est.\n','et Mártyris; qui sequénti die corónam martýrii consecútus est. Festum Duplex.\n','who received the crown of martyrdom on the day before this day.\n','who on the following day received the crown of martyrdom. A double feast.\n',M25,'pdf 71 R','the site has words that are not on the page','struck through with a pen about 1960, but the print can be read: "qui sequénti die"; the feast was on 7 May in 1954. The wrong words came in by tools/office/mart25/sub25.json, key 05-07')
rec('1954',['2027-05-07'],'\nIn monte Gargáno Apparítio sancti Michaélis Archángeli.\n','\nIn monte Gargáno Apparítio sancti Michaélis Archángeli. Festum Totum Duplex.\n','\nOn Mount Gargano, the Apparition of Saint Michael the Archangel.\n','\nOn Mount Gargano, the Apparition of Saint Michael the Archangel. A wholly double feast.\n',M25,'pdf 72 L','rank printed in the book, left out on the site','struck through with a pen, but the print can be read')
rec('1954',days('1954','01-18'),'\nCáthedra sancti Petri Apóstoli, qua primum Romæ sedit.\n','\nCáthedra sancti Petri Apóstoli, qua primum Romæ sedit.\nIbídem : pássio sanctæ Priscæ vírginis et mártyris, quæ sub Cláudio imperatóre post multa torménta martyrio coronáta est. Memoria.\n','\nThe Chair of Saint Peter the Apostle, in which he first sat at Rome.\n','\nThe Chair of Saint Peter the Apostle, in which he first sat at Rome.\nIn the same place, the passion of Saint Prisca, virgin and martyr, who under the emperor Claudius, after many torments, was crowned with martyrdom. Commemoration.\n',M25+'; '+M9,'pdf 24 R; 1890 p. 11','entry of Saint Prisca, left out on the site','in the book of 1925 the slip of S. Margaret of Hungary is pasted over it, only her "Memoria." can be read below; the text is that of 1890, as for the first entry of this day',lines=['In the same place, the passion of Saint Prisca, virgin and martyr, who under the emperor Claudius, after many torments, was crowned with martyrdom. Commemoration.'])
rec('1909',['2026-11-02'],None,None,'\nEnglish in preparation\n','\nThe third day before the Nones of November: the twenty-third day of the moon.\n',M9,'(English only)','English of the line of the day')
rec('1909',['2027-07-23'],None,None,'*Commemoration* At Rome','Commemoration. At Rome',M9,'(English only)','slip of the English')
# the five entries of 1954 which la_fixes cut in two: the English must be cut at the same place
for f,a,b in (('09-27','Bishop and Confessor. At Paris, Saint Elzear','Bishop and Confessor.\nAt Paris, Saint Elzear'),('11-01','Bishop of that city. At Paris, the burial','Bishop of that city.\nAt Paris, the burial'),('11-24','Marcellus the Pope. At Corinth, Saint Alexander','Marcellus the Pope.\nAt Corinth, Saint Alexander'),('12-10','Ides of January. At Rome, on the Ostian Way','Ides of January.\nAt Rome, on the Ostian Way'),('12-16','several cities of Italy. Saint Eusebius','several cities of Italy.\nSaint Eusebius')):
    rec('1954',days('1954',f),None,None,a,b,M25,'(English only)','the English cut where the Latin is cut','now every line after this one stands beside the wrong Latin, and an empty line at the end makes the numbers equal: that empty line goes out')
# ---------- 6. English of paragraphs which still stand as "English in preparation" because la_fixes changed their Latin: the English reader's text (reveng/en_final.json), fitted to the Latin as it now stands
EF=json.load(open('/tmp/qc/out/reveng/en_final.json'))
def ef(i,start):
    r=[r for r in EF if r['i']==i and r['en'].startswith(start)]; assert len(r)==1,(i,start,len(r)); return r[0]['en']
def cut(t,a,b):
    assert t.count(a)==1,a; return t.replace(a,b)
def prep(of,ds,t,book,note=''):
    f='⟦c⟧' if t.startswith('⟦c⟧') else ''; rec(of,ds,None,None,'\n'+f+'English in preparation\n','\n'+t+'\n',book,'(English only)','English that was still missing',note)
prep('1954',['2027-02-28'],ef(465,'At Taggia'),M25); prep('1954',['2027-08-19'],ef(131,'At Rome'),M25)
t=ef(295,'In the Kingdom of Tonkin'); i=t.index(' On the Saturday before the second Sunday of November'); prep('1909',['2026-11-05','2027-11-05'],t[:i],M9)
prep('1909',['2027-04-03'],ef(55,'At Milan'),M9); prep('1909',['2027-08-10'],ef(120,'The Octave'),M9)
prep('1909',['2027-04-14'],cut(ef(128,'At Seville'),'the heavenly kingdom in place of the earthly. At Rome','the heavenly kingdom in place of the earthly. A double feast. At Rome'),M9)
t=ef(65,'In the monastery of Passignano'); i=t.index(' In eastern Tonkin'); prep('1909',['2027-07-11'],t[:i]+' The Anniversary, etc.',M9)
prep('1909',['2027-03-22','2027-06-01'],ef(38,'⟦c⟧Concerning the sick'),'Constitutiones O.P.')
prep('1909',['2026-12-05'],'⟦c⟧But that no precept is contained in the Rule (except what of its own nature is a precept by reason of the three vows, or of the divine, or of the Ecclesiastical law), we will and declare. And the same in the Constitutions; except where a sentence of excommunication is laid down, or where it is formally expressed by the words, We command in virtue of holy obedience. And we will this same thing to be understood in the Ordinations, and in the words and letters of Prelates. The penalty of excommunication, and excommunication by sentence already passed, we understand in our Order by no words, whether in the Constitutions or outside them, except where the penalty of excommunication, and excommunication by sentence already passed, is expressed explicitly and in words. But thou, O Lord, have mercy upon us.','Constitutiones O.P.','my translation')
prep('1909',['2026-12-19'],'⟦c⟧Moreover let all Prelates abstain from a multitude of precepts and ordinations, lest they cast a snare upon the souls of their subjects; nor, because of the fault of one or of a few, whom they dare not correct, let them involve the community. Also let nothing be ordained or forbidden by any power in our Order, in common or in particular, with this penalty, that one cannot be absolved from his sins. Priors, however, may reserve to themselves certain determined cases of mortal sin, as they shall see to be expedient for souls. And this book we have carefully written, in which we have marked two Distinctions. But thou, O Lord, have mercy upon us.','Constitutiones O.P.','my translation')
# ---------- 5. the notes of four corrections made by la_fixes
for ds,h,la,no,pg in ((['2027-05-23'],'Nona','cæli firmáti sunt','Breviary 1909, vol. 2, p. 170: "firmát sunt". Errata of the book (vol. 1 pdf 1559, vol. 2 pdf 1367): "In II. Parte. Pag. 170. col. 2. lin. 10. firmát sunt: firmáti sunt".','vol. 2 p. 170 (pdf 252)'),(['2027-07-08'],'Matutinum','in áera extólli videbátur','Breviary 1909, vol. 1, p. 1047: "videdátur". Errata of the book (vol. 1 pdf 1559, vol. 2 pdf 1367): "In I. Parte. Pag. 1047. col. 1. lin. penult. videdátur: videbátur".','vol. 1 p. 1047 (pdf 1133)'),(['2027-12-25'],'Matutinum','Ex Patre Patris Unice','Breviary 1909, vol. 1, p. 201: "Ex Patri Patris Unice". Errata of the book (vol. 1 pdf 1559, vol. 2 pdf 1367): "In I. Parte. Pag. 201. col. 2. lin. 7. Ex Patri: Ex Patre".','vol. 1 p. 201 (pdf 287)'),(['2027-11-07'],'Laudes','Dómine, nonne bonum','Breviary 1909, vol. 2, pdf 447: "Dómimine, nonne bonum" ("Dómi-|mine", divided at the end of the line). The same antiphon in vol. 1 (pdf 408): "Dómine, nonne bonum". Not in the Errata.','vol. 2 pdf 447; vol. 1 pdf 408')):
    R.append(dict(office='1909',dates=ds,hour=h,old=None,new=None,stands=la,misprint=True,en=[],en_old=None,en_new=None,book='Breviarium S.O.P. 1909',page=pg,verdict='note to a correction of la_fixes.json',seen=True,note=no))
import glob
SF={}
for f in sorted(glob.glob('/tmp/wt-a/tools/b09/fix/mart1890*.json')):
    j=json.load(open(f)); [SF.setdefault(k,[]).append('tools/b09/fix/%s /days/%s'%(f.split('/')[-1],k)) for k in (j.get('days') or {})]
J5=json.load(open('/tmp/wt-a/tools/office/mart25/mart1925.json'))
for r in R:
    f=(datetime.date.fromisoformat(r['dates'][0])+datetime.timedelta(1)).strftime('%m-%d'); r['origin']='revlat'
    r['src']=[] if r['hour']!='Prima' or 'Constit' in r['book'] else SF.get(f,[]) if r['office']=='1909' else ['tools/office/mart25/mart1925.json /%s'%f]*(f in J5)
json.dump(R,open('la_restore.json','w'),ensure_ascii=False,indent=1); json.dump(AE,open('la_additions_en.json','w'),ensure_ascii=False,indent=1)
print(len(R),'records;',len(AE),'English of additions')
