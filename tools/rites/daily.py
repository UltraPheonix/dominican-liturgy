# The prayers of the day (Joseph, 25 Dec 2026: "Have you added office for the dead and other cool rites"): morning and evening prayers (Exercitium quotidianum, serotinum), the Salutation of the Name of Mary
# of Blessed Jordan and the prayers on the Passion, from the Officium Beatæ Mariæ Virginis of the Order (Reimprimatur fr. Raphael Pierotti O.P., 1895), pp. 218-259. Read by tools/rites/build.py; the texts are in daily.txt.
# What the book gives by "etc." or by the number of a page is written out here from the place it names, inside [+ ]. The psalms and the Our Father, Hail Mary and Creed: the Breviary of 1909, as on the rest of the site.
import json, os, re
import officiola as o, blessings
from officiola import L, COM, D, bare, flat, src
from ends import ends
def ref(n): return [x.replace('† ', '').strip() for x in blessings.psalter('1909', n)]
star = lambda t: t.replace(' * ', ' ⁎ ')
B1 = 'Breviarium 1909, vol. 1, p. 1 (pdf 87)'
PATER = ('Pater noster[+, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris. Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen].',
         'Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses, as we forgive those who trespass against us; and lead us not into temptation, but deliver us from evil. Amen.')
AVE = ('Ave María[+ grátia plena, Dóminus tecum, benedícta tu in muliéribus, et benedíctus fructus ventris tui Jesus. Sancta María Mater Dei ora pro nobis peccatóribus, nunc et in hora mortis nostræ. Amen].',
       'Hail Mary, full of grace, the Lord is with thee: blessed art thou among women, and blessed is the fruit of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, now and at the hour of our death. Amen.')
CREDO = ('Credo[+ in Deum Patrem omnipoténtem, Creatórem cæli et terræ, Et in Jesum Christum Fílium ejus únicum, Dóminum nostrum, Qui concéptus est de Spíritu sancto, natus ex María Vírgine, Passus sub Póntio Piláto, crucifíxus, mórtuus et sepúltus; Descéndit ad ínferos, tértia die resurréxit a mórtuis: Ascéndit ad cælos, sedet ad déxteram Dei Patris omnipoténtis: Inde ventúrus est judicáre vivos et mórtuos. Credo in Spíritum sanctum, Sanctam Ecclésiam cathólicam, sanctórum communiónem, Remissiónem peccatórum, Carnis resurrectiónem, Vitam ætérnam. Amen].',
         'I believe in God, the Father almighty, Creator of heaven and earth: and in Jesus Christ, his only Son, our Lord: who was conceived by the Holy Ghost, born of the Virgin Mary, suffered under Pontius Pilate, was crucified, dead, and buried. He descended into hell; the third day he rose again from the dead: he ascended into heaven, sitteth at the right hand of God the Father almighty: from thence he shall come to judge the living and the dead. I believe in the Holy Ghost, the holy Catholic Church, the communion of Saints, the forgiveness of sins, the resurrection of the body, and life everlasting. Amen.')
STELLA = [('Ave maris stella, / Dei mater alma, / Atque semper virgo, / Felix cæli porta.', 54), ('Sumens illud Ave / Gabriélis ore, / Funda nos in pace, / Mutans nomen Evæ:', 54), ('Solve vincla reis, / Profer lumen cæcis, / Mala nostra pelle, / Bona cuncta posce.', 54), ('Monstra te esse matrem: / Sumat per te preces, / Qui pro nobis natus / Tulit esse tuus.', 55),
          ('Virgo singuláris, / Inter omnes mitis, / Nos culpis solútos, / Mites fac et castos.', 55), ('Vitam præsta puram, / Iter para tutum: / Ut vidéntes Jesum, / Semper collætémur.', 55), ('Sit laus Deo Patri, / Summo Christo decus, / Spirítui Sancto, / Tribus honor unus. Amen.', 55)]
