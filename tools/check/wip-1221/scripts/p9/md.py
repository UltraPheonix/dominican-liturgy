import json,re
F=json.load(open('/tmp/p9/rub/final_blocks.json')); T=F['T']; B=json.load(open('/tmp/p9/rub/blocks.json'))
pg=[b['pg'] for b in B]
skip=set()
T[43]=T[43].replace('### ','')+' in Festis dicendis'; skip.add(44)
T[87]=T[87]  # noop
TAB1_COLS=["S. Mariæ in Sabbato","Dies octava 3 Lectionum","Feria major non privilegiata","Dies infra octavam simplicem non privilegiatam","Dies infra octavam solemnem non privilegiatam","Dies infra octavam Nativitatis Domini et Ascensionis","Dies infra octavam Epiphaniæ et Corporis Christi","Dies octava simplex non privilegiata","Simplex","Semiduplex","Duplex","Totum Duplex commune","Dies octava Ascensionis, vel dies octava solemnis","Dies octava Epiphaniæ et Corporis Christi","Totum Duplex II classis","Totum Duplex I classis","Feria privilegiata, Vigilia I classis, dies infra octavam Paschæ et Pentecostes","Dominica minor vel Vigilia Epiphaniæ","Dominica II classis","Dominica I classis"]
TAB1_ROWS=["Totum Duplex I classis","Totum Duplex II classis","Dies octava solemnis non privilegiata","Totum Duplex commune","Duplex","Semiduplex","Simplex","Dies octava simplex non privilegiata","Dies infra octavam solemnem non privilegiatam","Dies infra octavam simplicem non privilegiatam","Dies octava 3 Lectionum","Festum 3 Lectionum"]
L=lambda s:[int(x) if x!='?' else None for x in s.split()]
TAB1=[L("1 1 3 1 1 3 3 3 3 3 3 3 3 6 5 8 6 ? ? 6"),
      L("1 3 3 1 1 3 6 3 3 3 3 3 3 6 8 6 6 3 6 6"),
      L("1 3 3 3 3 3 4 3 3 3 3 3 7 4 4 4 0 4 4 4"),
      L("1 3 3 3 3 3 4 3 3 3 3 7 4 4 4 4 4 4 4 4"),
      L("1 3 3 3 3 3 4 3 3 3 7 4 4 4 4 4 4 4 4 4"),
      L("3 3 3 3 3 3 4 3 3 7 4 4 4 4 4 4 4 4 4 4"),
      L("3 3 3 3 3 3 4 3 7 4 4 4 4 4 4 4 4 4 4 4"),
      L("3 3 3 3 3 4 4 7 4 4 4 4 4 0 4 4 0 4 4 4"),
      L("1 3 3 3 7 4 4 4 4 4 4 4 4 4 2 2 0 4 4 4"),
      L("3 3 3 7 4 4 4 4 4 4 4 4 4 4 2 2 0 4 4 4"),
      L("1 0 0 4 4 0 0 4 4 4 4 4 4 0 4 2 0 4 4 4"),
      L("4 0 4 4 4 2 2 4 4 4 4 4 4 2 4 2 4 4 4 4")]
TAB1_KEY={1:"Officium de 1, nihil de 2.",2:"Officium de 2, nihil de 1.",3:"Officium de 1, Memor. de 2.",4:"Officium de 2, Memor. de 1.",5:"Officium de 1, Transl. de 2.",6:"Officium de 2, Transl. de 1.",7:"Officium de nobiliori, Memoria de altero.",8:"Officium de nobiliori, Translatio de altero."}
TAB2_COLS=["Dies octava et festum 3 Lectionum","S. Mariæ in Sabbato","Dies infra octavam simplicem","Dies infra octavam solemnem","Dies infra octavam privilegiatam","Simplex et dies octava simplex","Semiduplex","Duplex","Totum Duplex commune","Dies octava solemnis","Totum Duplex II classis","Totum Duplex I classis","Dominica"]
TAB2_ROWS=["Dominica","Totum Duplex I classis","Totum Duplex II classis","Dies octava privilegiata","Dies octava solemnis","Totum Duplex commune","Duplex","Semiduplex","Simplex et Dies octava simplex","Dies infra octavam privilegiatam","Dies infra octavam solemnem","Dies infra octavam simplicem"]
TAB2=[L("4 0 4 4 4 4 4 4 4 4 3 3 0"),L("2 2 2 2 4 4 4 4 4 4 4 6 4"),L("2 2 2 2 4 4 4 4 4 4 6 3 4"),L("2 2 4 4 4 4 4 4 4 4 3 3 4"),L("2 2 4 4 4 4 4 4 4 5 3 1 3"),L("2 2 4 4 4 4 4 4 6 3 3 1 3"),
      L("2 2 4 4 4 4 4 5 3 3 3 1 3"),L("4 4 4 4 4 4 5 3 3 3 1 1 3"),L("4 4 4 4 4 5 3 3 3 3 1 1 3"),L("0 0 0 0 0 3 3 3 3 3 3 3 3"),L("0 0 0 0 0 3 3 3 3 3 1 1 3"),L("0 0 0 0 0 3 3 3 3 3 1 1 3")]
