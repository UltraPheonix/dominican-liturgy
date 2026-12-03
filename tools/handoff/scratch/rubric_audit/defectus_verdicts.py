# Section 3 of rubric_audit.md (De defectibus, M39 pp. 23-26): one row per rubrics.html paragraph. Usage: python3 defectus_verdicts.py
import re, collections
R='/home/claude/dominican-liturgy/'
paras=[l.rstrip('\n').split('\t') for l in open(R+'tools/handoff/scratch/rubric_audit/paras.tsv',encoding='utf8')]
TOPIC={'i':'what is required (matter, form, minister)','ii':'defects of matter','iii':'defects of the bread','iv':'defects of the wine',
 'v':'defects of the form','vi':'defects of the minister','vii':'intention','viii':'disposition of soul','ix':'fast / disposition of body',
 'x':'place and time','xi':'requisites (Office said, vestments, altar, Missal, candles)','xii':'want of a server','xiii':'illness or death of the priest',
 'xiv':'something falling into the chalice','xv':'broken host, frozen Blood','xvi':'spilling the Blood, falling host'}
SPECIAL={
'defectus-ix-4':('NOT IMPL.','data/ordo.js communion.adv[21-25] (one text for every Mass); no case for Dec25_1/Dec25_2 in app.js drawOrdo',
 '"Si plures Missas in una die celebret, ut in Nativitate Domini: in unaquaque Missa abluat digitos super aliquod vas decens, et in ultima tantum percipiat digitorum ablutionem": at the 1st and 2nd Mass of Christmas (and of All Souls, S1102, S1102_2, when one priest says the three) the Full directions still give the usual ablutions. The Missal spells it out in the 1st Mass of Christmas (M39 pp. 19-20, after the Communicantes: "Sacerdos tres Missas celebraturus in hac die, in prima Missa ... primam ablutionem super digitos recipiat in vasculo decente ... infundat in eo vinum et aquam pro secunda Missa ... Eodem prorsus modo faciat in secunda Missa pro tertia: in qua, loco primae ablutionis, recipiat in calice ex vasculo depositas priores digitorum ablutiones"); this rubric is on neither the Mass page nor the Order of Mass (grep data/, js/). Proposed: in drawOrdo, for Dec25_1 and Dec25_2 replace communion.adv[21-25] by that rubric, and for Dec25_3 the first ablution by the one from the vessel. All Souls: ask (Q7). Low priority'),
'defectus-x-5':('N.A.','','hour of Mass ("ab aurora usque ad meridiem"); the site gives no hours (Rubr. XVIII, section 1)'),
'defectus-xi-1':('N.A.','','Matins and Lauds said before Mass (cf. praeparatio-ii-1)'),
'defectus-xii-1':('N.A.','','the Low Mass form always assumes a server'),
'defectus-xvi-12':('N.A.','','refers to the Ritus servandus (section 2)'),
}
rows=[]; cnt=collections.Counter()
for i,pg,la,en in paras:
    if not i.startswith('defectus-'): continue
    v,ev,note=SPECIAL.get(i,('N.A.','','%s: the conduct of the celebrant in an accident; nothing on the site depends on it'%TOPIC[i.split('-')[1]]))
    cnt[v.split(' ')[0]]+=1
    rows.append('| %s | %s | %s | %s | %s |'%(i,pg,v,ev,note))
print('\n'.join(rows)); print(); print(dict(cnt))
