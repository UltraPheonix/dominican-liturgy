# What the one who gives a rite needs before he begins: what he wears, what stands ready, who may give it (js/rites.js shows it over the text: "Before you begin").
# Nothing here is new: every word comes from the rubrics of that rite, and the rubrics it replaces are marked top=1 (they stand in the text only when the rubrics are shown in full). 22 Dec 2026
import re
FAC = 'This blessing is given by Bishops, by Prelates, or by others who have the faculty; Prelates of an Order, only for their own churches.'
TOP = {   # the rubric -> what it says in the list ('' = the list says it already)
 'The priest wears a stole, as in every blessing.': '', 'The priest, wearing a stole, says:': '', 'The priest wears a violet stole.': '',
 FAC: ('who', 'Bishops, Prelates (those of an Order only for their own churches), and others who have the faculty'),
 'Any priest can give this blessing privately.': ('who', 'Any priest, privately'),
 'This blessing belongs to Prelates, or to those who have faculty from them.': ('who', 'Prelates, and those who have faculty from them'),
 'Only priests of the Order can use this form. Other priests need leave from the Master of the Order.': ('who', 'Priests of the Order; other priests with leave from the Master of the Order'),
 'Stole and holy water may be used or left out.': ('@rosf=short', {'note': 'The stole and the holy water may be left out.'})}
HAVE = {'aqua': 'Water and salt', 'domalio': 'Holy water', 'aqpet': 'The water, and the relics of Saint Peter Martyr', 'dompasc': 'Water from the blessing of the font, taken before the chrism was poured in', 'aqvinc': 'The water, and a relic or an image of Saint Vincent',
        'extem': 'A cross, holy water',   # (Breviarium 1909, p. 225*)
        'mulier': 'Holy water; a lighted candle for the mother', 'blas': 'The candles, holy water', 'agri': 'Holy water; a blessed image of Saint Vincent'}


EXTRA = {'vestim': dict(who='Prelates, and those who have faculty from them'),   # (Formularium 1913, p. 42, note)
         'exsat': dict(wear='Violet stole', note='The stole: the Order’s Cæremoniale (1869, n. 567).', who='Secular priests, with authority for it from the Ordinary of the place; priests of the Order, with authority for it from the Master of the Order'),   # (Breviarium 1909, p. 222*)
         'extem': dict(wear='Violet stole', note='The stole: the Order’s Cæremoniale (1869, n. 567).'),   # (exorcism)
         'mures': dict(who='A priest, only with the leave of the Ordinary'),   # (Formularium 1913, p. 24, note)
         'dompasc': dict(who='The parish priest, or another priest who has the faculty from him'),
         'papa': dict(who='A priest to whom letters of the Holy See give the power', have='The letters of the Holy See that grant the indulgence and this power, and their translation')}   # (Breviarium 1909, p. 214*)


def blessing(p):
    sh = ' '.join(l.get('sh', '') for l in p['lines'] if l['k'] == 'R'); n = {}
    n['wear'] = ('Surplice and white stole' if re.search('surplice and (a )?white stole', sh) else 'Surplice and stole' if 'surplice and stole' in sh else 'Violet stole' if 'violet stole' in sh else 'Stole' if re.search(r'\bstole\b', sh, re.I) else '')
    n['have'] = HAVE.get(p['id'], 'Holy water' if re.search('holy water', sh) else '')
    for l in p['lines']:
        if l['la'] == 'Orémus.': l['k'] = 'O'
        if l['k'] == 'R' and l.get('sh') in TOP:
            l['top'] = 1; t = TOP[l['sh']]
            if t: n[t[0]] = t[1]
    n.update(EXTRA.get(p['id'], {}))
    p['need'] = {k: v for k, v in n.items() if v}


