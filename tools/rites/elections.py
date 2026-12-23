# The election of the Master of the Order, and of a Provincial or Conventual Prior: what is prayed and done before and after. Read by tools/rites/build.py. 22 Dec 2026.
# The Latin was read on the page images: Processionarium of 1913, pp. 143-146 (pdf = page + 16); Processionarium of 1930, pp. 146-149 (pdf = (even page + 26) / 2).
# The Veni Creator and the Te Deum, which the books name by their page, are the lines of the reception of novices (habit.py). The Cæremoniale of 1869 (nn. 1839-1846, pp. 553-555) is a third book to choose, never mixed with the two: its lines stand in caer_text.txt.
# The marks and keys are those of anointing.py and receptions.py. More:  pres  the Master elected is present | absent;  elec  a Provincial | a Conventual Prior
import caer, habit
from receptions import tools, ED, KY
from burial import PN, PNE
from sick_psalms import psalm



def lines(ed, key, val, fold, **o):   # the hymn or the Te Deum out of habit.py
    q = []
    for p in habit.HABIT['editions'][ed]['parts']:
        for l in p['lines']:
            if (l.get(key) if val is None else l.get(key) == val):
                d = {k: v for k, v in l.items() if k not in ('hy', 'if', 'g', 'ref')}; d.update(ref=1, fold=fold, **o); q.append(d)
    return q


def invoke(L, am, a, c, src48):
    ed = '1913' if a else '1930'
    q = [dict(l, ve=1) for l in lines(ed, 'hy', None, 'Veni Creátor', **c)]
    assert len(q) == 7
    p = (144, 147)
    return q + [
     L('R', 'Post Hymnum dicatur ‹*Kyrie eléison.*¦*Kýrie, eléison,*› et idem Prior Provincialis dicat ‹*Pater noster.,*¦*Pater noster,*› postea subjungat *Et ne nos indúcas in tentatiónem.*',
       'After the hymn let *Kýrie eléison* be said, and let the same Prior Provincial say *Pater noster*, then add *Et ne nos indúcas in tentatiónem.*', ([143, 144], 147), sh='After the hymn *Kýrie eléison* is said, and the Provincial says *Pater noster* and the versicles:', **c),
     L('T', '‹Kyrie eléison. [+Christe eléison. Kyrie eléison.]¦Kýrie, eléison. [+Christe, eléison. Kýrie, eléison.]›', KY[1], (143, 147), **c),
     L('T', 'Pater noster' + PN[12:].join(['[+', ']']), PNE, p, fold='Pater noster', **c),
     L('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.', p, **c), L('A', '[+Sed líbera nos a malo.]', 'But deliver us from evil.', p, **c),
     L('V', 'Emítte Spíritum tuum, et creabúntur.', 'Send forth thy Spirit, and they shall be created.', p, **c), L('A', '[+Et renovábis fáciem terræ.]', 'And thou shalt renew the face of the earth.', p, **c),
     L('V', 'Dóminus vobíscum.', 'The Lord be with you.', p, **c), L('A', '[+Et cum spíritu tuo.]', 'And with thy spirit.', p, **c), L('O', 'Orémus.', 'Let us pray.', p, **c),
     L('P', 'Deus, qui corda fidélium ‹sancti¦Sancti› Spíritus illustratióne docuísti: da nobis in eódem Spíritu recta sápere, et de ejus semper consolatióne gaudére. Per Christum Dóminum nostrum.',
       'O God, who hast taught the hearts of the faithful by the light of the Holy Ghost: give us in the same Spirit to relish what is right, and ever to rejoice in his consolation. Through Christ our Lord.', p, **c), am(p, **c)]


