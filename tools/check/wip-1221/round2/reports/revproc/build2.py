import json,os,sys
WT={'wt-p':'/tmp/wt-p/tools/proc/','wt-proc3':'/tmp/wt-proc3/tools/proc/'}
F=[]
def T(part,file,place,old,new,why,page,wt='wt-p',n=1):
    s=open(WT[wt]+file,encoding='utf8').read(); c=s.count(old)
    if c!=n: print('!! count',c,file,place,repr(old[:60]))
    F.append(dict(part=part,tree=wt,file='tools/proc/'+file,place=place,old=old,new=new,why=why,page=page,**({'count':n} if n!=1 else {})))
def G(part,file,place,new,why,page,tree='wt-p'):
    if not os.path.exists('/tmp/qc/out/revproc/'+new): print('!! no file',new)
    F.append(dict(part=part,tree=tree,file=file,place=place,old='(whole file)',new='/tmp/qc/out/revproc/'+new,why=why,page=page))
P='proc_data.py'
# ---------- B words
T('B',P,'Ascension, rubric of the 1st station','ante exterióre introitum Ecclésiæ','ante exteriórem introitum Ecclésiæ','the page has exteriorem',47)
T('B',P,'Salve Regina, Latin','nobis post hoc exsílium osténde','nobis post hoc exílium osténde','the page prints exílium (so the chant already)',90)
T('B',P,'Lauda Sion, Latin','coherédes','cohærédes','the page prints cohærédes',65)
T('B',P,'Sacris solemniis, st. 4','Omnes ex eo bibite.','Omnes ex eo bíbite.','accent on the page',58)
T('B',P,'Sacris solemniis, st. 5','Sic sacrificium istud instítuit, Cujus officium commítti','Sic sacrifícium istud instítuit, Cujus offícium commítti','accents on the page',58)
T('B',P,'Sacris solemniis, st. 7','Sic nos tu visita, sicut','Sic nos tu vísita, sicut','accent on the page',59)
T('B',P,'Verbum supernum, st. 2','Se trádidit discipulis.','Se trádidit discípulis.','accent on the page',60)
GL='Glória Patri, et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.'
GE='Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, and now, and always, and for ever and ever. Amen.'
T('B',P,'Rogations, Exsurge, Latin','annuntiavérunt nobis. Glória Patri. Sicut erat. Repetitur Exsúrge.','annuntiavérunt nobis. '+GL+' Repetitur Exsúrge.','the page prints it whole, under its notes',124)
T('B',P,'Rogations, Exsurge, English','our fathers have declared to us. Glory be. As it was. Arise is repeated.','our fathers have declared to us. '+GE+' Arise is repeated.','whole, as the Latin',124)
T('B',P,'Purification, Nunc dimittis, Latin','Lumen. ℣. Glória Patri. Lumen. ℣. Sicut erat. Lumen.','Lumen. ℣. Glória Patri, et Fílio, et Spirítui sancto. Lumen. ℣. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen. Lumen.','the page prints both verses whole, under their notes',68)
T('B',P,'Purification, Nunc dimittis, English','A light. ℣. Glory be. A light. ℣. As it was. A light.','A light. ℣. Glory be to the Father, and to the Son, and to the Holy Ghost. A light. ℣. As it was in the beginning, and now, and always, and for ever and ever. Amen. A light.','whole, as the Latin',68)
T('B',P,'Pange lingua, st. 5, English','Down in adoration falling, let us venerate so great a Sacrament; let the ancient rite give way to the new; let faith supply what the senses fail to grasp.','Therefore let us, bowed low, venerate so great a Sacrament; and let the ancient teaching give place to the new rite; let faith supply for the failing of the senses.','exact (Tantum ergo … cérnui; documéntum; Sénsuum deféctui); the same words as in the section of the Blessed Sacrament (proc3)',56)
T('B',P,'Corpus Christi, rubric, English','is kept (Appendix, p. 320).','is kept (p. 320: the section The Blessed Sacrament, below).','p. 320 is no appendix; the section now stands on this page (if proc3 goes live)',52)
T('B',P,'Purification, English of the rubric','When the antiphon is finished, the candle-bearers, the cantor prompting them, say:','When the antiphon is finished, the candle-bearers, the cantor giving them the note, say:','one English for Cantore eis deferente on the whole page',72)
T('B',P,'Ascension, English of the rubric','the candle-bearers, the cantor prompting them, say the following versicle:','the candle-bearers, the cantor giving them the note, say the following versicle:','the same',50)
T('B',P,'Litany of Loreto, prayer Gratiam, English','be brought to the glory of His Resurrection.','be brought to the glory of the resurrection.','ad resurrectiónis glóriam: no "His"',95)
T('B',P,'Litany of Loreto, list'," ('*', 'Added after 1913 (typed into the scanned copy):', '*', 'Added after 1913 (typed into the scanned copy):'),\n ('Regína in cælum"," ('*', 'Added in the Processionarium of 1930, p. 94:', '*', 'Added in the Processionarium of 1930, p. 94:'),\n ('Regína sacratíssimi Rosárii,', ORA2[0], 'Queen of the most holy Rosary,', ORA2[1]),\n ('Regína pacis,', ORA2[0], 'Queen of peace,', ORA2[1]),\n ('*', 'Added after 1913 (typed into the scanned copy):', '*', 'Added after 1913 (typed into the scanned copy):'),\n ('Regína in cælum",'the next edition of the same book has these two; "nothing left out"','1930 p. 94')
T('B',P,'whole file (all is from the book of 1913)','ǽ','æ','your decision (3): the type of 1913 prints no accent on æ (seen on pp. 50, 67, 72, 90, 95, 128); proc1, proc2 and proc3 write it so already. Replace ALL',"50-131",n=open(WT['wt-p']+P,encoding='utf8').read().count('ǽ'))
# ---------- B chants
S='strokes: every short stroke stood at the top of the staff or as another kind; now each has the length and place of the page'
for n,pg,w in (('asc_viri','46-47',S+'; one liquescent'),('asc_omnis','48',S),('asc_nonconturbetur','48-49',S+'; flats to the end of the staff (5 places were sung B natural)'),('asc_orex','50',S),
 ('cc_respexit','51-52',S),('cc_accepit','52-53',S),('cc_unus','53-54',S+'; the page has a NATURAL before par(ticipámus) and before (páu)pe(ri), the file had a flat: both were sung wrong'),
 ('cc_osacrum','54',S+'; the flat before (al)le(lúia) was missing and four flats to the end of the staff'),('cc_osacrum_sine','54',S),('cc_pange_v','56','the stroke after each first and fourth line stands from line 2 to line 4 region (middle), not at the bottom'),
 ('cc_sacris','58-59','words only: sacrifícium, offícium, bíbite, vísita; all notes and strokes were right'),('cc_verbum','60','words only: discípulis; all notes and strokes were right'),('cc_lauda','61-65',S+' (48 strokes); ce-na, ce-næ as printed'),('cc_oquam','65-66',S),
 ('pur_lumen','67-68',S+'; double bar after sancto'),('pur_ave','69',S+'; flat again after the stroke in plena'),('pur_adorna','69-70',S+'; the stroke before mundi was missing; por(ta) has a liquescent at its end'),('pur_responsum','70-71',S),('pur_hodie','72',S),
 ('salve_regina','89-90',S),('inviolata','94-95',S),('rog_exsurge','124-125',S+'; the stroke in the last allelúia was missing'),('lit_miserere','126',S),
 ('lor_agnus','93','the note of qui, hidden in our copy of 1913, from the Processionarium of 1930, p. 94, which prints the same melody whole'),('lor_invocation_regina','1930 p. 94','two invocations of the edition of 1930 added, on the same formula')):
    G('B','tools/proc/gabc/'+n+'.gabc',n,'newb/'+n+'.gabc',w,pg)