MARMAT = ['María mater grátiæ[+, / Mater misericórdiæ, / Tu nos ab hoste prótege, / Et hora mortis súscipe.]', 'Glória tibi Dómine[+, / Qui natus es de Vírgine, / Cum Patre et Sancto Spíritu / In sempitérna sǽcula. Amen.]']
IND = {'angele': ('Recitantibus Orat. *Angele Dei* etc. conced. 100 dier. Ind.; plenar. vero 2 Oct. et semel in mense iis, qui per integrum ann. vel mens. contin. mane et vespere illam recitav., Ecclesiamque visitav.; *Plen.* denique in *Articulo mortis.* (S. C. Indulg. 15 Maii 1821).',
                  'To those who say the prayer *Angel of God* an indulgence of 100 days is granted; a plenary one on 2 October, and once a month, to those who through a whole year or month without a break have said it morning and evening, and have visited a church; and lastly a plenary one at the hour of death (Sacred Congregation of Indulgences, 15 May 1821).', 'a grant of 1821'),
       'salve': ('Pius VI. 5 April. 1786 concessit omnibus christifid., qui corde saltem contrito devote recitaverint, matutino tempore, *Salve Regina* cum ℣℣. *Dignare me laudare* etc. et *Benedictus Deus in Sanctis suis.* ℟. *Amen;* vespere autem *Sub tuum præsidium* cum eisdem ℣℣.: 1º. Indulg. 100 dierum semel in die; 2º. Septem an. et totidem quadrag. in omnib. anni dominicis; 3º. Plenariam bis in mense (duobus tamen dominicis uniuscujusque arbitrio eligendis) lucrandam ab omnib. qui memoratas preces, ut supra persolverint, dummodo vere pœnitentes, confessi ac S. Synaxi refecti, aliquandiu pias preces ad mentem S. Suæ effuderint; 4º. Plenariam (condit. ut n. 3º.) in omnib. et singulis festivitat. B. M. V. necnon in festo omn. Sanctorum; 5º. Plenariam in articulo mortis omnibus qui, tunc confessi ac S. Comm. refecti, vel saltem corde vere contrito, præfatas preces in vita recitaverint.',
                 'Pius VI, on 5 April 1786, granted to all the faithful who with at least a contrite heart devoutly say in the morning the *Hail, O Queen* with the versicles *Vouchsafe that I may praise thee* and *Blessed be God in his Saints*, ℟. *Amen*, and in the evening *We fly to thy protection* with the same versicles: 1. an indulgence of 100 days, once a day; 2. seven years and as many quarantines on every Sunday of the year; 3. a plenary one twice a month (on two Sundays which each may choose), to be gained by all who have said these prayers as above, if, truly penitent, having confessed and received Holy Communion, they pray for some time for the intention of His Holiness; 4. a plenary one (on the conditions of no. 3) on each and every feast of the Blessed Virgin Mary, and also on the feast of All Saints; 5. a plenary one at the hour of death for all who, having then confessed and received Holy Communion, or at least with a truly contrite heart, have said these prayers during life.', 'a grant of Pius VI, 1786'),
       'salutatio': ('S. Cong. Indulg. 29 Aprilis 1891 declaravit Fratres Ord. Præd. necnon ejusdem Ord. Tertiarios recitantes *Salutationem SSmi. Nominis Mariæ,* juxta proprium ritum gaudere indulgentiis universis Christifidelibus concessis recitantibus memoratas preces juxta ritum Romanum, nempe: 1º. Indulg. 7 an. et totidem quadrag. lucranda toties quoties ab eisdem alumnis, qui corde saltem contrito præfatam *Salutationem* devote recitaverint; 2º. Plenaria semel in mense, die uniuscujusque arbitrio eligendo, lucranda ab eisdem, qui mense integro memoratam *Salutationem* persolverint, dummodo præfato die vere pœnitentes ac confessi ad S. Synaxim accesserint, piasque preces etc. ad mentem S. Suæ effuderint; 3º. Plenaria in festo SS. Nominis Mariæ ab eisdem pariter lucranda, qui per annum integrum frequenter *Salutationem* præfatam recitaverint, dummodo vere pœnitentes, confessi ac communicati etc.',
                     'The Sacred Congregation of Indulgences, on 29 April 1891, declared that the friars of the Order of Preachers, and also the Tertiaries of the same Order, when they say the Salutation of the most holy Name of Mary in their own rite, enjoy the indulgences granted to all the faithful who say these prayers in the Roman rite, namely: 1. an indulgence of 7 years and as many quarantines, to be gained by them each time that with at least a contrite heart they devoutly say the Salutation; 2. a plenary one once a month, on a day which each may choose, to be gained by those who through the whole month have said the Salutation, if on that day, truly penitent and having confessed, they receive Holy Communion and pray for the intention of His Holiness; 3. a plenary one on the feast of the most holy Name of Mary, to be gained likewise by those who have often said the Salutation through the whole year, if they are truly penitent, have confessed and received Communion.', 'a grant of 1891')}