TAB2_KEY={1:"Totum de sequenti, nihil de præcedenti.",2:"Totum de præcedenti, nihil de sequenti.",3:"Totum de sequenti, Memoria de præcedenti.",4:"Totum de præcedenti, Memoria de sequenti.",5:"Totum de nobiliori, Memoria de altero; in paritate nobilitatis a Capitulo de sequenti, Mem. de præc.",6:"Totum de nobiliori, Memoria de altero; in paritate nobilitatis, totum de sequenti, Memoria de præcedenti."}
json.dump({'TAB1':TAB1,'TAB2':TAB2},open('/tmp/p9/rub/tabs.json','w'))
# ---------------- markdown
out=[]
out.append("""---
title: Rubricæ generales Breviarii S. Ordinis Prædicatorum (1924)
source: Breviarium S.O.P., ed. 1924 (Theissling), pp. [17]-[54] = pdf 37-74 of b1924_part01.pdf
transcribed: 2026-12-18, from the page reading, compared word by word with a second reading (Mac Vision) and proofread page by page against the page images
conventions: |
  Latin exactly as printed (spelling, capitals, punctuation, the book's own slips kept and marked "sic").
  [x]  letters supplied where the scan is damaged and the rest of the word is legible.
  […]  text lost in the scan (not supplied).
  *x*  italic in the book.
  ℣ ℟  the versicle and response signs.
  Each paragraph keeps the book's number ("1 —"); the pdf page is given at each section.
  The two tables (pp. [49]-[50]) are given as data: rows = the first Office, columns = the second; the cell is the number of the rule in the key below each table.
use: Machine-readable companion: rubricae_generales_1924.json (same content). For the 1954 Office of dominicanrite.com these are the rules the builder follows (tools/office/b24).
---

# RUBRICÆ GENERALES BREVIARII S. ORDINIS PRÆDICATORUM
""")
sec=None
for i,t in enumerate(T):
    if i in skip or i<2: continue
    if B[i]['cat']=='Table': continue
    if i==379: break
    tt=re.sub(r'^#+\s*','',t)
    if re.match(r'^§ [IVXL]+',tt):
        out.append('\n## %s\n<!-- pdf %d -->\n'%(tt,pg[i])); continue
    out.append(tt+'\n')
out.append('\n## DUÆ TABELLÆ EX RUBRICIS GENERALIBUS BREVIARII EXCERPTÆ\n<!-- pdf 68-70 -->\n')
out.append(T[381]+'\n')
def mdtab(rows,cols,data,key,title,corner):
    s='\n### %s\n\n'%title
    s+='| %s | '%corner+' | '.join('%d. %s'%(j+1,c) for j,c in enumerate(cols))+' |\n'
    s+='|'+'---|'*(len(cols)+1)+'\n'
    for r,v in zip(rows,data): s+='| %s | '%r+' | '.join('?' if x is None else str(x) for x in v)+' |\n'
    s+='\n'+'\n'.join('%d. %s'%(k,v) for k,v in key.items())+'\n'
    return s
