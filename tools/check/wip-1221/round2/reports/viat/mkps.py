# writes psalms_sick.txt : the psalms the two Processionals only name, verse by verse, as the Breviary of the same edition prints them
exec(open('findps.py').read().split("if __name__")[0])
R=lambda t:[list(m.groups()) for m in (re.match(r'<n>(\d+:\d+)</n> (.*)',l) for l in t.split('\n')) if m]
P,O=S['24'],S['09']
one=lambda n:[k for k in O if k.endswith('.L%s'%n)]
EN={}
def psalm09(n):
    ks=one(n) if n!=118 else ['11.L118'+c for c in 'abcdefghijklmnopqrstuv']
    la=[]; en=[]
    for k in ks: la+=R(O[k]); en+=R(O[k.replace('.L','.E')])
    assert [x[0] for x in la]==[x[0] for x in en]; EN[n]=[re.sub(r' [*†]','',e[1]) for e in en]; return la
K24={114:['61.8988cd7f7c'],115:['61.ab33b0bfe1'],116:['61.15b6a027f8'],117:['61.5d7c2f40b4'],118:['61.55c3ef7191','61.7541082351','61.af3003a20c','61.5678c8ac9b','61.983a458cf4','61.43d5883de6','61.33ff6731ff','61.a3f2689f1a','61.90e528a0ad','61.42a14de9f4','61.3190af5c1c'],
 119:['61.e9ca84f943'],120:['62.859652dbe2'],121:['62.4b4029ff81'],122:['62.eeaef69b31'],123:['62.3929b67085'],124:['62.b78cc2fd4c'],125:['62.77b16f0226'],126:['62.387b8545c6'],127:['62.3c2ee9be46'],128:['62.ef90002621'],129:['62.172d03480d'],130:['63.d7a0e7713e'],131:['63.614516b812'],132:['63.f76a53f838'],133:['63.43f633deec']}
def psalm24(n):
    la=[]
    for k in K24[n]: la+=R(P[k])
    return la
# where the page differs from the Office's psalter on the site: (edition, psalm, old, new). Seen on the image.
FIX=[('09',118,'Hæreditáte','Hereditáte'),('09',116,'omnes pópuli.','omnes pópuli:'),('09',119,'prolongátus est: * habitávi cum habitántibus Cedar: multum','prolongátus est: habitávi cum habitántibus Cedar: * multum'),
 ('09',123,'nisi quia Dóminus erat in nobis.','nisi quia Dóminus erat in nobis,'),('09',128,'fœnum','fenum'),('09',128,'evellátur, exáruit','evellátur exáruit'),
 ('09',129,'ad te, Dómine: * Dómine, exáudi','ad te Dómine: * Dómine exáudi'),('09',129,'observáveris, Dómine: * Dómine, quis','observáveris Dómine: * Dómine quis'),('09',129,'sustínui te, Dómine','sustínui te Dómine'),
 ('09',130,'Dómine, non est','Dómine non est'),('09',131,'Meménto, Dómine, David','Meménto Dómine David'),('09',133,'in átriis domus Dei nostri.','in átriis domus Dei nostri,'),
 ('24',118,'* Ídeo scrutáta','* ídeo scrutáta'),('24',118,'attráxi spíritum. *','attráxi spíritum: *')]
# slips of the type, set right (one note, at the first verse of the psalm)
SLIP={('09',118):'The page prints “concupivi” (verse 40), “inique” (51), “æternum” (111) and “justitiam” (121) without their accents.',
 ('09',131):'The page prints “introiero” (verse 3) and “Inimicos” (18) without their accents.',
 ('24',117):'Slips of the type set right: “timet” for “timent” (verse 4), “míhi” (14), “opera” (17) and “quoniam” (29) without the accent.',
 ('24',118):'Slips of the type set right: the star is missing in verses 7 and 25, “deléxi” for “diléxi” (119), a full stop for the colon in verse 131.',
 ('24',122):'The page prints “íta” in verse 2.',('24',124):'The page prints “ét Dóminus” in verse 2.'}
B9=lambda p,f:'Breviarium 1909, vol. 1, p%s (pdf %s)'%(p,f); B4=lambda p,f:'Breviarium 1924, p%s (pdf %s)'%(p,f)
SRC={'09':{114:B9('. 130','216'),115:B9('p. 130-131','216-217'),116:B9('. 131','217'),117:B9('p. 24-25','110-111'),118:B9('p. 28-45','114-131'),119:B9('. 165*','1471'),120:B9('. 166*','1472'),121:B9('. 166*','1472'),122:B9('. 167*','1473'),123:B9('. 167*','1473'),124:B9('. 167*','1473'),
 125:B9('. 168*','1474'),126:B9('. 168*','1474'),127:B9('. 169*','1475'),128:B9('. 169*','1475'),129:B9('p. 169*-170*','1475-1476'),130:B9('. 170*','1476'),131:B9('. 173*','1479'),132:B9('. 173*','1479'),133:B9('p. 173*-174*','1479-1480')},
 '24':{114:B4('. 85','163'),115:B4('p. 85-86','163-164'),116:B4('. 67','145'),117:B4('p. 23-24','101-102'),118:B4('p. 24-38','102-116'),119:B4('. 86','164'),120:B4('. 86','164'),121:B4('. 86','164'),122:B4('. 109','187'),123:B4('. 109','187'),124:B4('p. 109-110','187-188'),
 125:B4('. 110','188'),126:B4('. 110','188'),127:B4('. 131','209'),128:B4('. 131','209'),129:B4('p. 131-132','209-210'),130:B4('. 132','210'),131:B4('. 132','210'),132:B4('. 152','230'),133:B4('. 50','128')}}
out=['# The psalms which the Processionals of 1913 and 1930 only name in the rites of the sick and the dying: the 15 Gradual Psalms (Communion of the sick) and Psalms 114-118 (Commendation of the soul).',
 '# 1913 from the Breviary of 1909, 1930 from the Breviary of 1924; every verse compared with the page image, 22 Dec 2026. Written by mkps.py from the psalter of the two Offices and the list of what the pages have otherwise.',
 '# "= edition psalm | source | note"; then verse TAB Latin TAB English (Douay-Rheims, as in the Office).']
for b,ed,fn in (('09','1913',psalm09),('24','1930',psalm24)):
    for n in list(range(119,134))+[114,115,116,117,118]:
        la=fn(n) if b=='24' else psalm09(n); en=EN[n]; assert len(la)==len(en),(b,n,len(la),len(en))
        for q in FIX:
            if q[0]==b and q[1]==n:
                h=[v for v in la if q[2] in v[1]]; assert len(h)==1,(q,len(h)); h[0][1]=h[0][1].replace(q[2],q[3])
        if b=='09':
            for v in la: v[1]=v[1].replace('Israël','Israel')
        out.append('= %s %d | %s | %s'%(ed,n,SRC[b][n],SLIP.get((b,n),'')))
        out+=['%s\t%s\t%s'%(v[0],v[1],e) for v,e in zip(la,en)]
open('psalms_sick.txt','w').write('\n'.join(out)+'\n'); print(len(out))