def master(a):
    L, am, _ = tools(a); N, Y = {'if': 'pres=no'}, {'if': 'pres=yes'}; ed = '1913' if a else '1930'
    P1 = [L('R', 'Completa Missa in Conventu ubi fit electio, Electores inclusi, antequam procedant ad electionem, dicant flexis genibus et sine cantu Hymnum ‹*Veni Creátor.* pag. 48.¦*Veni, Creátor,* pag. 153,› Priore Provinciali, qui primum locum tenuerit, dicente unum versum Hymni, et aliis respondentibus alium.',
       'The Mass being finished in the Convent where the election is held, let the electors, shut in, before they proceed to the election, say on their knees and without chant the hymn *Veni Creátor*, p. ‹48¦153›, the Prior Provincial who holds the first place saying one verse of the hymn, and the others answering the other.', (143, 146),
       sh='After the Mass, in the Convent where the election is held, the electors are shut in. Before they vote they say the hymn *Veni Creátor* on their knees and without chant. The Provincial who holds the first place says one verse and the others say the next.',
       **({'fix': 'The book prints “pag. 48”; the hymn stands on p. 148.'} if a else {}))] + invoke(L, am, a, {}, 1)
    P2 = [L('R', 'Deinde procedatur ad electionem, qua facta, convocato Capitulo, et recitato ibi processu coram Fratribus a prædicto Priore breviter et summatim, Cantor incipiat ‹*Te Deum laudámus.* p. 120.,¦*Te Deum,* p. 120,› quod Fratres devote prosequentes vadant ad Chorum, non servato processionis ordine.',
       'Then let them proceed to the election; and when it is done, the Chapter having been called together, and the record of it having been read there before the Friars by the aforesaid Prior briefly and in sum, let the Cantor begin the *Te Deum*, p. 120, which the Friars devoutly carry on as they go to the choir, the order of a procession not being kept.', (144, 147),
       sh='Then they hold the election. When it is done the Chapter is called together, and the same Provincial reads to the friars, briefly and in sum, how the election went. The Cantor begins the *Te Deum*, and the friars go on with it devoutly as they walk to the choir, in no processional order:')]
    t = lines(ed, 'fold', 'Te Deum', 'Te Deum'); k = 0
    for l in t:
        if l['k'] == 'T': l['g'] = 'td%s.%d' % (ed[2:], k); k += 1
    assert k == 29
    P2 += t + [
     L('R', 'Duo vero Priores Provinciales, qui primum locum tenuerint, unus ad dexteram Magistri, si præsens fuerit, et alius ad sinistram, ducant ipsum ante gradum Altaris, ubi flexis genibus prostratus maneat quousque infra scripta Oratio terminetur.',
       'And let the two Priors Provincial who hold the first place, one on the right of the Master, if he is present, and the other on his left, lead him before the step of the altar, where, kneeling, let him remain prostrate until the prayer written below is ended.', (144, 147),
       sh='The two Provincials who hold the first place lead the Master before the step of the altar, one on his right and the other on his left. There he kneels and stays prostrate until the prayer below is ended.', **Y),
     L('R', '¶ Si vero Magister præsens non fuerit, nihilominus post electionem convocato Capitulo, et recitato processu, cantetur ‹*Te Deum.,*¦*Te Deum,*› et eatur ad Chorum, et dicatur Versiculus ‹*Salvum fac.* cum Oratione *Concéde.,*¦*Salvum fac,* cum Oratione *Concéde,*› ut supra. Secundo tamen non oportet Fratres ad Capitulum convenire.',
       '¶ But if the Master is not present, nevertheless, the Chapter having been called together after the election, and the record read, let the *Te Deum* be sung, and let them go to the choir, and let the versicle *Salvum fac* be said with the prayer *Concéde*, as above. But the Friars need not come together to the Chapter a second time.', (145, 148),
       sh='If the Master is not present, the Chapter is called all the same, the record is read, the *Te Deum* is sung on the way to the choir, and the versicle and the prayer below are said. But the friars need not come to the Chapter a second time.', **N),
     L('R', 'Finito ‹*Te Deum.,*¦*Te Deum,*› immediate primus Prior de duobus prædictis dicat:', 'The *Te Deum* being ended, let the first Prior of the two aforesaid at once say:', (144, 147), sh='As soon as the *Te Deum* is ended, the first of the two Provincials says:'),
     L('V', 'Salvum fac servum tuum.', 'Save thy servant.', (144, 147), tone='v'), L('A', 'Deus meus sperántem in te.', 'Who hopeth in thee, O my God.', (144, 147), tone='v'),
     L('V', 'Dóminus vobíscum.', 'The Lord be with you.', (144, 147), tone='v'), L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', (144, 147), tone='v'),
     L('R', 'Postea dicat sequentem Orationem eo modo quo dicuntur Orationes ad Horas:', 'Then let him say the following prayer in the way in which the prayers are said at the Hours:', (144, 147), sh='Then he says this prayer in the way the prayers are said at the Hours:'),
     L('O', 'Orémus.', 'Let us pray.', (144, 147)),
     L('P', 'Concéde, ‹quæsumus¦quǽsumus›, omnípotens Deus: ut fámulum tuum, quem ad régimen animárum nostrárum elégimus, dono tuæ grátiæ prosequáris † ut te largiénte, cum ipsa nostra electióne tibi placeámus: Per Christum Dóminum nostrum.',
       'Grant, we beseech thee, almighty God: that thou wouldst follow with the gift of thy grace thy servant, whom we have chosen for the rule of our souls † that by thy bounty we may, with this our choice, be pleasing to thee: Through Christ our Lord.', (144, 147), tone='p'), am((144, 147))]
    P3 = [
     L('R', 'Postmodum duo prædicti Priores erigant eum, et ducant ad Chorum et collocent in sede sua.', 'Afterwards let the two aforesaid Priors raise him up, and lead him to the choir and place him in his seat.', (144, 148), sh='Then the two Provincials raise him up, lead him to the choir and place him in his seat.', **Y),
     L('R', 'Interim pulsato iterum Capitulo, postquam Magister fuerit in sede sua, conveniant Fratres ad Capitulum sine processionis ordine, Magistro ultimo eunte. Cumque in Capitulum venerint, Magister, sedens in sede sua, Fratrum orationibus se recommendet, et alia, si qua voluerit proponere, proponat.',
       'Meanwhile, the signal for the Chapter having been rung again, after the Master is in his seat, let the Friars come together to the Chapter without the order of a procession, the Master going last. And when they have come into the Chapter, let the Master, sitting in his seat, commend himself to the prayers of the Friars, and set forth other things, if there are any he wishes to set forth.', (145, 148),
       sh='When the Master is in his seat, the signal for the Chapter is rung again. The friars go there in no processional order, and the Master goes last. In the Chapter the Master, seated in his place, commends himself to the prayers of the friars, and speaks of anything else he wishes.', **Y),
     L('R', 'Completo Capitulo, surgat Magister et dicat', 'The Chapter being ended, let the Master rise and say', (145, 148), sh='When the Chapter is ended the Master rises and says:', **Y),
     L('V', 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.', (145, 148), **Y), L('A', 'Qui fecit cælum et terram.', 'Who made heaven and earth.', (145, 148), **Y)]
    return [dict(id='inv', la='In electione Magistri Ordinis.', en='Before the election', lines=P1), dict(id='tedeum', la='', en='After the election: the Te Deum and the prayer', lines=P2), dict(id='chap', la='', en='The Chapter', lines=P3)]


def prior(a):
    L, am, _ = tools(a); P, C = {'if': 'elec=prov'}, {'if': 'elec=prior'}; ed = '1913' if a else '1930'
    P1 = [L('R', 'Completa Missa de Spiritu ‹sancto¦Sancto›, fiat invocatio Spiritus ‹sancti¦Sancti›, sicut in electione Magistri Ordinis dictum est.', 'The Mass of the Holy Ghost being finished, let the invocation of the Holy Ghost be made, as was said in the election of the Master of the Order.', (145, 148),
       sh='After the Mass of the Holy Ghost, the Holy Ghost is invoked as at the election of the Master of the Order: the electors, before they vote, say the hymn *Veni Creátor* on their knees and without chant. The one who holds the first place says one verse and the others say the next.')]
    inv = invoke(L, am, a, {}, 0)
    for l in inv:
        l['ref'] = 1
        if l['k'] == 'R': l['sh'] = l['sh'].replace('the Provincial says', 'the one who holds the first place says')   # (here he need not be a Provincial)
    P1 += inv
    P2 = [L('R', 'Completa electione, convocatisque Fratribus ad Capitulum, et recitato processu electionis, incipiat Cantor ‹Psal. *Laudáte Dóminum, omnes gentes.*¦Psalmum *Laudáte Dóminum, omnes Gentes,*› in ea voce qua dici solet ad *Pretiósa;* et Conventus prosequatur Psalmum cum *Glória Patri,* dextro Choro dicente primum Versum.',
       'The election being finished, and the Friars having been called together to the Chapter, and the record of the election having been read, let the Cantor begin the psalm *Laudáte Dóminum, omnes gentes*, in that voice in which it is wont to be said at *Pretiósa;* and let the Convent go on with the psalm with *Glória Patri*, the right choir saying the first verse.', (145, 148),
       sh='After the election the friars are called together to the Chapter, and the record of the election is read. The Cantor begins the psalm *Laudáte Dóminum omnes gentes* in the tone in which it is said at *Pretiósa*, and the Convent goes on with it, with *Glória Patri.* The right side of the choir says the first verse.', **P),
     L('R', '¶ In electione Prioris conventualis, completa electione, Fratribus convocatis ad Capitulum recitatoque processu breviter, dicatur legendo Psalmus *Laudáte Dóminum omnes ‹gentes.,*¦Gentes,*› dextro Choro dicente primum Versum, deinde *Glória Patri.*',
       '¶ In the election of a Conventual Prior, the election being finished, the Friars having been called together to the Chapter and the record briefly read, let the psalm *Laudáte Dóminum omnes gentes* be said by reading it, the right choir saying the first verse, then *Glória Patri.*', (146, 149),
       sh='After the election of a Conventual Prior the friars are called together to the Chapter, and the record is briefly read. The psalm *Laudáte Dóminum omnes gentes* is read, not sung. The right side of the choir says the first verse. *Glória Patri* follows.', **C)]
    GL = lambda **o: L('T', 'Glória Patri[+, et Fílio, et Spirítui ‹sancto¦Sancto›. ⁎ Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', 'Glory be to the Father, and to the Son, and to the Holy Ghost. ⁎ As it was in the beginning, is now, and ever shall be, world without end. Amen.', (145, 148), ve=1, **o)
    for c, g in ((P, 'recpret%s.' % ed[2:]), (C, '')):   # sung for a Provincial, in the tone of the Pretiosa (1913, p. 388; 1930, p. 399); read for a Conventual Prior
        q = [dict(l, ref=1, **c) for l in psalm(ed, 116, '')[1:]]
        for l in q: l.pop('fold'); l.pop('help')
        q.append(GL(**c))
        if g:
            for i, l in enumerate(q): l['g'] = g + str(i)
        P2 += q
    P2 += [
     L('R', 'Quo finito, in electione Prioris Provincialis sine ‹*Kyrie eléison.* et sine *Pater noster.*¦*Kýrie, eléison,* et sine *Pater noster,*› Vicarius Prioris Provincialis, si non est electus, alias Prior Conventualis, vel qui primum locum tenet, dicat legendo:',
       'When this is ended, in the election of a Prior Provincial, without *Kýrie eléison* and without *Pater noster*, let the Vicar of the Prior Provincial, if he has not been elected, otherwise the Conventual Prior, or he who holds the first place, say by reading:', (145, 148),
       sh='After the psalm there is no *Kýrie eléison* and no *Pater noster.* The Vicar of the Provincial reads what follows. If the Vicar himself has been elected, the Conventual Prior reads it, or the one who holds the first place:', **P),
     L('V', 'Confírma hoc, Deus, quod operátus es in nobis.', 'Confirm this, O God, which thou hast wrought in us.', (145, 148), **P), L('A', 'A templo sancto tuo quod est in Jerúsalem.', 'From thy holy temple which is in Jerusalem.', (145, 148), **P),
     L('V', 'Dóminus vobíscum.', 'The Lord be with you.', (145, 149), **P), L('A', '‹[+Et cum spíritu tuo.]¦Et cum spíritu tuo.›', 'And with thy spirit.', (145, 149), **P), L('O', 'Orémus.', 'Let us pray.', (146, 149), **P),
     L('P', 'Concéde, ‹quæsumus¦quǽsumus›, omnípotens Deus: ut fámulum tuum, quem ad régimen animárum nostrárum elégimus, dono tuæ grátiæ prosequáris; ‹ut te largiénte cum¦ut, te largiénte, cum› ipsa tibi nostra electióne placeámus. Per Christum [+Dóminum nostrum].',
       'Grant, we beseech thee, almighty God: that thou wouldst follow with the gift of thy grace thy servant, whom we have chosen for the rule of our souls; that by thy bounty we may, with this our choice, be pleasing to thee. Through Christ our Lord.', (146, 149), **P), L('A', '[+Amen.]', 'Amen.', (146, 149), **P),
     L('R', 'Deinde dicat', 'Then let him say', (146, 149), sh='Then he says:', **P),
     L('R', 'Postea, qui tenet Capitulum dicat ℣. *Adjutórium ‹nostrum.,*¦nostrum,*› ut supra.', 'Afterwards let him who holds the Chapter say the versicle *Adjutórium nostrum*, as above.', (146, 149), sh='Then the one who holds the Chapter says:', **C),
     L('V', 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.', (146, 149)), L('A', 'Qui fecit cælum et terram.', 'Who made heaven and earth.', (146, 149))]
    return [dict(id='inv', la='In electione Prioris Provincialis vel Conventualis.', en='Before the election', lines=P1), dict(id='after', la='', en='After the election', lines=P2)]


def rite(id, la, en, fn, sw):
    return dict(id=id, title=dict(la=la, en=en), sub='', who={}, several=0, name=0, sw=sw,
                editions=dict({'1869': dict(caer.ELECT[id]['editions']['1869'], la=caer.ELECT[id]['title']['la'])},
                              **{k: dict(label=ED[k][0], era=ED[k][1], book=ED[k][2], parts=fn(k == '1913')) for k in ('1913', '1930')}))
RITES = [rite('master', 'In electione Magistri Ordinis', 'The Election of the Master of the Order', master, [dict(id='pres', vals=[['yes', ''], ['no', '']])]),
         rite('prior', 'In electione Prioris Provincialis vel Conventualis', 'The Election of a Provincial or Conventual Prior', prior, [dict(id='elec', vals=[['prov', ''], ['prior', '']])])]
