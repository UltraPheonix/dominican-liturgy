import json,re
A=json.load(open('/tmp/qc/part/list_09a.json'));B=json.load(open('/tmp/qc/part/list_09b.json'))
V={}
def s(ids,days,v,ev):
    p=ids[0]
    for x in ids[1:].split(','):
        if '-' in x: a,b=x.split('-');r=range(int(a),int(b)+1)
        else: r=[int(x)]
        for i in r:
            assert (p,i) not in V,(p,i); V[(p,i)]=(days,v,ev)
N='none-in-range';S8='8 Sundays: 2027-01-24,01-31,02-07,06-20,06-27,09-12,10-17,10-31'
L3='3 Sundays: 2027-02-14,02-21,02-28';T='script ft.py: all values grouped by date, compared with the page'
nof='no Office of that feria in the range (all taken by feasts)'
# ---- list a
s('a0,3,5',S8,'ok',T);s('a1,4,6',L3,'ok',T)
s('a2','22 simple Sundays','ok','Gloria after every psalm in II-III nocturn, after the 4th in I; '+T)
s('a7,8','all days','ok','Te Deum absent on all Sundays of Advent and Septuagesima-Palm Sunday, present on the others; feasts tested by rub09')
s('a9','all days','ok','versicle, then Deus in adjutorium; '+T)
s('a10','2027-01-23 Vespers to 03-27','known','right at all Hours but Compline of 23 Jan (rub09 item 43)')
s('a11,12','5 Sundays after Trinity one antiphon; 17 others five','ok',T)
s('a13','all feasts, octaves, vigils','ok','Pss 92 99 62 66 Benedicite 148-150; '+T)
s('a14','0',N,'no ferial or simple Sunday Office between Low Sunday and Ascension')
s('a15','2901 chapters','ok','script: Deo gratias after every chapter')
s('a16','2027-04-03 V to 05-05 None (32 days at the Little Hours)','BROKEN','report A3: missing at Prime-None on 32 days (128 hymns), and in proper hymns of S. Peter Martyr, S. Pius V, S. Antoninus')
s('a17,18','all days','ok',T)
s('a19','22 simple Sundays','known','present on all; twice on 2027-03-21 (rub09 item 27)')
s('a20','all days','ok','ending of the Hours as p. 146-147')
s('a21','all days','ok','Fidelium shown at the end of the Pretiosa')
s('a22,23,24','days when an obit or anniversary is read','not-checked','the site announces no obit or anniversary at the Pretiosa, so the rubric has nothing to act on; whether the 1890 Martyrology has them was not checked')
s('a25','Sundays','known','rub09 item 6 (10 Jan, 16 May, 4 Jul, 22 Aug 2027)')
s('a26','8 Advent Sundays','ok',T);s('a27','2026-12-19','ok',T);s('a28','5 Sundays after Trinity','ok',T);s('a29','0',N,nof)
s('a30','Sundays','ok','proper antiphons found on each Sunday')
s('a31','408 days','ok','pr.py: Regi saeculorum on all but 12 days without chapter and 6 ferias')
s('a32','6 ferias: 2026-12-19, 2027-02-10, 03-22..24, 05-15','ok','pr.py: Pacem et veritatem')
s('a33','all days','ok','pr.py: absent only 14, 21-24 Mar, Triduum, Easter week, All Souls')
s('a34','all days','ok','pr.py: Exsurge absent only Triduum, Easter week, All Souls')
s('a35','all days','ok','the form for one alone is there with its flag')
s('a36','days with Regi saeculorum','BROKEN','report A6: 2027-05-15 has Pacem but In hac hora')
s('a37,40,44','8 Advent Sundays / 2026-12-19','ok',T);s('a38,41','8 Sundays / 2026-12-19','ok',T);s('a39,42,43','Sundays per annum; 2027-02-10','ok',T)
s('a45,46','2026-12-19','known','rub09 item 37 (past)');s('a47','Sundays after Trinity','ok',T)
s('a48','0',N,nof);s('a49,50,51','2027-03-22','ok',T);s('a52','0',N,'22 Mar has its own antiphons');s('a53','ferias with Preces','ok',T)
s('a54,55','0',N,nof);s('a56,57','2027-03-23','ok',T);s('a58','0',N,nof)
s('a59,62,63','2027-02-10 (Ash Wednesday), psalms also 03-24','ok',T);s('a60,61','2027-02-10, 03-24','ok',T)
s('a64-79','0',N,nof);s('a80,81,82','2026-12-19','ok',T);s('a83','0',N,'19 Dec 2026 has the antiphons of p. 188');s('a84','2026-12-19','ok','own prayer of Ember Saturday')
s('a85,86','13 Sundays','ok',T);s('a87,88','0',N,'Vespers of 4 Apr are I Vespers of the Annunciation')
s('a89,90','all days','ok',T);s('a91','2027-03-21','known','there twice (rub09 item 27); other Sundays give Vespers to a feast from the chapter')
s('a92,93','2027-03-22..24','ok',T);s('a94,95,96,97','0',N,nof)
s('a98','2027-03-22, 03-23, 03-24','known','right 22, 23 Mar; 24 Mar rub09 item 19');s('a99','2027-03-22,23','ok',T)
s('a100','2027-04-03','ok','Alleluia thrice over the five psalms');s('a101','2027-01-16, 01-23','ok','R. Deus qui sedes rightly absent; Igitur gives way to II Vespers of S. Raymund (TD), Sunday as Memoria')
s('a102','0',N,'every Sunday of Paschaltide is taken');s('a103','I Vespers of TD','ok','psalms by rank tested by rub09 psv.py; seen here on 9 Jan')
s('a104,105','all days','ok','both forms with flags; Salve Regina follows');s('a106','2027-02-13..03-12','ok',T)
s('a107','2027-02-13..03-12 (28 evenings)','BROKEN','report A5: Non repetatur; besides rub09 item 17')
s('a108','2027-02-13..02-26','known','20 Feb Salva nos (rub09 item 17); others right')
s('a109','2027-02-27..03-12 (14 evenings)','BROKEN','report A5: the versicle Ne projicias and Sancte Deus are missing')
s('a110','2027-03-13..03-24','ok','frame of Compline right; the responsory is report A5')
s('a111','2027-03-13..03-24','known','13 Mar (rub09 item 17), 20 Mar (item 15); others right')
s('a112','2027-04-03..05-21','ok','co.py');s('a113,114,115','2027-04-03..05-04; 05-05..05-14; 05-15..05-21','ok','co.py, both strophes')
s('a116','2027-04-03..05-21','ok','co.py, also on feasts');s('a117,118','2027-04-03..05-05; 05-05..05-14','known','5 May wrong antiphon (rub09 item 18)');s('a119','2027-05-15..05-21','known','15 May (rub09 item 18)')
s('a120,121','Saturdays; eves of ferias','known','Litanies not built (TODO l. 133; rub09 item 44)');s('a122,123,124','2027-02-09, 03-21..23','known','no note on the discipline (rub09 item 44)')
s('a125','both Advents and 25 Dec','ok','every lesson of Isaiah closes with Haec dicit');s('a126','0',N,'no feria of Advent week I')
s('a127','8 Advent Sundays','known','repetition only in a full-rubrics note (rub09 item 35)');s('a128','8 Sundays, 2026-12-19','ok',T)
s('a129','Advent feasts','known','xmas09 A5');s('a130,131','8 Sundays, 2026-12-19','ok',T);s('a132','0',N,'no profestive day of Advent')
s('a133','every Memoria of the feria or Sunday in both Advents','ok','prayer of the right Sunday; Ember days their own');s('a134','-','not-a-rubric','text of a homily')
s('a135','0',N,'2026-12-19 only (past), responsories of the day')
s('a136','2026-12-17..23, 2027-12-17..23','BROKEN','report A9: 17 Dec 2027 (past: 17, 18 Dec 2026)');s('a137','2026-12-19','ok','Saturday set Intuemini, p. 188')
s('a138,139','0',N,'S. Thomas is not transferred; 24 Dec is no Sunday');s('a140','2026-12-20, 2027-12-19','ok',T)
s('a141,142','2026-12-24, 2027-12-24','ok','iij. R. not begun again; no Preces, Regi saeculorum');s('a143','0',N,'24 Dec is no Sunday')
s('a144','25 Dec-5 Jan, every hymn of the metre','known','str.py: only 30 Dec Matins wrong (xmas09 A8)');s('a145','2026-12-25, 2027-12-25','known','xmas09 B2')
s('a146','25 Dec-5 Jan','ok','pr.py: Qui natus es daily (its Alleluia: a148)');s('a147','25 Dec','ok',T);s('a148','25 Dec-13 Jan','known','xmas09 A2, rub09 item 3')
s('a149,150,151','25 Dec-4 Jan','ok','psalms, antiphons, Memoria and Compline antiphons day by day');s('a152','2026-12-30, 2027-12-30','ok','homily and Lauds Memoria right; Vespers see a156')
s('a153,154,155','0',N,'30 Dec is no Sunday');s('a156','2026-12-30, 2027-12-30','known','xmas09 A10')
s('a157,160,163','2027-12-30 (Thu)','ok','responsories of Mon/Thu');s('a158,161,164','0',N,'30 Dec is Wed (2026), Thu (2027)');s('a159,162,165','2026-12-30 (Wed)','ok','responsories of Wednesday')
s('a166,167','30 Dec','ok',T);s('a168,169,170,172','0',N,'30 Dec is no Saturday');s('a171','2027-01-01','ok','three Memoriae');s('a173','0',N,'31 Dec is no Sunday')
s('a174','5-13 Jan 2027, every hymn of the metre','BROKEN','report A1: 11 Jan Lauds; all others right (str.py)');s('a175,176','-','not-a-rubric','versicle and its response')
s('a177','5-13 Jan 2027','ok','co.py; 9, 10 Jan own antiphons of the Inventio (aliter notetur)');s('a178','2027-01-06; 01-07,08,09,12,13','ok','Ps 94 only on the feast, then Ps 86')
s('a179','6-13 Jan 2027','ok','pr.py: Qui apparuisti; 10 Jan Qui inventus es (own)');s('a180','6-13 Jan 2027','known','right at Terce-None except 11 Jan; Prime, Compline (rub09 item 3)')
s('a181','2027-01-07,08,09,12','ok','versicle and responsories by weekday');s('a182','2027-01-07,08,09,12,13','ok','Memoria of Our Lady; rightly none 9 V, 10, 11, 13 V')
s('a183','2027-01-07, 01-08, 01-12','known','rub09 item 5');s('a184,188','2027-01-07; 01-08','ok','Ps 86 for 94')
s('a185,186','0',N,'first day is a Thursday');s('a187,196,210,219','2027-01-07,08,09,12','known','right but for Preces and Pretiosa (rub09 item 5)')
s('a189,191,192,193,195','0',N,'second day is a Friday');s('a190,194','2027-01-08 (Fri)','ok',T);s('a197,200,203,206,209','2027-01-09 (Sat)','ok',T)
s('a198,199,201,202,204,205,207,208','0',N,'third day is a Saturday');s('a211,212,214,217','2027-01-12 (Tue)','ok',T);s('a213,215,216,218','0',N,'fourth day is a Tuesday')
s('a220,221,223,224,225','0',N,'the Inventio is on 10 Jan 2027');s('a222','2027-01-10, 01-11','ok','B. Gundisalvus on Monday, no I Vespers, Memoria on 10 Jan (its place: report B1)')
s('a226,227,228','2027-01-09 V, 01-10 L V','ok','Memoria of the octave as printed');s('a229,230','0',N,'12 Jan is no Sunday');s('a231','2027-01-12 V','ok',T);s('a232','2027-01-13','ok',T);s('a233','2027-01-13 V','ok','no Memoria of Our Lady')
s('a234,235','0',N,'14 Jan is no Sunday; Holy Name on 15 Jan');s('a236','2027-01-15, 01-16','ok','their own lessons; 14 Jan: extra line');s('a237,238','0',N,'17 Jan is S. Antony, no free Sunday or feria')
s('a239,240','2027-01-18 or 19','known','rub09 item 26, 11');s('a241','all Hours','ok',T);s('a242','2026-12-05, 12-19','ok',T);s('a243','2901 chapters','ok','script')
s('a244','0',N,'I Vespers of 17 Jan are of S. Antony');s('a245,247','2027-01-30','known','rub09 item 14');s('a246','0',N,'no I Vespers of a Sunday after Trinity');s('a248,249','all days','ok','both forms with flags')
s('a250','all Memoriae','known','rub09 item 30');s('a251','all Hours','ok','Fidelium absent in the Triduum and on All Souls')
# ---- list b
s('b0,1','all Hours','ok','notes and texts there; Alleluia in Paschaltide: report B3');s('b2,3,4','all days','ok','co.py; Triduum rightly without')
s('b5','all days','known','xmas09 A1, rub09 item 2');s('b6,7,8,10,11,12,13','all days','ok','co.py');s('b9','2027-01-02,04,07,08,12; 03-22,23','known','rub09 items 5, 19')
s('b14,16','8 Sundays per annum','ok',T+' (invitatory of Septuagesima is its own)');s('b15','all days','ok','Ps 94 in the same form');s('b17','8 Sundays, 2027-02-10','ok',T);s('b18,19','all days','ok','rub09 jube.py; seen')
s('b20','all days','BROKEN','report A2: Our Lady 22 days; 2027-03-23, 03-24; past 2026-11-10, 11-28, 12-11, 12-12');s('b21','2027-04-11,04-25,05-02,05-09','ok','ben.py');s('b22','three-lesson days with a homily','ok','ben.py: Evangelica lectio, Divinum auxilium, Ad societatem; Our Lady own on 5 Apr')
s('b23','89 days','known','xmas09 B8');s('b24','lessons with Haec dicit: 2027-01-06, 02-14, 03-14, 03-21, 03-23, 03-24','BROKEN','report A4: 14 lessons closed twice');s('b25','-','not-a-rubric','lesson')
s('b26','homilies','ok','ben.py');s('b27','all homilies','BROKEN','report B2: title missing on 5 days from today');s('b28','0',N,'no second Sunday after the octave')
s('b29,30,31,32,33,34,35','Sundays per annum','ok',T);s('b36,56','simple Sundays','known','21 Mar twice (rub09 item 27)');s('b37','all days','ok',T);s('b38','all days','known','rub09 items 5, 19, 34; xmas54 B2')
s('b39','all days','ok','the site gives the Pretiosa at Prime every day');s('b40','414 days','ok','pr.py');s('b41','Sundays','known','rub09 item 6');s('b42','8 Sundays Septuagesima-Palm Sunday','ok','Pss 21-25, 53, 92, 118 parts')
s('b43,44,45,46,47','all days','ok','pr.py');s('b48','413 days','BROKEN','report A6: 15 May');s('b49,50,51','Sundays','ok',T);s('b52,53','Sundays; II Vespers of Simplex and above','ok',T)
s('b54,55','0',N,'all these Vespers pass to a feast at the chapter');s('b57','2027-02-10','ok','V. In matutinis also in the Memoriae 11-13 Feb');s('b58','2027-02-10, 03-22..24','ok','Preces at Lauds-None; Prime is report A6');s('b59','2027-02-09, 03-21..23','known','rub09 item 44')
s('b60,61,64,65,66','-','not-a-rubric','lesson');s('b62,63','per annum','ok','sums up rubrics tested above');s('b67','2027-01-23..03-27','known','rub09 items 20, 40, 43');s('b68','Septuagesima-Palm Sunday','known','rub09 item 35')
s('b69','8 Sundays, Terce Sext None','BROKEN','report A5');s('b70','2027-02-10, 03-22..24','ok','responsories by nocturn and weekday');s('b71','2027-02-10, 03-22..24','ok','feria prayer at the Hours')
s('b72','2027-02-10 Lauds','BROKEN','report A7');s('b73','2027-02-10, 03-22..24','ok',T);s('b74','2027-02-10 None','BROKEN','report B4: no note');s('b75','Lent','not-checked','the clock time of Vespers: the site shows no note; nothing in the text to test')
s('b76,77','2027-02-10 V..02-13','ok','antiphon, versicle, prayer of each feria');s('b78','0',N,'no feria of Lent before Holy Week');s('b79','2027-02-13..03-12','BROKEN','report A5 (non repetatur); rub09 item 17');s('b80','2027-02-13..03-24','ok','co.py');s('b81','2027-02-13..02-26','known','20 Feb')
s('b82,83','3 Sundays','ok',T);s('b84','0',N,nof);s('b85','2027-03-22..24','ok',T);s('b86,87,90','-','not-a-rubric','lesson');s('b88','2027-02-27..03-12','BROKEN','report A5: versicle missing');s('b89','2027-02-28','ok','its own responsories')
s('b91,92','2027-03-14, 03-21..24','ok','no Gloria; cues still written short (rub09 item 36)');s('b93','2027-03-13..24','known','13 Mar (rub09 item 17)');s('b94','2027-03-14..04-03','ok','pr.py; kept on the feasts 15-20 Mar');s('b95','2027-03-14, 03-21..24','ok',T)
s('b96','2027-03-22..24','BROKEN','report A8');s('b97','2027-03-21','BROKEN','report A8');s('b98,102,103,104,107','2027-03-22, 03-23','known','no note (rub09 item 44)');s('b99,105,108','2027-03-22, 03-23, 03-24','BROKEN','report A6');s('b100','2027-03-22, 03-23','known','rub09 item 19')
s('b101','2027-03-22','known','Little Office not built');s('b106','2027-03-23','known','rub09 item 19');s('b109-112','2027-03-25','ok','z.py; notes there');s('b113-117','2027-03-25..27','ok','z.py; Amen after the prayer is an extra line (report A8)')
s('b118','2027-03-25 V','BROKEN','report A8: Amen');s('b119,120','2027-03-25 Compline','ok','z.py');s('b121,122','2027-03-26 Prime','BROKEN','report B5');s('b123,124,125,126,128','2027-03-26, 03-27','ok','Miserere at each Hour; z.py');s('b127','2027-03-27 Prime','BROKEN','report B5');s('b129','2027-03-27 V','known','rub09 item 45')
s('b130-134','2027-03-28..04-03','ok','z.py');s('b135','Paschaltide','known','rub09 item 40');s('b136-142','2027-03-28..04-02','ok','z.py, co.py');s('b143,144','2027-03-28..04-03','BROKEN','report A8: 3 Apr');s('b145-152','2027-03-28..04-04','ok','z.py')
s('b153','2027-04-03..05-21','known','rub09 items 2, 43');s('b154','2027-04-04','ok',T);s('b155','2027-04-04, 04-23, 04-27','BROKEN','report A7: 23, 27 Apr Lauds');s('b156','2027-04-04..05-05','ok','pr.py, 32 days');s('b157','Paschaltide','BROKEN','report B3; the rest rub09 item 21');s('b158','2027-04-23, 04-27','ok','Preces at Prime only')
s('b159-165','0',N,'no ferial or Sunday Office between 5 Apr and 5 May');s('b166','0',N,'both days are feasts: homily left out');s('b167,168','2027-05-03, 05-04','BROKEN','report A7');s('b169','2027-05-04','BROKEN','report A7');s('b170,171','-','not-a-rubric','versicles of that Memoria')
s('b172','2027-05-05','ok','homily left out');s('b173','0',N,'the vigil is S. Pius V');s('b174,175','2027-05-05','ok','Memoria of the vigil at Lauds, none of the Cross');s('b176','2027-05-05 V..05-15','BROKEN','report A3: S. Antoninus 9 May V, 10 May M L');s('b177','2027-05-05..05-14','known','5 May (rub09 item 18)');s('b178','2027-05-06..05-15','ok','pr.py')
s('b179','2027-05-06..05-13','BROKEN','report A7');s('b180,181,182','0',N,'no free day in the octave');s('b183','-','not-a-rubric','lesson');s('b184,185','2027-05-13','ok','homily of the Sunday i-ij; Gospel Cum venerit in choir');s('b186,187,188','0',N,'homily read; 14 May is B. Aegidius');s('b189','2027-05-14','ok','no Memoria of the Ascension');s('b190','2027-05-14','known','rub09 item 44')
s('b191','2027-05-16..05-22','ok','str.py; Veni Creator with Sit laus only');s('b192','2027-05-15..05-21','known','15 May (rub09 item 18)');s('b193,194,195','2027-05-16..05-22','ok','ft.py, prayers of each day');s('b196','0',N,'no Dedication of a particular church in the calendar');s('b197','0',N,'I Vespers impeded by the Conversion of S. Paul');s('b198','-','not-a-rubric','antiphon');s('b199','2027-02-20','ok','strophe at Prime-None')
X=[(373,'Celebratur festum S. Hilarii, in cujus primo Nocturno','2027-01-14','known','rub09 item 39; also seen here on pdf 373 and 899'),
(239,'Et omisso Gloria Patri., reincipitur R. In manus.','2027-03-14..03-24 Compline','BROKEN','report A5'),
(237,'Omni Sabbato per totum annum, finita Antiphona Salve (pdf 240)','60 Saturdays','known','Litanies not built'),
(528,'Non dicatur Qui tecum., neque Amen., neque Benedicamus','2027-03-25..27, 19 Hours','BROKEN','report A8'),
(565,'Detur Benedictio, et dicatur Aña Salve Regina., superaddendo Alleluia','2027-03-27 Compline','BROKEN','report A8'),
(565,'deinde immediate Canticum Nunc dimittis. Aña. Alleluia quater','2027-03-27 Compline','BROKEN','report B6'),
(488,'Non dicatur Gloria Patri sed post ultimum Versum bis','2027-03-14','BROKEN','report A8'),
(511,'Fiat Memoria de Officio Votivo in Feriis quartis','2027-03-24 L; pdf 509: 03-23 V','BROKEN','report A7'),
(86,'In festis B. Mariae V. (blessings)','25 Matins','BROKEN','report A2'),
(821,'Ad Memoriam de Adventu Aña O. V. Ex Sion','2027-12-17 V, 12-18 V','BROKEN','report A9'),
(126,'Ferialibus diebus R. Erue a framea, without repeat','2027-03-22..24','BROKEN','report A5'),
(645,'Kyrie eleison ... Domine Deus omnipotens (Prime)','2027-05-15','BROKEN','report A6'),
(892,'Praedicta Stropha concludantur etiam Hymni ad Primam','2027-01-11','ok','Little Hours right; Matins, Lauds, Vespers: report A1'),
(1120,'subdantur tres sequentes: Quaesumus, Maria Mater, Gloria','2027-04-05..04-12','BROKEN','report A3')]
import collections
c=collections.Counter();o=[]
for p,Z in(('a',A),('b',B)):
    for i,x in enumerate(Z):
        d,v,e=V[(p,i)];c[(p,v)]+=1
        w=' '.join(re.sub(r'\s+',' ',x['t']).split(' ')[:8])
        o.append('\t'.join(['v1 pdf %d (p. %d) %s%d'%(x['p'],x['p']-86,p,i),w,d,v,e]))
o.append('');o.append('# rubrics found on the pages and not in the lists')
for p,t,d,v,e in X: o.append('\t'.join(['v1 pdf %d'%p,t,d,v,e]))
open('/tmp/qc/out/part09a/ledger.tsv','w').write('\n'.join(o)+'\n')
t=collections.Counter()
for (p,v),n in c.items(): t[v]+=n
print(dict(t),sum(t.values()));print(sorted(c.items()))