for _k, _l, _e, _y in (('conf', 'Leo XIII 19 Aug. 1882 concessit omnib. Sacerdot. recitantibus has orationes ante et post Confess. indulg. 200 dierum.', 'Leo XIII, on 19 August 1882, granted to all priests who say these prayers before and after Confession an indulgence of 200 days.', 'a grant of 1882, for priests'),
                       ('amb', 'Leo XIII 20 Decemb. 1884 concessit Sacerdot. recitant. ante Missam Indulg. 100 dierum.', 'Leo XIII, on 20 December 1884, granted to priests who say it before Mass an indulgence of 100 days.', 'a grant of 1884, for priests'),
                       ('bon', 'Leo XIII 20 Dec. 1884 concess. Sacerd. indulg. 100 dierum.', 'Leo XIII, on 20 December 1884, granted to priests an indulgence of 100 days.', 'a grant of 1884, for priests')): IND[_k] = (_l, _e, _y)
INDS = 'The book notes here an indulgence (%s). Whether it still holds is for present Church law to say.'
HYM = {}   # the English of the hymns, strophe by strophe, as the Office of 1909 has it
for l in open(os.path.join(D, 'daily_hymns.txt'), encoding='utf-8'):
    if '\t' in l: a, b = l.rstrip('\n').split('\t'); HYM[bare(a)] = b
def hy(la, p): return L('T', la, HYM[re.sub('amen$', '', bare(re.sub(r'\[\+|\]', '', la)))] + (' Amen.' if re.search(r'Amen\.\]?$', la) else ''), p, hy=1)
def psalm(n, p, wrap=False, fold=None, gl=True):
    r = {'119': '11.L119', '125': '12.L125', '122': '12.L122', '118': '11.L118c', '90': '09.L90', '50': '05.L50'}[n]; out = []
    for a, b in zip(ref(r), ref(r.replace('.L', '.E'))):
        q = dict(fold=fold, help=1, keep=1) if fold else {}
        l = L('T', '[+' + a + ']' if wrap else a, star(b), p, ve=1, **q)
        if fold: l['src'] = 'Breviarium 1909, psalter'
        out.append(l)
    if gl: out.append(dict(L('T', '[+' + ' / '.join(x[1] for x in COM['gloria']).replace(' / ', ' ') + ']', ' '.join(x[2] for x in COM['gloria']), p, ve=1), **(dict(fold=fold, help=1, keep=1, src='Breviarium 1909, psalter') if fold else {})))
    return out
def plus(w, arg, p, seen):
    """the common pieces; the Hail Mary always in full, the Our Father and Creed the first time in a part, then as the book prints them"""
    if w == 'pac' and 'pater' in seen: return [L('T', 'Pater noster. Ave María. Credo.', 'Our Father. Hail Mary. I believe in God.', p)]
    if w == 'pa' and 'pater' in seen: return [L('T', 'Pater noster. Ave María.', 'Our Father. Hail Mary.', p)]
    seen |= {'pa': {'pater', 'ave'}, 'pac': {'pater', 'ave'}, 'pater': {'pater'}, 'ave': {'ave'}, 'aves': {'ave'}}.get(w, set())
    if w == 'pac': return [L('T', *x, p) for x in (PATER, AVE, CREDO)]
    if w == 'pa': return [L('T', *x, p) for x in (PATER, AVE)]
    if w == 'pater': return [L('T', *PATER, p)]
    if w == 'paters': return [L('T', *PATER, p), L('R', 'secreto.', '*in silence.*', p, sh='The Our Father is said in silence.')][::-1]
    if w in ('ave', 'aves'): return [L('T', *AVE, p)]
    if w == 'conf': c = next(x for x in ROW if x[1].startswith('Confíteor')); return [L('T', c[1].replace('Confíteor Deo', 'Confíteor[+ Deo', 1)[:-1] + '].', c[2], p)]
    if w == 'turex':
        t = COM['tedeum'][6:]; return [L('R', '℣. Tu Rex glóriæ Christe, *usque in finem Cantici* Te Deum.', 'Thou art the King of Glory, O Christ, *to the end of the canticle* Te Deum.', p, sh='The *Te Deum*, from this verse to the end:')] + [L('T', x[1] if i == 0 else '[+' + x[1] + ']', x[2], p, ve=1) for i, x in enumerate(t)]
    if w == 'marmat': return [hy(x, p) for x in MARMAT]
    if w == 'avemaris': return [hy(x if i == 0 else '[+' + x + ']', p) for i, (x, _) in enumerate(STELLA)]
    if w == 'magnificat': return [L('T', x[1] if i == 0 else '[+' + x[1] + ']', x[2], p, ve=1) for i, x in enumerate(COM['magnificat'])] + [L('T', '[+' + ' '.join(x[1] for x in COM['gloria']) + ']', ' '.join(x[2] for x in COM['gloria']), p, ve=1)]
    if w in ('ps90', 'ps50'): return psalm(w[2:], p, fold='Psalm ' + w[2:])
    if w.startswith('ps'): z = psalm(w[2:], p, wrap=True); z[0]['la'] = z[0]['la'][2:-1]; return z
    raise ValueError(w)
