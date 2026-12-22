import json
d=json.load(open('/tmp/qc/out/revlat/la_restore.json'))
V={ 79:('wrong','Latin: the page (1925 p. 302, pdf 168 L) has "tum ipsum óppidum in eo loco paulátim exstrúctum."; the record drops "loco" (the old text had it). English: "gradually built up around it" -> "gradually built up in that place". The same fault stands on 2027-11-22 (tools/office/mart25/mart1925.json, 11-23), from where it was copied. All the rest right.'),
 80:('wrong','Latin: the page (1925 p. 306, pdf 170 L) has "fastis adjúnxit"; the record has "adiúnxit". The same on 2027-11-27 (mart1925.json, 11-28). All the rest right, English right.'),
 81:('wrong','The line "Domínica prima Advéntus Dómini nostri Jesu Christi." / "The first Sunday of the Advent of our Lord Jesus Christ." is not in the book: neither on 29 Nov. (pdf 170) nor in its list of the movable feasts (pp. xxi-xxiii, pdf 15 R, 16 L, 16 R); 2027-11-27, eve of Advent Sunday, rightly has none. It must go out. "Vigília sancti Andréæ Apóstoli." is under black ink in 1925 and comes from 1890: the source line of the day must say so (the day of 2026 has no source line, that of 2027 has). All the rest right.'),
 82:('wrong','The page (1925 p. 323, pdf 178 R) prints the sign of a cross at the end: "recónditæ. ✠"; the record leaves it out, on 2027-12-16 also. It is the book\'s sign for a day on which the death of a Master of the Order is read after "Deo grátias" (p. 397; 17 Dec.: Fr. Hyacinth Mary Cormier, p. 406). All the rest right.'),
 142:('right','Struck through, but read letter by letter: "Sancti Stanislái, Epíscopi Cracoviénsis et Mártyris; qui sequénti die corónam martýrii consecútus est. Festum Duplex."'),
 143:('right','"Festum Totum Duplex." struck through with a pen, legible.'),
 144:('right','Text as in 1890 pp. 11-12 (IA pdf 26, 27): "martyrio" without accent and "Memoria." printed there; place right (after the Chair of S. Peter, so that "Ibídem" is Rome). NOT YET in /tmp/wt-a. The source line of the day must name S. Prisca also ("the first entry" is not enough).'),
 75:('right','Last words of the typewritten slip, right. They are of 1959 or later (John XXIII): whether they belong in the 1954 Office is for the lead.'),
 76:('right','Latin on the page: "sancti" and "Pius Duodecimus Sanctorum catalogo adscripsit" by hand (the letters partly worn), the rest printed; the English says exactly this.'),
 153:('right','English right. The Latin of the slip has "fidei integritate"; the site has "integritátis": the note must stand (it does in tools/office/martyr54.py NOTE 08-20).'),
 152:('right','1925 pdf 43 L; "sua" half lost under a pen stroke, "sua" also in 1890.'),
 77:('right','Read whole against 1925 p. 288. The rank is under ink ("Festum [ink] II classis."), not given.'),
 78:('right','Read whole against 1925 p. 290. The rank is under ink ("Festum [ink] III cl." by hand), not given.')}
R=[]
for i,x in enumerate(d):
    if x['office']!='1954': continue
    v,n=V.get(i,('right',''))
    if not n and x['verdict'].startswith('rank'): n='rank printed whole at the end of this entry; day heading seen; English right'
    if not n: n='the page begins a new paragraph here; Latin and English lines stand side by side on every day named (English breaks only)'
    R.append('\t'.join((str(i),'1954',' '.join(x['dates']),x['page'],x['new'].strip().split('\n')[-1][-45:] if x['new'] else x['en_new'].strip().split('\n')[-1][:45],v,n)))
open('/tmp/qc/out/revrest/verdict54.tsv','w').write('record (place in la_restore.json, from 0)\toffice\tdates (Prime)\tpage\twords\tverdict\tremark\n'+'\n'.join(R)+'\n')
print(len(R),sum('\twrong\t' in r for r in R))