# Read by a second reader against the books, 22 Dec 2026 (wip-qc-1221, reports/revneed): each rite's rows; a key "rite@setting=value,setting=value" holds for that setting only and replaces the row
P = 'The Prelate, or the priest charged with it'
CAMISIA = 'Camisia, surplice and stole (the colour of the Mass of the day, never black); to carry the Blessed Sacrament, the long veil on the shoulders'   # (Cæremoniale 1869, n. 566)
EXEQ = ' At the later exequies, a black cope'
CLERGY = 'the priest and the deacon: alb, stole and maniple; the subdeacon: alb and maniple; the candle-bearers: surplices; '
RITE = {
 # (Processionarium 1913, pp. 166-171; 1930, pp. 161-167)
 'anointing': dict(note='If death comes before the end: stop at once, and begin the Commendation of the soul (Subveníte).', wear='Surplice and violet stole; the two candle-bearers: surplices', who=P,
                   have='The holy Oil, six balls of cotton wool or linen in a vessel, holy water, a cross without its staff, two candles, a lantern; for washing the fingers: salt, bread, water and a towel'),
 'anointing@num=more': dict(have='The holy Oil, six balls of cotton wool or linen for each, in a vessel, holy water, a cross without its staff, two candles, a lantern; for washing the fingers: salt, bread, water and a towel'),
 'anointing@comm=yes': dict(note='If death comes before the end: stop at once, and begin the Commendation of the soul (Subveníte). For Holy Communion: another priest to bring it, two candle-bearers, a small bell, a vessel for washing the fingers, and a purificator.'),
 'anointing@death=yes': dict(who=P + '. For the blessing at the hour of death he needs the faculty from the Apostolic See'),
 # (the stole: Cæremoniale 1869, n. 543; the holy water: only in the book of 1930, and only in the whole rite)
 'dying': dict(wear='A stole', who='A priest who has the faculty for it from the Apostolic See'),
 'dying@era=new,time=whole': dict(have='Holy water'),
 'confession': dict(wear='In the church, a violet stole and the cappa'),
 'general@occ=leo': dict(who='The Superiors of the Order, or religious deputed by them; to sisters, their confessor, or another priest delegated by the Ordinary'),   # (Formularium 1913, p. 67)
 # (Processionarium 1913, pp. 163-165; 1930, pp. 158-161)
 'viaticum': dict(wear=CAMISIA + '. The candle-bearers: surplices', who=P,
                  have='A pyx with its lid, or a chalice and paten, and a clean cloth; the canopy, candles, a lantern and a small bell; holy water; cruets of wine and water. In the sickroom: a table with a clean cloth and a corporal, two candles and a crucifix, a vessel for washing the fingers, a purificator'),
 'viaticum@via=ord,era=new': dict(wear=CAMISIA, who='A priest, with one server',
                  have='A pyx with its lid, or a chalice and paten, and a clean cloth; the canopy, candles, a light and a small bell; cruets of wine and water. In the sickroom: holy water, a table with a clean cloth and a corporal, two candles and a crucifix, a vessel for washing the fingers, a purificator'),
 # (1913, pp. 174, 182, 186; 1930, pp. 171, 180, 183; Cæremoniale 1869, nn. 563, 567)
 'commendation': dict(wear='A violet stole; after death, a black one', have='A cross and holy water. After death, also the thurible and candles, the habit for the body, and a bier'),
 'commendation@dyp=sec': dict(have='A cross and holy water. After death, also the thurible and candles, and a bier'),
 'commendation@era=old': dict(note='The book of 1913 says only “a stole”. The colours are those of the book of 1930 and of the Cæremoniale.'),
 # (1913, pp. 188-193, 221-222, 302-303; 1930, pp. 186-191, 219-221, 300-301; the subdeacon: Cæremoniale 1869, nn. 541-544)
 'burial': dict(wear='To carry the body to the church, a stole. At the burial, ' + CLERGY + 'the four who carry the body: albs; the other priests: stoles.' + EXEQ,
                have='Holy water, a thurible, the cross and two candles; the Processionals. At the later exequies, also a cloth for the grave'),
 'burial@dead=extf': dict(wear='To receive the body, a stole. At the burial, ' + CLERGY + 'the other priests: stoles.' + EXEQ),
 'burial@dead=ext': dict(wear='To receive the body, a stole. For the burial itself the book names no vestments.' + EXEQ),
 'burial@dead=chi': dict(wear='The book names no vestments', have='Holy water, a thurible, the cross and two candles'),
 # (the cappa: Cæremoniale 1869, n. 571)
 'habit': dict(wear='The cappa: the one who receives, and the one who is received', have='The clothes of the Order; holy water'),
 'profession': dict(wear='The cappa: the one who receives, and the one who is professed', have='The book of the Constitutions; holy water'),
 'veil': dict(have='The veil, candles, and a cushion before the altar'),
 # the rites of the Cæremoniale (caer_text.txt): 1869, nn. 1808, 1810-1811 (pp. 538-541); 1860 (p. 559), Formularium 1913, p. 122; Breviarium 1909, pp. 236*, 239*
 'magister': dict(who='The Promoter: the Provincial, or some grave Father', have='A ring and a black biretta; the letters of institution; letters patent for the new Master'),
 'excom': dict(who='A priest who has leave from him who can give it', have='A discipline or a rod'),
 'excom@era=new': dict(who='A priest to whom the Superior has given power to absolve from the excommunication', have='A rod or cords'),
 # (Missale 1939, pp. 48, 95*-97*)
 'nuptial': dict(who='The priest who says the Mass', have='Holy water', note='Only within Mass. Without leave of the Ordinary, not from the first Sunday of Advent to Christmas Day, nor from Ash Wednesday to Easter Sunday.'),
 'visit': dict(who='The elder of the friars, who must be a priest', have='Holy water'),
 # (Formularium 1913, pp. 74, 76, 81-82; Cæremoniale 1869, nn. 1812-1815)
 'third': dict(who='A priest who has faculty from the Master General or the Provincial', wear='The cappa of the Order and a stole', have='The habit, laid at the Epistle side; two candles lighted on the altar, a candle and holy water carried by the server; where it is the custom, a lighted candle for each one received'),
 'third@act=prof': dict(have='Two candles lighted on the altar, a candle and holy water carried by the server; where it is the custom, a lighted candle and the book of the Rule for each one professed; the book of professions, and the document for each'),
 'third@act=both': dict(have='The habit, laid at the Epistle side; two candles lighted on the altar, a candle and holy water carried by the server; where it is the custom, a lighted candle for each, and the book of the Rule for each one professed; the book of professions, and the document for each'),
 'third@era=old': dict(wear='The cappa of the Order and a stole of the fitting colour', have='The habit, laid at the Epistle side; two candles lighted on the altar, a candle and holy water carried by the server; a lighted candle for the one received'),
 'third@era=old,act=prof': dict(have='Two candles lighted on the altar, a candle and holy water carried by the server; a lighted candle for the one professed; the book of professions, and the document'),
 'third@era=old,act=both': dict(have='The habit, laid at the Epistle side; two candles lighted on the altar, a candle and holy water carried by the server; a lighted candle for each; the book of professions, and the document for each'),
 # (1913, pp. 94-97; 1869, nn. 1817-1819)
 'child': dict(who='A priest', wear='Stole', have='The tunic, girdle, scapular and cappa for the child; holy water; a candle'),
 'child@on=no': dict(have='Holy water'),
 # (1913, pp. 89, 91-93)
 'tertiaries@tdo=one': dict(who='Any confessor'),
 'tertiaries@tdo=papal': dict(wear='The cappa of the Order and a white stole; a secular priest: surplice and stole'),
 # (1913, pp. 102-108; 1869, nn. 1820-1822)
 'rosary': dict(who='A priest who has the authority from the Master General', wear='A white stole', have='A rosary and a candle for each one received; holy water; the register'),
 'rosary@rdo=erect': dict(who='A priest delegated by the Master General', have='The Master General’s letters of faculty; a rosary and a candle for each one received; holy water; the register; two copies of the record of the erection'),
 'rosary@era=old,rdo=erect': dict(who='A friar with authority from the Prior of the convent in whose district the church stands, acting in the name of the Master General', wear='A stole; to receive the faithful, a white stole', have='A rosary and a candle for each one received; holy water; the register'),
 # (1913, p. 108; 1869, n. 1823)
 'confrat': dict(who='A priest duly delegated', wear='Surplice, or the cappa of the Order, and a stole', have='A lighted candle for each one received'),
 'confrat@era=old': dict(wear='Surplice and stole', have='A lighted candle for each one received; the register'),
 # (1913, pp. 109-110)
 'imelda': dict(who='A priest to whom the faculties are entrusted', have='The medal of Blessed Imelda; holy water; the sheet which attests the enrolment'),
 # (1869, nn. 1824-1829)
 'benefits': dict(who='The Prior, or one who holds his place; the Provincial for his Province, the Master for the whole Order', have='The book of the Rule and Constitutions, made ready by the Sacristan'),
 'benefits@pers=high': dict(have=''),
 # (Processionarium 1913, pp. 135-137; 1930, pp. 138-141)
 'benediction': dict(wear='The celebrant: a white cope, and the long veil on his shoulders for the blessing. The one who handles the Blessed Sacrament: surplice and stole', have='The monstrance, the corporal, incense, and the long veil'),   # (Processionarium 1913, pp. 320-322; Cæremoniale 1869, n. 1751)
 'convent': dict(who='The Prior sent with the friars, or one he names', have='Holy water and the cross'),
 # (1913, pp. 138-143; 1930, pp. 141-146)
 'legate': dict(wear='The Prior: a stole over the cappa; for greater solemnity a silk cope, and then the ministers wear surplices', who='The Prior; if the Bishop of the city or another is present, he is asked to do it',
                have='Holy water and the sprinkler, a thurible and incense, the cross, the book of the Gospels, the book for the office; a place in the choir or on the steps where the Legate can kneel'),
 'prince': dict(wear='The Prior: a stole over the cappa; for greater solemnity a silk cope, and then the ministers wear surplices', who='The Prior; if the Bishop of the city or another is present, he is asked to do it',
                have='Holy water and the sprinkler, a thurible and incense, the cross, the book of the Gospels, the book for the office; a place in the choir or on the steps where he can kneel'),
 # (1930, pp. 459-462)
 'prelate': dict(wear='As for a Legate: the Superior in a stole over the cappa, or in a silk cope with the ministers in surplices', who='The Superior receives him',
                 have='Holy water and the sprinkler, a thurible and incense, the cross, the book of the Gospels'),
 'prelate@pvis=yes': dict(wear='The Pontiff: amice, violet (or black) stole and cope, and the simple mitre; for the visit of the church, a white stole and cope. The Superior, to receive him, as for a Legate',
                         have='Holy water and the sprinkler, a thurible and incense, the cross, two candles, the book of the Gospels; the new ornaments to be blessed'),
 # (1913, pp. 143-146; 1930, pp. 146-149)
 'master': dict(who='The Provincial who holds the first place', have='The record of the election, to be read in the Chapter'),
 'prior': dict(who='The one who holds the first place', have='The record of the election, to be read in the Chapter')}
