import json
O='/tmp/qc/out/revlat/'; d=json.load(open(O+'la_restore.json'))
V={
 155:('wrong','English: "in the time of the Arian treachery" -> "in the time of the Arian perfidy" (perfídiæ; common rule of 22 Dec.: perfídia = perfidy). The rest right and complete.'),
 158:('wrong','The page prints "Vallis umbrósæ. Festum Duplex." in both copies (p. 145, IA pdf 158; Joseph\'s copy pdf 45, no pen on it). The Latin of the site has lost "Festum" ("umbrósæ. Duplex."), and the new English follows it: "Double." -> "A double feast.". The rest right and complete.'),
 73:('right','Page cut at the left edge: "[id]est", "[fu]erit", "[C]ommemorátio" supplied; the room fits; not seen on a second copy (Joseph\'s begins at p. 64). In the book the rubric stands after the entry of 23 February, before the heading of 24 February.'),
 72:('right','in the book directly before "Favéntiæ" (23 February): place right'),
 160:('right','English right and complete. Remark: "excommunicatio latæ sententiæ" is here "by sentence already passed", three paragraphs before "incurred by the sentence itself": one English for the same words would be better.'),
 9:('right','the note begins on p. 20 ("* Ejus") and goes on in the margin of p. 21'),
 31:('right','the margin has no star before "VII Idus Augusti"; the star is in the text'),
 46:('right','"5." damaged in the clean copy, plain in Joseph\'s (pdf 119)'),
 18:('right','read to the end ("surgant.")'),
 1:('right','day right: 15 Aug. 2027 is itself a Sunday; Breviary 1909 vol. 1 pdf 58 read'),
 48:('right','clean copy p. 192: no star'),
 47:('right','star after "Lectóres", as on the page'),
 71:('right','"Paterniáni Epíscopi. ✠ / Anniversarium etc."'),
 146:('right','"Memoria." = "Commemoration."'),
 165:('right','both places seen'),162:('right','page and Errata seen'),163:('right','page and Errata seen'),164:('right','page and Errata seen'),
 70:('right','as on the clean p. 7; Joseph\'s slip has "Sint lumbi vestri."'),
}
R=[]
for i,x in enumerate(d):
    if x['office']!='1909': continue
    v,n=V.get(i,('right','')); w=(x['new'] or x['en_new'] or x.get('stands') or '').strip()
    R.append(('R%d'%i,' '.join(x['dates']),x['page'],w.replace('\n',' / ')[:70],v,n))
A={0:'Text right. Place not certain: the supplement goes on with "Pisis in Túscia sancti Torpétis", the Octave of S. Antoninus is not named there.',3:'letters lost at the cut edge of p. 3 rightly supplied'}
for i,x in enumerate(json.load(open(O+'la_additions.json'))): R.append(('A%d'%i,' '.join(x['dates']),x['page'],x['new'][:70],'right',A.get(i,'')))
E={1:'"our holy Father Dominic": the Latin has "sancti Patris Domínici" without "nostri" -> "the Third Order of the holy Father Dominic" (small)',8:'"sacras disciplínas" is plural: "the sacred disciplines" would be closer (small)',9:'as E8'}
for i,x in enumerate(json.load(open(O+'la_additions_en.json'))): R.append(('E%d'%i,' '.join(x['dates']),'English of la_additions / la_fixes',x['en_new'].strip()[:70],'right',E.get(i,'')))
R=[tuple(str(c).replace('\t',' ').replace('\n',' / ') for c in r) for r in R]
open('verdict09.tsv','w').write('record (R = la_restore.json, A = la_additions.json, E = la_additions_en.json; place in the file, from 0)\tdates (Prime)\tpage\twords\tverdict\tremark\n'+'\n'.join('\t'.join(r) for r in R)+'\n')
print(len(R),[r[0] for r in R if r[4]=='wrong'])
for i,x in enumerate(json.load(open(O+'la_additions_en.json'))): print(i,x['dates'],x['en_new'].strip()[:40])
