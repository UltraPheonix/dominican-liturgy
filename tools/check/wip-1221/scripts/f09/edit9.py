import json,re
p='/tmp/wt-f09/tools/b09/fix/s_whole.json'; s=open(p,encoding='utf-8').read(); J=json.loads(s); same=json.dumps(J,ensure_ascii=False,indent=1)==s.rstrip('\n')
print('format round-trip',same, repr(s[-20:]))
LAUS='Laus sit ætérnæ pia Trinitáti, / Cujus e cælo párilis potéstas, / Quidquid est, quidquid viget ac movétur, / Omne gubérnat. Amen.'
V=['Ad sacerdótis nova Gundisálvi / Festa, decúrsu redeúntis anni, / Cónfluat cantu résonans canóro / Turba fidélis.',
 'Áttamen plausu modulatióre / Prædicatórum sacer Ordo, cujus / Exstitit magnum decus ille, sacros / Cóncinat hymnos.',
 'Magna magnárum documénta vivens / Ante virtútum dedit: ad supérna / Regna translátus dat ubíque vitæ / Signa beátæ.',
 'Illíus nomen pópuli cadéntis / Solis, afflícti várie, salútant: / Fállitur nemo, queritúrve mæstus / Damna repúlsæ.',
 'Illíus currunt ad opem sepúlcri, / Díssiti quamvis procul, agminátim: / Nec capit duplex Amaránthus amplas / Sæpe catérvas.',LAUS]
M=['Noctis excússo médiæ sopóre, / Excitet mentes fámulus beátus: / Inque divínas pia gesta laudes / Ora resólvant.',
 'Fonte lustráli simul atque tinctus, / Péndulam passi Dómini figúram / Et Genitrícis mémori tenébat / Mente puéllus.',
 'Évidens signum, fore post utríque / Déditum cultu fámulum perénni, / Bucinatórem Crucis, et beátæ / Virginitátis.',
 'Brácari talem pópuli per omne / Tempus expérti, meminére, prisci / Túrduli; talem Tamacána felix / Prædicat ora.',
 'Usque Vaccæos modo Vettonésque / Ténditur gressu properánte fama: / Cis Tagum late, populósa transque / Mœnia complens.',LAUS]
U=['Pellit e cælo rubicúndus umbram / Lúcifer crassam, próperans reférre / Ob diem sancti bona Gundisálvi / Gáudia mundo.',
 'Júbilo mentis, bona lux Ibéris / Fulget extrémis, mérito colénda: / Nunc decet festa redimíre passos / Fronde capíllos.',
 'Nunc decet postes operíre lauris, / Et maris rorem gracilésque myrtos / Per fores passim pátulas locáre, / More triúmphi.',
 'Nunc et aulæis decoráta pictis / Templa divínos résonent honóres: / Crebra de plenis óleant acérris / Thura per aras.',
 'Sic honorátur píetas, et istud / Præmium donant áditi labóres / Pro Deo: vitæ tríbuit moléstæ / Tália Christus.',LAUS]
DIR=['Eccli. 49.','Diréctus est divínitus in pœniténtiam gentis, et tulit abominatiónes impietátis. Et gubernávit ad Dóminum cor ipsíus, et in diébus peccatórum corroborávit pietátem.']
ORA=['Ora pro nobis beáte Gundisálve.','Ut digni efficiámur promissiónibus Christi.']
G=J['B. Gundisálvi Conf. O.P.']
G.update({'v1.hymn':V,'v1.vr':ORA,'mat.hymn':M,'lesson_heads':{'1':'De libro Ecclesiástici. Cap. 6.','7':'Léctio sancti Evangélii secúndum Matthæum. Cap. 11.'},
 'laud.cap':DIR,'laud.hymn':U,'laud.vr':['Justus germinábit sicut lílium.','Et florébit in ætérnum ante Dóminum.'],
 'tert':{'cap':DIR},
 'sext':{'cap':['Eccli. 47.','Dedit in celebratiónibus decus, et ornávit témpora sua usque ad consummatiónem vitæ, ut laudárent nomen sanctum Dómini, et amplificárent Dei sanctitátem.']},
 'non':{'cap':['Eccli. 48.','Non superávit illum verbum áliquod, et mórtuum prophetávit corpus ejus. In vita sua fecit monstra, et in morte mirabília operátus est.']},
 'v2.cap':DIR,'v2.hymn':V,'v2.vr':ORA})