G('B','gabc/op-pange-iii.gabc','Pange lingua, mode 3','newb/op-pange-iii.gabc','the flat stands on the page before the third note (lin-gua); in the file it stood on the first word and did not reach the second: the E was sung natural in all six stanzas. This file serves the Triduum page too','55')
for n in ('ex_ecclesia','ex_pestilentia','ex_rege','ex_turcas'):
    G('B-JOSEPH','tools/proc/gabc/'+n+'.gabc','versicle that ends on a monosyllable (nos, te)','newb_decide/'+n+'.gabc','p. 396 "Item alia differentia" prints this ending (mandávit de te: G F, up to the tenor) and pp. 132-134 print its sign, the colon, after just these versicles. The site has sung them straight on (Joseph, 27 Nov, on the word that the book has no example): he must be told',"132-134, 396")
F.append(dict(part='B',tree='wt-p',file='tools/proc/gabc/*.gabc (ani_ev5 ani_or1 ani_or2 ani_or5 ani_or6 ex_ecclesia ex_orationes ex_papa ex_pestilentia ex_rege lit_libera lit_sancti tone_asc_oratio tone_lor_gratiam tone_pur_erudi tone_salve_concede tone_salve_dominici)',place='17 files, 21 places',old='ǽ',new='æ',why='your decision (3), replace ALL; check gen_tones.js, gen_ex.js if they write these files again',page='as the pages print'))
if __name__=='__main__':
    json.dump(F,open('/tmp/qc/out/revproc/fixes2.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(F))
