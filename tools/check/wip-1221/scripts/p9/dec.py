# accents read on the page images (vol. 1): P = as the page (machine reading) has it, E = as the eye-read text of the other printing
DEC={
'04-20':'Veníte P|quadraginta P|millia E|ierit E|divinitus P|cervical E|effigiem P|fixisset P|demisisset E|Benedictus P|ministrábat P|sublime E|benedicit E|Filium E',
'04-29':'Antiochíæ P|didicisset P|didicisse P|Adoléscens P|prædixerat E|fidei P|spiritu E|rigidus P|invictus E',
'04-30':'Catharinæ E|Cinerum P|perduxisse P|crucifixum E|minuisset E|contigisse E|retulisset E|Doctrína E|prophetiæ E|ætatis E|circiter P|rationem E',
'05-05':'ipsius P|continuum E|ardentissimus E|Philosophiæ E|theologiæ E|auditorum E|officium P|discrimine P|adscriptus E|disciplina P|Echinadas E|Mariæ E|benedicti E',
'05-10':'civitātis E|Benedictio E|sanctitatis E|matutinis E|lectioni E|parietem P|Disciplínæ P|incinctus E|officia E|demissíssime P|Maii P|conspicuus E|vestivi E|mirabilium E|certasset E|consummasset E',
'05-03':'Divinitātis E|potestātis E|circumcisi P|Domínicæ P|fuisset P|Domínica P|surrèxit E|sanctíssimum P|vivificæ E|particulæ E|sustinuit E',
'05-01':'obtigisset E|venisset E|præfuisset E|Philippe E',
'05-02':'ipsius P|matutina E|Alexandro E|Arii P|deínceps P',
'05-09':'ipsius E|adeptus E|scientia E|Basilío P|deinde P|seditio P',
'05-04':'Augustini P|dupliciter P|marito P|Episcopum P|fecisset P|privatis E|constitissent P|defecisset E',
'05-11':'triginta P|fuerant E|distribuit E|enituit E|offendisset P|Conditióne P|sacríficium E',
'05-12':'expeditam P|affligere E|lèctulo E|invicta P|opinio P',
'05-14':'Vaozélae P|prophetiæ E|placidissime E|Benedictus P|Offícium E',
'05-07':'Virginem P|ætātis E|Ancilláre P|offícium P|Christianus E|círciter P|prophetiæ E|fierent P|Eucharístia P|nihilque P|perdítos P|rationem E'}
DEC={d:dict(x.rsplit(' ',1) for x in v.split('|')) for d,v in DEC.items()}