out.append(mdtab(TAB1_ROWS,TAB1_COLS,TAB1,TAB1_KEY,'I Tabella (p. [49], pdf 69): Si occurrat eodem die','Officium (1) \\ si occurrat eodem die (2)'))
out.append('\n? = the figure is damaged in the scan (I Tabella, Totum Duplex I classis with Dominica minor vel Vigilia Epiphaniæ, and with Dominica II classis). § XXIX n. 2-3 give the Office of the Totum Duplex I classis with Memoria of the Sunday (rule 3) for both; not supplied in the table.\n')
out.append(mdtab(TAB2_ROWS,TAB2_COLS,TAB2,TAB2_KEY,'II Tabella (p. [50], pdf 70): Quando concurrit','Officium præcedens (1) \\ cum sequenti (2)'))
out.append('\nIn II Tabella the figure that looks like 8 in the scan is 3 (the key has no 8).\n')
for i in range(385,398): out.append(('\n## %s\n<!-- pdf 71 -->\n'%T[i]) if i==385 else T[i]+'\n')
out.append('\n## MODUS TERMINANDI ORATIONES QUARUM NON PLENE FUERIT NOTATA CONCLUSIO\n<!-- pdf 73-74 -->\n')
for i in range(400,409):
    out.append(T[i]+'\n')
    if i==405: out.append(F['MT405b']+'\n')
out.append('\n## Readings: corrections and the book\'s slips\n')
C=json.load(open('/tmp/p9/rub/corr.json'))
for i,a,b,n in C:
    if a=='$$': continue
    out.append('- pdf %d: "%s" → "%s"%s\n'%(pg[i],a[:80],b[:80],(' ('+n+')') if n else ''))
out.append('- pdf 73-74: the Modus terminandi is set in two columns and the scan is damaged; read on the page image; [℟.] where the sign is not visible.\n')
open('/tmp/p9/rub/rubricae_generales_1924.md','w').write(''.join(out))
# ---------------- json
J={'title':'Rubricæ generales Breviarii S. Ordinis Prædicatorum','edition':'Breviarium S.O.P. 1924','pages':'pp. [17]-[54] (pdf 37-74)','sections':[],'tables':{},'corrections':[]}
cur={'num':None,'title':'(proœmium)','pdf':37,'paras':[]}
for i,t in enumerate(T):
    if i in skip or i<2 or B[i]['cat']=='Table': continue
    if i==379: break
    tt=re.sub(r'^#+\s*','',t)
    m=re.match(r'^§ ([IVXL]+) — (.*)$',tt)
    if m:
        if cur['paras'] or cur['num']: J['sections'].append(cur)
        cur={'num':m.group(1),'title':m.group(2),'pdf':pg[i],'paras':[]}; continue
    mm=re.match(r'^(\d+) — (.*)$',tt)
    cur['paras'].append({'n':int(mm.group(1)) if mm else None,'text':mm.group(2) if mm else tt,'pdf':pg[i]})
J['sections'].append(cur)
J['sections'].append({'num':None,'title':'Notanda in præcedentibus Tabellis ex Rubricis generalibus','pdf':71,'paras':[{'n':int(re.match(r'^(\d+)',T[i]).group(1)),'text':re.sub(r'^\d+ — ','',T[i]),'pdf':pg[i]} for i in range(386,398)]})
mt=[T[i] for i in range(400,409)]; mt.insert(6,F['MT405b'])
J['sections'].append({'num':None,'title':'Modus terminandi Orationes quarum non plene fuerit notata conclusio','pdf':73,'paras':[{'n':None,'text':x,'pdf':73} for x in mt]})
J['tables']={'I':{'title':'I Tabella: Si occurrat eodem die','pdf':69,'rows':TAB1_ROWS,'cols':TAB1_COLS,'cells':TAB1,'key':TAB1_KEY,'note':'rows = Officium 1, cols = Officium 2 (occurring on the same day); null = figure damaged in the scan'},
            'II':{'title':'II Tabella: Quando concurrit','pdf':70,'rows':TAB2_ROWS,'cols':TAB2_COLS,'cells':TAB2,'key':TAB2_KEY,'note':'rows = the preceding Office (its II Vespers), cols = the following Office (its I Vespers)'}}
J['corrections']=[{'pdf':pg[i],'read':a,'text':b,'note':n} for i,a,b,n in C if a!='$$']
json.dump(J,open('/tmp/p9/rub/rubricae_generales_1924.json','w'),ensure_ascii=False,indent=1)
print(len(J['sections']), sum(len(s['paras']) for s in J['sections']))