G['note']+=" His own hymns, chapters and versicles (21 Dec 2026, read on the page images, pdf 891-892, 895, 897-898): I Vespers p. 805, Matins p. 806, Lauds p. 811, 'AD TERTIAM. Capitulum Diréctus est ... ℟℟. et ℣℣. Horarum de Communi unius Confessoris, pag. 76*', Sext and None p. 812; II Vespers: 'Capitulum Diréctus est., Hymnus Ad sacerdótis. et ℣. Ora pro nobis., ut in j. Vesperis, pag. 805.' The words printed in capitals have their accents (Áttamen, Illíus, Évidens, Brácari, Júbilo); 'Matthæum' as printed."
if same: open(p,'w',encoding='utf-8').write(json.dumps(J,ensure_ascii=False,indent=1)+('\n' if s.endswith('\n') else ''))
q='/tmp/wt-f09/tools/b09/fix/en_lines09.json'; T=json.load(open(q,encoding='utf-8')); L=T['lines']
P='Loving praise be to the eternal Trinity, whose equal power from heaven governs all that is, all that lives and moves. Amen.'
EN={'V':['At the new feast of Gonsalvo the priest, as the year returns in its course, let the faithful throng come together, resounding with tuneful song.',
 'And yet with more melodious acclaim let the sacred Order of Preachers, whose great glory he was, sing together the sacred hymns.',
 'In life he first gave great proofs of great virtues; now, borne to the kingdoms on high, he gives everywhere the signs of his blessed life.',
 'His name the peoples of the setting sun, in their many afflictions, call upon; no one is deceived, nor does any mourner lament the loss of being turned away.',
 'To the help of his tomb they run in companies, though they dwell far away; and often the twofold Amarante cannot hold the great throngs.',P],
'M':['The sleep of midnight shaken off, let the blessed servant awaken our minds; and let his holy deeds open our lips unto the praises of God.',
 'As soon as he was washed in the cleansing font, the little child held in mindful heart the hanging image of the suffering Lord and of his Mother.',
 'A clear sign that he would afterwards be a servant given to both in unceasing worship, the herald of the Cross and of blessed Virginity.',
 'Such have the people of Braga known him through all time, and remember him, and the ancient Turduli; such does the happy shore of the Tamega proclaim him.',
 'Even to the Vaccaei now and the Vettones his fame goes forth with hastening step, filling far and wide the populous cities on this side of the Tagus and beyond.',P],
'U':['The ruddy morning star drives the thick shadow from the sky, hastening to bring back good joys to the world for the day of holy Gonsalvo.',
 'In gladness of mind this good light shines, worthy to be honoured, upon the farthest Iberians: now it is fitting to crown the flowing hair with festive leaves.',
 'Now it is fitting to cover the doorposts with laurel, and to set rosemary and slender myrtles everywhere at the open doors, as in a triumph.',
 'Now let the temples also, adorned with painted hangings, resound with the honours of God; let frequent incense from full censers give fragrance about the altars.',
 'Thus is piety honoured, and this reward is given by the labours undertaken for God: such things does Christ grant to a life of hardship.',P]}
for k,X in (('V',V),('M',M),('U',U)):
    for a,e in zip(X,EN[k]): L[a.replace(' / ',' ')]=e
L[DIR[1]]='He was directed by God unto the repentance of the nation, and he took away the abominations of wickedness. And he directed his heart towards the Lord, and in the days of sinners he strengthened godliness.'
L[G['sext']['cap'][1]]='To the festivals he added beauty, and set in order the solemn times even to the end of his life, that they should praise the holy name of the Lord, and magnify the holiness of God.'
L[G['non']['cap'][1]]='No word could overcome him, and after death his body prophesied. In his life he did great wonders, and in death he wrought miracles.'
L['De libro Ecclesiástici. Cap. 6.']='From the book of Ecclesiasticus. Chapter 6'
L['Léctio sancti Evangélii secúndum Matthæum. Cap. 11.']='Lesson of the holy Gospel according to Matthew. Chapter 11'
L['Eccli. 49.']='Ecclus. 49'; L['Eccli. 47.']='Ecclus. 47'; L['Eccli. 48.']='Ecclus. 48'
json.dump(T,open(q,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(L))
# builder
p='/tmp/wt-f09/tools/b09/build.py'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# A4
rep("    if close == 'haec': la.append('<r>℟.</r> Deo grátias.' if txt and 'Convertímini ad me, et salvi éritis.' in txt[-60:] else","    # 'Per hanc clausulam Tu autem. terminantur semper Lectiones, nisi ... ubi loco Tu autem. erit signatum ut dicatur: Hæc dicit Dóminus Deus. etc.' (vol. 1 p. 295, pdf 381)\n    haec_ = bool(txt) and 'Convertímini ad me, et salvi éritis.' in txt[-60:]\n    if close == 'haec' or haec_: la.append('<r>℟.</r> Deo grátias.' if haec_ else")
rep("    la.append('Tu autem, Dómine, miserére nostri.\\n<r>℟.</r> Deo grátias.'); en_.append('But thou, O Lord, have mercy on us.\\n<r>℟.</r> Thanks be to God.')\n    if rsp:","    if x and ok and 'Convertímini ad me, et salvi éritis.' in x['la'][-60:]: la.append('<r>℟.</r> Deo grátias.'); en_.append('<r>℟.</r> Thanks be to God.')     # p. 295, as in lesson9r\n    else: la.append('Tu autem, Dómine, miserére nostri.\\n<r>℟.</r> Deo grátias.'); en_.append('But thou, O Lord, have mercy on us.\\n<r>℟.</r> Thanks be to God.')\n    if rsp:")
# B1
rep("            vc = vc + [{'title': g_[0]['title'], 'ant': G_['v1.magn'], 'vr': ['Ora pro nobis beáte Gundisálve.', 'Ut digni efficiámur promissiónibus Christi.'], 'oratio': G_['oratio']}]",
    "            # before the octave's: 'Memoria festi Simplicis, et supra, præcedit Memoriam Octavæ non solemnis' (§ XXXIII n. 1, vol. 1 pdf 68), and the page prints\n            # the octave's as 'Deinde ... de Octava Epiphaniæ Memoria sic fiat' (p. 281, pdf 367)\n            vc = [{'title': g_[0]['title'], 'ant': G_['v1.magn'], 'vr': ['Ora pro nobis beáte Gundisálve.', 'Ut digni efficiámur promissiónibus Christi.'], 'oratio': G_['oratio']}] + vc")
open(p,'w',encoding='utf-8').write(s)