ROW, T = [], {}
def read():
    r = part = None; p = 0
    for l in open(os.path.join(D, 'daily.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l.startswith('=== '): r = T.setdefault(l[4:], []); continue
        if l.startswith('-- '):
            m = re.match(r'-- (\S+) \{(\d+)\} (.*) :: (.*)$', l); p = int(m[2]); part = dict(id=m[1], la=m[3], en=m[4], rows=[]); r.append(part); continue
        k, a = l[0], l[1:].lstrip(' '); a, _, en = a.partition('\t'); q = p; m = re.match(r'\{(\d+)\} ?', a)
        if m: q = p = int(m[1]); a = a[m.end():]
        n = re.findall(r'\{(\d+)\}', a)
        if n: p = int(n[-1]); a = re.sub(r' ?\{\d+\}', '', a)
        x = (k, a, en, q); part['rows'].append(x); ROW.append(x)
read()
def lines(rows):
    out, seen = [], set()
    for k, a, en, p in rows:
        if k == '+': w, _, arg = a.partition(' '); out += plus(w, arg, p, seen)
        elif k == '!': out[-1]['note'] = a
        elif k == 'I': x = IND[a.split()[0]]; out.append(L('R', x[0], x[1], p, sh=INDS % x[2]))
        elif k == '2': la, e = a.split(' :: '); out.append(L('H2', flat(la), e, p))
        elif k == 'R': e = en.rstrip(':'); out.append(L('R', '*' + flat(a) + '*', '*' + en.replace('*', '') + '*' if '*' not in en else en, p, sh=en))
        elif k == 'H': out.append(hy(a, p))
        elif k == 'N': out.append(L('T', a, en, p, lab='Ant.'))
        elif k == 'Q': i = [bare(x) for x in ref('11.L118c')].index(bare(a.replace(' * ', ' '))); out.append(L('T', a, star(ref('11.E118c')[i]), p, ve=1))
        elif k in 'TPVA': out.append(L(k, a, en, p))
        else: raise ValueError(k)
    return out
P895 = 'Officium Beatæ Mariæ Virginis for the friars and sisters of the Order, 1895'
SAY = dict(mane=('mane', 'Exercitium quotidianum', 'Morning prayers and prayers of the day'), vespere=('vespere', 'Exercitium serotinum', 'Evening prayers'),
           salutatio=('salutatio', 'Salutatio Nominis beatæ Mariæ, a beato Jordano Ord. Præd. edita', 'The Salutation of the Name of Mary'),
           passio=('passio', 'Orationes devotissimæ de Passione Domini', 'Prayers on the Passion'), confessio=('confessio', 'Orationes ad Confessionem', 'Before and after Confession'), communio=('communio', 'Orationes ad Communionem', 'Before and after Holy Communion'),
           sancti=('sancti', 'Orationes S. Thomæ de Aquino, S. Vincentii Ferrerii et S. Pii V', 'Prayers of the Order’s Saints'),
           angustia=('angustia', 'Orationes variæ in necessitatibus', 'Prayers in time of need'))
ABOUT = dict(
    mane=[['Where it comes from', 'These are the “Exercise of every day” in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895: what to pray on waking, four points to think over, the Angelus, and short prayers for the rest of the day.']],
    vespere=[['Where it comes from', 'This is the “Evening exercise” in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895. Much of it is taken from Compline.']],
    salutatio=[['Where it comes from', 'The book gives it as the work of Blessed Jordan of Saxony, the second Master of the Order. After the hymn “Ave maris stella” come a canticle and four psalms, whose first letters in Latin spell the name MARIA: Magníficat, Ad Dóminum, Retríbue, In converténdo, Ad te levávi. The first letters of the five antiphons spell it too.'],
               ['The Glória Patri', 'The book prints it after the psalms at the pages it names. After the verses of Psalm 118, which stand here in full, it prints none.']],
    passio=[['Where it comes from', 'These are the “most devout prayers on the Passion of the Lord” in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895. Before them the book has the Canticle of the Passion, which the friars sang on Fridays after Compline: it stands with its notes on the page of the Processions.']],
    confessio=[['Where it comes from', 'These are the prayers for Confession in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895. The book gives the second as a prayer of Saint Thomas Aquinas.']],
    communio=[['Where it comes from', 'These are the prayers for Holy Communion in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895. The book gives two as prayers of Saint Thomas Aquinas, and one as a prayer of Saint Bonaventure.']],
    sancti=[['Where they come from', 'From the prayers of many kinds in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895, which gives them under the names of these Saints. Other prayers of Saint Thomas from the same book stand elsewhere here: before study, in the Morning prayers; for the forgiveness of sins, at Confession; and before and after Communion.']],
    angustia=[['Where they come from', 'From the “prayers of many kinds” in the Order’s own book of the Office of Our Lady, printed for its friars and sisters in 1895. The book names Saint Augustine for the first two and for the one for the Church. The title over them all is ours.'], ['N.', 'In the prayer in affliction, say your own name where N. stands.']])
ALL = [['What is written out', 'Where the book has “etc.” or the number of a page, the words stand here in full, from the place it names; and the endings of the prayers, which it cuts short, by the rule of the Breviary (1909, p. lxv). The Our Father, the Hail Mary, the Creed%s are in the words of the Breviary of 1909.'],
       ['The accents', 'The book prints none; they follow the Breviary.'],
       ['The notes', 'The book has none: it was made to be said. Where a piece stands with the same words in the Order’s chant books, its melody is given from there. The rest is in words.'],
       ['The English', 'The psalms and the Gospel are from the Douay-Rheims Bible%s. All else is an unofficial translation made with AI, for understanding only.']]
NOTES = json.load(open(os.path.join(D, 'daily_notes.json'), encoding='utf-8')) if os.path.exists(os.path.join(D, 'daily_notes.json')) else dict(scores={}, lines={}, noamen=[]); CH = {k: dict(v) for k, v in NOTES['scores'].items()}   # (made by daily_chant/make.py)
ALLP = [['The accents', 'The book prints none; they follow the Breviary.'], ['The English', 'It is an unofficial translation made with AI, for understanding only.']]
ALLC = [ALLP[0], ['The English', 'The first prayer, those of Saint Thomas and that of Saint Bonaventure are from “A Manual of Prayers for the Use of the Catholic Laity” (New York, 1889), as on the page of the priest’s prayers. The last is an unofficial translation made with AI, for understanding only.']]
def rite(k):
    parts = [dict(id=p['id'], la=p['la'], en=p['en'], lines=ends(lines(p['rows']), True)) for p in T[k]]; parts = o.tie(k, parts, NOTES, 'DAY_RAW')
    ab = ABOUT[k] + [[a, (b.replace(' and the Gospel are', ' are') if k == 'salutatio' else b).replace('%s', {'What is written out': ' and the two psalms before sleep' if k == 'vespere' else '', 'The English': '; “Adóro te devóte” is in the version of Gerard Manley Hopkins, of the Society of Jesus' if k == 'mane' else ', and the collect of Saint Dominic is from the Saint Dominic Missal (1959)' if k == 'vespere' else ''}.get(a, ''))] for a, b in (ALLC if k == 'communio' else ALLP if k in ('passio', 'confessio', 'sancti', 'angustia') else ALL)]
    return dict(id=SAY[k][0], title=dict(la=SAY[k][1], en=SAY[k][2]), sw=[], rows=[], editions={'1895': dict(label='1895', era='old', book=P895, la=SAY[k][1], about=ab, parts=parts)})
RITES = [rite(k) for k in T]
if __name__ == '__main__':
    for r in RITES:
        print(r['id'], [(p['id'], len(p['lines'])) for p in r['editions']['1895']['parts']])
