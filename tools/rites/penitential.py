# The seven Penitential Psalms, and the Litany of the Saints with its psalm, versicles and prayers, from the Breviaries of 1909 and 1924. Read by tools/rites/build.py. 25 Dec 2026.
# The texts are in penitential.txt (the psalms compared word by word with the pages, the Litany as the two Offices of the site have it). The rubrics were read on the pages:
#   1909, vol. 1: p. 156 (Litany), pp. 193*-198* (psalms and absolution), pp. 355 and 444 (Ash Wednesday, Maundy Thursday), § XXXVIII (pp. lxiij-lxiv);  1924: pp. 164*-173*, 458, 555, § XXXIX
#   for 1924 the versicles, the prayer and the absolution stand in the Missal, as its rubric says ("ut in Missali notatum est"): Missale 1939, p. 54.
# The notes of the Litany: Processionarium 1913, pp. 126-130 (tools/proc/gabc, one score for each kind of invocation). The psalm, the versicles and the prayers of 1924 have the tone of the table, because its
# rubric says so ("Ps., VV. et Orationes cantantur ut in Mensa"); in 1909 they are said without chant (Cæremoniale, n. 675), and stand here without notes.
import json, os, re, subprocess, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(D))
PS, LT = {}, {}
for _l in open(os.path.join(D, 'penitential.txt'), encoding='utf-8'):
    _l = _l.rstrip('\n')
    if not _l or _l[0] == '#': continue
    if _l[0] == '=':
        _a = _l[2:].split(); _k = LT.setdefault(_a[1], []) if _a[0] == 'lit' else PS.setdefault(tuple(_a), []); continue
    _k.append(_l.split('\t'))
star = lambda s: s.replace(' * ', ' ⁎ ')
FIX = {('1924', '31', 'Lætámini'): 'The book prints “recte”, a slip of the type.', ('1924', '129', 'Si iniquitátes'): 'The book prints “observávéris”, with two accents.'}
YEARS = (('1909', 'old', 'Breviarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1909, vol. 1'), ('1924', 'new', 'Breviarium juxta ritum S. Ordinis Prædicatorum, Master Louis Theissling, 1924'))
GL = ('Glória Patri, et Fílio, ⁎ et Spirítui Sancto. / Sicut erat in princípio, et nunc, et semper, ⁎ et in sæcula sæculórum. Amen.',
      'Glory be to the Father, and to the Son, ⁎ and to the Holy Ghost. / As it was in the beginning, is now, ⁎ and ever shall be, world without end. Amen.')


def L(k, la, en, src, **o): return dict(dict(k=k, la=la, en=en, src=src), **o)


CH = {}
def ash():
    g = lambda f: open(os.path.join(W, 'gabc', f + '.gabc'), encoding='utf-8').read().split('%%')[1].strip().replace('\n', ' ')
    d, e, x = g('op13-ash-dv').split('(::) '), g('op-ash-exaudi'), g('op-ash-absolutio'); k, z = e.index('<sp>R/'), x.index('<sp>R/')
    return [d[0] + '(::)', '(f3) ' + d[1] + '(::)', '(f3) ' + d[2], e[:k].strip(), '(f3) ' + e[k:], x[:z].strip()]
# ---------------------------------------------------------------- the seven psalms
def psalms(y):
    import caer
    a = y == '1909'; B = 'Breviarium %s, ' % y; s = lambda p: B + ('vol. 1, ' if a else '') + 'p. %s* (pdf %d)' % (p, int(p) + (1306 if a else 1898)); choir = 'pday=cin,cena'
    R = lambda la, en, sh, src, **o: L('R', la, en, src, sh=sh, **o)
    d1, d2 = (B + 'vol. 1, p. 355 (pdf 441)', B + 'vol. 1, p. 444 (pdf 530)') if a else (B + 'p. 458 (pdf 536)', B + 'p. 555 (pdf 633)')
    ne = L('T', 'Ne reminiscáris.', 'Remember not.', s('193' if a else '164'), lab='Ant.')
    ne2 = L('T', 'Ne reminiscáris Dómine delícta nostra, vel paréntum nostrórum: neque vindíctam sumas de peccátis nostris.', 'Remember not, O Lord, our faults, nor those of our parents; neither take vengeance on our sins.', s('197' if a else '169'), lab='Ant.')
    ad = [R('Hodie, finita Nona, Fratres in choro prostrati dicant septem Psalmos Pœnitentiales, terminando quemlibet per *Glória Patri%s* et in fine %s *Ne reminiscáris%s* uti pag. %s habetur. Exsistentes vero extra chorum ad eos recitandos non teneantur.' % (('.,', 'Añam', '.,', '193⁎.') if a else (',', 'Ant.', ',', '164⁎')),
            'Today, when None is finished, the friars, prostrate in choir, say the seven Penitential Psalms, ending each with *Glory be to the Father*, and at the end the antiphon *Remember not*, as is given on p. %s. Those who are outside the choir are not bound to recite them.' % ('193⁎' if a else '164⁎'),
            'After None the friars prostrate on the forms. Those who are not in choir are not bound to these psalms.', d1, ref=1, **{'if': 'pday=cin'}),
          R('Hodie finita Nona, Fratres in Choro prostrati dicant septem Psalmos Pœnitentiales, pag. %s omisso *Glória Patri%s* subjungendo in fine %s *Ne reminiscáris.* Exsistentes vero extra Chorum ad eos recitandos non teneantur.' % (('193⁎.', '.,', 'Añam') if a else ('164⁎,', ',', 'Ant.')),
            'Today, when None is finished, let the friars, prostrate in choir, say the seven Penitential Psalms, p. %s, leaving out *Glory be to the Father*, and adding at the end the antiphon *Remember not*. Those who are outside the choir are not bound to recite them.' % ('193⁎' if a else '164⁎'),
            'After None the friars prostrate on the forms. The *Glória Patri* is left out. Those who are not in choir are not bound to these psalms.', d2, ref=1, **{'if': 'pday=cena'}),
          R('« Tunc incipiente Priore Antiphonam *Ne reminiscaris* sine cantu, prosternant se Fratres, qui in Choro sunt, super formas, et Cantor ex cujus Choro fuerit Hebdomada, incipiat Psalmum *Domine, ne in furore,* et uterque Chorus ipsum et reliquos Pœnitentiales prosequantur, alternatim dicendo Versus. »',
            '“Then, as the Prior begins the antiphon *Ne reminiscaris* without chant, let the friars who are in choir prostrate on the forms, and let the cantor of the choir whose week it is begin the psalm *Domine, ne in furore*, and let both choirs go on with it and the other penitential psalms, saying the verses in turn.”',
            'The Prior begins the antiphon, without chant; the cantor begins the first psalm, and the two sides say the verses in turn:', 'Cæremoniale 1869, n. 1377, p. 404 (pdf 431)', help=1, **{'if': choir}),
          R('« Septem Psalmi Pœnitentiales ... triginta vicibus dici debent infra annum privatim a Fratribus clericis pro suffragiis mortuorum. »', '“The seven Penitential Psalms ... must be said thirty times in the year, privately, by the clerical friars, as suffrages for the dead.”',
            'The clerical friars said them thirty times a year, each on his own, for the dead.', 'Cæremoniale 1869, n. 336 (from the Processionary and the Constitutions)', help=1, **{'if': 'pday=priv'})]
    out = []
    for i, n in enumerate(('6', '31', '37', '50', '101', '129', '142')):
        ls = (ad + [ne] if i == 0 else [])
        for v, p, la, en in PS[(y, n)]:
            f = next((t for (yy, nn, b), t in FIX.items() if (yy, nn) == (y, n) and la.startswith(b)), None)
            ls.append(L('T', star(la), en, s(p), ve=1, v=v, **({'fix': f} if f else {})))
        ls.append(L('T', GL[0], GL[1], ls[-1]['src'], ve=1, **{'if': 'pday=priv,cin'}, **({'note': 'The Breviary prints the psalms here without the *Glória Patri*; its rubrics add it to each of them on Ash Wednesday, and leave it out only on Maundy Thursday.'.replace('*', '')} if i == 0 else {})))
        if i == 6: ls.append(ne2)
        out.append(dict(id='p' + n, la='Psalmus ' + n + '.', en='Psalm ' + n, lines=ls))
    m = (lambda: s('198')) if a else (lambda: 'Missale O.P. 1939, p. 54'); q = m()
    ab = [R('%s dicta post Psalmos Pœnitentiales Aña *Ne reminiscáris.,* ut supra, subdatur a Choro:' % 'Feria quarta Cinerum et Feria quinta in Cena Domini,' if a else 'Deinde dicatur:', 'On Ash Wednesday and on Maundy Thursday, when the antiphon *Remember not* has been said after the Penitential Psalms, as above, the choir adds:' if a else 'Then is said:', 'After the antiphon the choir adds:', q),
          L('T', 'Kyrie eléison. Christe eléison. Kyrie eléison.' if a else 'Kýrie eléison. Christe eléison. Kýrie eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', q),
          R('*Pater noster.;* quo finito, dicat Prior:' if a else '*Pater noster.* Quo finito, surgat Prior, et stans supra gradus presbyterii, versa facie ad meridiem, et dexteram manum erectam habens ad Conventum, sive populum, Diacono coram eo tenente librum, dicat:',
            '*Our Father*; when it is finished, let the Prior say:' if a else '*Our Father.* When it is finished let the Prior rise and, standing on the steps of the sanctuary, facing south, with his right hand raised towards the community or the people, the deacon holding the book before him, say:',
            'All say the *Pater noster* in silence. The Prior rises and, on the steps, facing south, his right hand raised towards all, says:', q)]
    if a: ab.append(R('« Quo finito, surgat Prior, et stans super gradus Presbyterii, versa facie ad meridiem (id est ad partem Epistolæ), et dexteram manum erectam habens ad Conventum, sive populum, Diacono coram eo tenente librum, dicat: »',
                      '“When it is finished let the Prior rise and, standing on the steps of the sanctuary, facing south (that is, towards the Epistle side), with his right hand raised towards the community or the people, the deacon holding the book before him, say:”', '', 'Cæremoniale 1869, n. 1378, p. 404 (pdf 431)', help=1, x='full'))
    # (their English is that of the Saint Dominic Missal, 1959, p. 114)
    for v, r, ve, re_ in (('Et ne nos indúcas in tentatiónem.', 'Sed líbera nos a malo.', 'And lead us not into temptation.', 'But deliver us from evil.'), ('Salvos fac servos tuos.', 'Deus meus sperántes in te.', 'Save Your servants.', 'My God, who put their trust in You.'),
                          ('Mitte eis Dómine auxílium de sancto.', 'Et de Sion tuére eos.', 'Send them help, O Lord, from Your holy place.', 'And defend them out of Sion.'), ('Esto eis Dómine turris fortitúdinis.', 'A fácie inimíci.', 'Be unto them, O Lord, a tower of strength.', 'From the face of the enemy.'),
                          ('Dómine exáudi oratiónem meam.', 'Et clamor meus ad te véniat.', 'O Lord, hear my prayer.', 'And let my cry come unto You.'), ('Dóminus vobíscum.', 'Et cum spíritu tuo.', 'The Lord be with you.', 'And with your spirit.')):
        ab += [L('V', v, ve, q), L('A', r, re_, q)]
    ab += [L('O', 'Orémus.', 'Let us pray.', q),
           L('P', 'Exáudi Dómine preces nostras, et confiténtium tibi parce peccátis; ut quos consciéntiæ reátus accúsat%s indulgéntia tuæ pietátis absólvat%s' % (('', '. Per Christum Dóminum nostrum.') if a else (',', ': Per Christum[+ Dóminum nostrum].')),
             'Hear our prayers, O Lord, and forgive the sins of such as confess to You; that those whom a guilty conscience does accuse, Your forgiving mercy may absolve: through Christ our Lord.', q), L('A', 'Amen.', 'Amen.', q),
           R('Finita prædicta Oratione, faciat Prior absolutionem hoc modo:' if a else 'Finita prædicta Oratione, faciat absolutionem absque *Dóminus vobíscum,* et absque *Orémus,* hoc modo:', 'When this prayer is finished, let the Prior make the absolution in this way:' if a else 'When this prayer is finished, let him make the absolution, without *The Lord be with you* and without *Let us pray*, in this way:', 'Then he gives the absolution, without *Dóminus vobíscum* or *Orémus*:', q),
           None, L('A', 'Amen.', 'Amen.', q),
           R('« Facta Absolutione, surgant omnes. »', '“When the absolution has been made, let all rise.”', 'All rise. The ashes are now blessed, and then Mass begins.', 'Cæremoniale 1869, n. 1379, p. 405 (pdf 432)', help=1, **{'if': 'pday=cin'}),
           R('« Facta Absolutione, surgant omnes, et Prior cum Ministris in Sacristiam revertatur. »', '“When the absolution has been made, let all rise, and let the Prior return with the ministers to the sacristy.”', 'All rise, and the Prior goes back to the sacristy with the ministers. Then Mass begins.', 'Cæremoniale 1869, n. 1439, p. 420 (pdf 447)', help=1, **{'if': 'pday=cena'})]
    # the prayer and the absolution are sung in the tone of the prayers at the Hours (Processionarium 1913, p. 14; the Missal says so too): the site's own scores of Ash Wednesday
    if not a: ab.insert(next(i for i, x in enumerate(ab) if x and x['la'] == 'Dóminus vobíscum.'), R('Quæ sequuntur, dicat eo modo, quo dicuntur Orationes ad Horas.', 'What follows let him say in the way in which the prayers are said at the Hours.', 'What follows is sung in the tone of the prayers at the Hours:', q))
    i = ab.index(None); ab[i] = L('T', ABS['la'][0 if a else 1], ABS['en'], q)
    for l in ab:
        t = l['la']; N = {'Dóminus vobíscum.': 0, 'Et cum spíritu tuo.': 1, 'Orémus.': 2}.get(t, 3 if t.startswith('Exáudi Dómine preces') else 5 if t.startswith('Dóminus Jesus') or t.startswith('Dóminus Iesus') else None)
        if N is None and t == 'Amen.': N = 4
        if N is not None:
            v = CH.setdefault('cappenx' + y[2:], dict(mode='', src='Processionarium 1913, p. 14', v=ash())); v['v'][N] = caer.words(v['v'][N].replace('<sp>R/</sp>', '§').replace('<sp>V/</sp>', '§'), re.sub(r'\[\+|\]', '', t)).replace('§', '<sp>R/</sp>'); l['g'] = 'cappenx%s.%d' % (y[2:], N)
    for l in ab:
        if not a: l.setdefault('ref', 1)   # (the Missal's page, not the Breviary's)
        l.setdefault('if', choir)   # (this part only in choir on the two days)
    out.append(dict(id='abs', la='', en='The versicles, the prayer and the absolution', lines=ab))
    return out
_AB = 'Dóminus Jesus Christus, qui beáto Petro Apóstolo suo potestátem dedit ligándi atque solvéndi, ipse vos absólvat ab omni vínculo delictórum; et quantum meæ fragilitáti permíttitur, sitis absolúti ante tribúnal ejúsdem Dómini nostri Jesu Christi ab ómnibus peccátis et negligéntiis vestris: habeatísque vitam ætérnam, et vivátis in sæcula sæculórum.'
ABS = dict(la=(_AB, _AB.replace('Jes', 'Ies').replace('ejú', 'eiú').replace('sæcula ', 'sǽcula ')),
           en='May the Lord Jesus Christ, who gave to blessed Peter, His apostle, the power of binding and loosing, Himself absolve you from every bond of sin; and, as far as my frailty does allow, may you be absolved before the tribunal of Jesus Christ, our Lord, from all your sins and negligences: and hereafter possess eternal life and live forever and ever.')


# ---------------------------------------------------------------- the Litany of the Saints
# the invocations in blocks, each with its notes: (where a block begins, the scores of the Processionary)
BLOCKS = (('Kyrie', ('kyrie', 'christe_audi')), ('Pater de', ('miserere',)), ('Sancta María,', ('ora', 'ora_michael', 'orate')), ('Sancte Joánnes Baptísta', ('sancti',)), ('Sancte Stéphane', ('sancti',)), ('Sancte Silvéster', ('sancti',)),
          ('Sancte Pater Domínice', ('sancti_dominice',)), ('Sancta Anna', ('sancti_dominice',)), ('Propítius', ('propitius', 'libera')), ('Peccatóres', ('rogamus',)), ('Agnus', ('agnus',)))
norm = lambda t: re.sub(r'[^a-zæœ]', '', ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)).replace('ae', 'æ').replace('oe', 'œ').replace('j', 'i').replace('sylv', 'silv'))
TONES = os.path.join(D, 'penitential_tones.json')


def scores(names):
    """the scores of the Processionary, cut into single invocations: words -> notes"""
    out, clef = [], ''
    for n in names:
        g = open(os.path.join(W, 'tools/proc/gabc/lit_%s.gabc' % n), encoding='utf-8').read().split('%%')[1].strip().replace('\n', ' '); m = re.match(r'(\([cf]\d\)) ', g); assert clef in ('', m[1]); clef = m[1]
        P = [x.strip() for x in g[m.end():].split('(::)') if x.strip()]; i = 0
        while i < len(P):
            k = 2 if i + 1 < len(P) and P[i + 1].startswith('<sp>R/') else 1; out.append(' (::) '.join(P[i:i + k]) + ' (::)'); i += k
    return clef, {norm(re.sub(r'\([^)]*\)|<sp>[VR]/</sp>', '', x)): x for x in out}


def stops(v, line):
    """the commas and stops of the page in place of those of the score"""
    W1 = [w for w in line.split() if w != '℟.']; k = 0; out = []
    for t in v.split(' '):
        if t.startswith(('(', '<sp>')): out.append(t); continue
        q = W1[k]; k += 1; bare = re.sub(r'\([^)]*\)', '', t); assert norm(bare) == norm(q), (bare, q, line)
        m = re.match(r'(.*?)[,;:.]*(\([^)]*\))$', t); out.append(m[1] + re.search(r'[,;:.!?]*$', q)[0] + m[2])
    assert k == len(W1), (k, W1); return ' '.join(out)


def litany(y):
    import caer
    a = y == '1909'; B = 'Breviarium %s, ' % y; s = lambda p, z=0: B + ('vol. 1, ' if a else '') + ('pp. %d%s–%d%s' % (p, '' if a else '*', z, '' if a else '*') if z else 'p. %d%s' % (p, '' if a else '*')) + ' (pdf %s)' % ('–'.join(str(x + (86 if a else 1898)) for x in (p, z) if x))
    R = lambda la, en, sh, src, **o: L('R', la, en, src, sh=sh, **o)
    T = [x for x in LT[y]]; k = next(i for i, x in enumerate(T) if x[0].startswith('Kyrie eléison. ℟.')); e = next(i for i, x in enumerate(T) if x[0].startswith('Agnus')) + 3
    INV = [x for x in T[k:e] if not x[0].startswith('<n>')]; REST = T[e:] if not a else T[e:]; PSL = [x for x in T if x[0].startswith('<n>69:')]
    if a: head = [
        R('Post Completorium, quantumvis ea die solemne festum fuerit, si nihilominus die sequenti fiat Officium de Feria, legantur in Choro Litaniæ Sanctorum cum Psalmo *Deus in adjutórium.,* Precibus, ℣℣. et Orationibus, exceptis diebus in Rubrica generali § xxxviij. notatis.',
          'After Compline, however solemn the feast of that day has been, if the Office of the next day is nevertheless of the feria, let the Litany of the Saints be read in choir with the psalm *O God, come to my assistance*, the Preces, the versicles and the prayers, except on the days noted in the general rubric § XXXVIII.',
          'The friars say this in choir after Compline, without chant, when the next day’s Office is of the feria.', s(156)),
        R('Si ex aliqua causa aut necessitate Litaniæ recitantur, addenda est Oratio, et Versiculus pro illa necessitate.', 'If the Litany is recited for some cause or need, a prayer and a versicle for that need are to be added.', 'When it is said for some need, a versicle and a prayer for that need are added at the end.', B + 'vol. 1, § XXXVIII, n. 3, p. lxiv (pdf 70)'),
        R('« Quandocumque Litaniæ SS. dicuntur in Choro, Fratres discooperiant caput a principio Psalmi usque ad *Sancta Maria,* et ab *Agnus Dei* usque ad finem. »', '“Whenever the Litany of the Saints is said in choir, let the friars uncover the head from the beginning of the psalm to *Holy Mary*, and from *Lamb of God* to the end.”',
          'All kneel. The head is uncovered until “Sancta María”, and again from the “Agnus Dei”.', 'Cæremoniale 1869, nn. 675 and 678, pp. 192–193 (pdf 219–220)', help=1)]
    else: head = [
        R('In Festo S. Marci, et in diebus Rogationum Litaniæ (in Choro præmissis Ant. *Exsúrge,* ℣. et Oratione *Parce*) dicuntur cum Psalmo, ℣℣. et Orationibus ante Missam: extra Chorum vero pro temporis opportunitate. Sed neque in Choro neque extra Chorum anticipari possunt de sero.',
          'On the feast of Saint Mark, and on the Rogation Days, the Litany (in choir with the antiphon *Exsúrge*, the versicle and the prayer *Parce* before it) is said with the psalm, the versicles and the prayers before Mass: but outside the choir as the time allows. Neither in choir nor outside it may it be anticipated in the evening.',
          'Said on 25 April and on the three Rogation Days: in choir before Mass, by others when the time allows.', s(169)),
        R('Dum dicitur Ant. et Ps., Chorus stet versus Chorum; in Litaniis, ℣℣. et Orationibus versus Crucem vel Altare. Ps., ℣℣. et Orationes cantantur ut in Mensa.', 'While the antiphon and the psalm are said let the two choirs stand facing each other; in the Litany, the versicles and the prayers, facing the cross or the altar. The psalm, the versicles and the prayers are sung as at table.',
          'All stand facing the altar; for the psalm the two sides of the choir face each other.', s(169))]
    # the psalm: in 1909 before the Litany, in 1924 after the Our Father; the page of 1924 (p. 172*) prints it without commas round the vocatives
    pl = [L('H2', 'Psalmus 69', 'Psalm 69', s(156) if a else s(172))]
    for i, (la, en) in enumerate(PSL):
        v, x = re.match(r'<n>([\d:]+)</n> (.*)', la).groups(); en = re.sub(r'^<n>[\d:]+</n> ', '', en).replace(' * ', ' ')
        if not a: x = x.replace('Deus, in adj', 'Deus in adj').replace('Dómine, ', 'Dómine ').replace('Deus, ádj', 'Deus ádj'); x = {1: x.replace('meam.', 'meam:')}.get(i, x)
        pl.append(L('T', star(x), en, pl[0]['src'], ve=1, v=v))
    pl.append(L('T', GL[0].replace('Spirítui Sancto', 'Spirítui sancto') if a else 'Glória Patri, [+et Fílio, ⁎ et Spirítui Sancto. / Sicut erat in princípio, et nunc, et semper, ⁎ et in sæcula sæculórum. Amen.]', GL[1], pl[0]['src'], ve=1))
    if not a:
        for i, l in enumerate(x for x in pl if x['k'] == 'T'): CH.setdefault('cappen69', dict(mode='', src=caer.TONE, v=[]))['v'].append(caer.recto(re.sub(r'\[\+|\]', '', l['la']))); l['g'] = 'cappen69.%d' % i
    # the invocations
    lit, ix = [], [next(i for i, x in enumerate(INV) if x[0].startswith(b)) for b, _ in BLOCKS] + [len(INV)]
    pgs = ((156, 0), (156, 0), (156, 0), (156, 157), (157, 0), (157, 158), (158, 0), (158, 0), (158, 0), (158, 159), (159, 0)) if a else ((169, 0), (169, 0), (169, 0), (169, 170), (170, 0), (170, 0), (170, 0), (170, 0), (170, 171), (171, 0), (171, 0)); miss = []
    for q, (b, names) in enumerate(BLOCKS):
        la, en, no = [], [], []; clef, SCO = scores(names)
        for x, z in INV[ix[q]:ix[q + 1]]:
            if x == 'Pater de cælis Deus, miserére nobis.':
                if la: continue
                x += ' ℟. ' + x; z += ' ℟. ' + z      # ("Repetatur a Choro")
            x = re.sub(r'\bora\.$', 'ora[+ pro nobis].', x); x = re.sub(r'\boráte\.$', 'oráte[+ pro nobis].', x); x = re.sub(r'\blíbera\.$', 'líbera[+ nos Dómine].', x); x = re.sub(r'te rogámus\.$', 'te rogámus[+, audi nos].', x)
            la.append(x); en.append(z); kn = norm(re.sub(r'\[\+|\]', '', x)); w = SCO.get(kn) or (SCO.get(kn.replace('matthia', 'mathia')) or '').replace('Ma(g)thí', 'Mat(g)thí')   # (1924 spells Matthías with two t)
            if 'Lucía' in x: w = w.replace('Lú(h)ci(g)a', 'Lu(g)cí(h)a')   # (the Breviaries have the accent on the i, and the note goes with the accent)
            if w and re.sub(r'[^áéíóúýǽ]', '', x.split('℟')[0].lower()) != re.sub(r'[^áéíóúýǽ]', '', re.sub(r'\([^)]*\)', '', w.split('(::)')[0] if '℟' in x else w).lower()) and 'DBG' in globals(): print(y, x, '|', w[:150])
            if not w: miss.append(x)
            no.append(w and stops(caer.words(w.replace('<sp>R/</sp>', '§'), re.sub(r'\[\+|\]|℟', '', x)).replace('§', '<sp>R/</sp>'), re.sub(r'\[\+|\]', '', x)))
        l = L('T', ' / '.join(la), ' / '.join(en), s(*pgs[q])); lit.append(l)
        if all(no): key = 'caplit%s%d' % (y[2:], q); CH[key] = dict(mode='', src='Processionarium 1913, pp. 126-130', v=[clef + ' ' + ' '.join(no)]); l['g'] = key + '.0'
        if b == 'Sancte Pater Domínice': lit.insert(-1, R('« Quando B. Dominicus fuerit nominandus, exaltetur vox, et bis nominetur » capite inclinato.', '“When blessed Dominic is to be named, let the voice be raised, and let him be named twice”, with the head bowed.', 'The voice is raised at the name of Saint Dominic, and all bow the head:', 'Cæremoniale 1869, n. 676, p. 193 (pdf 220)', help=1))
    assert not miss, (y, miss)
    # what follows
    v_, o_ = [], []; pv = (159, 0) if a else (172, 0)
    v_ += [R('*Pater noster.* secreto.' if a else '*Pater noster,* secreto.', '*Our Father*, silently.', 'All say the *Pater noster* in silence. Then:', s(*pv))]
    ky = [x for x in REST if x[0].startswith(('Kyrie', 'Christe'))]; v_.insert(0, L('T', ' '.join(x[0] for x in ky), ' '.join(x[1] for x in ky), s(159) if a else s(172)))
    P_ = [x for x in REST if not x[0].startswith(('<n>', 'Kyrie', 'Christe', 'Psalmus', 'Glória', 'Sicut'))]; i0 = next(i for i, x in enumerate(P_) if x[0] == 'Orémus.'); LAST = {'Dóminus vobíscum.': 'lmin=priest', 'Et cum spíritu tuo.': 'lmin=priest', 'Dómine exáudi oratiónem meam.': 'lmin=other', 'Et clamor meus ad te véniat.': 'lmin=other'}
    for la, en in P_[:i0]:
        z = L('V' if la[0] == '℣' else 'A', la[3:], en[3:], s(*pv)); c = LAST.get(z['la'])
        if c: z['if'] = c
        if c == 'lmin=other': z.update(src=B + ('vol. 1, p. 291 (pdf 377)' if a else 'p. 386 (pdf 464)'), help=1)
        if not a: g = '(f3) <sp>%s/</sp>. ' % ('V' if z['k'] == 'V' else 'R') + (caer.half(z['la']) + ' (::)' if z['la'] != 'Et cum spíritu tuo.' else 'Et(g) cum(g) spí(g)ri(g)tu(g) tu(g)o.(h) (::)'); q = CH.setdefault('cappenv', dict(mode='', src='Processionarium 1913, pp. 395-396, 407', v=['(f3) (::)'])); q['v'].append(g); z['g'] = 'cappenv.%d' % (len(q['v']) - 1)
        v_.append(z)
        if not a and z['la'] == 'Sed líbera nos a malo.': v_ += pl
    T3 = json.load(open(TONES, encoding='utf-8')) if os.path.exists(TONES) else {}
    for i, (la, en) in enumerate(P_[i0:]):
        if la == '℟. Amen.': o_.append(L('A', 'Amen.', 'Amen.', s(159) if a else s(173))); continue
        z = L('O' if la == 'Orémus.' else 'P', la, en, s(159) if a else s(172, 173 if la.startswith('Præténde') else 0) if i < 6 else s(173)); o_.append(z)
        if not a and z['k'] == 'P':
            WANT.add(la)
            if T3.get(la): q = CH.setdefault('cappeno', dict(mode='', src='Processionarium 1913, pp. 407-408 (the tone of the prayers at the Hours)', v=['(f3) (::)'])); q['v'].append(caer.words(T3[la], la)); z['g'] = 'cappeno.%d' % (len(q['v']) - 1)
    return ([dict(id='psa', la='Psalmus 69. dicendus ante Litanias.', en='Psalm 69', lines=head + pl)] if a else []) + [dict(id='lit', la='Litaniæ Sanctorum', en='The Litany', lines=([] if a else head) + lit),
            dict(id='ver', la='', en='The versicles' if a else 'The psalm and the versicles', lines=v_), dict(id='ora', la='', en='The prayers', lines=o_)]
WANT = set()


AB1 = [['What they are', 'Psalms 6, 31, 37, 50, 101, 129 and 142, the seven psalms of sorrow for sin. The Breviary prints them together, with their antiphon, after the Office of the Dead.'],
       ['English', 'The psalms are the Douay-Rheims; the antiphon, the versicles, the prayer and the absolution are from the Saint Dominic Missal (1959, pp. 114–117). The rest was made for this site with AI from the Latin; no Dominican has checked it yet.'],
       ['Glória Patri', 'The Breviary prints the psalms here without it. Its rubrics add it to each psalm on Ash Wednesday, and leave it out only on Maundy Thursday.']]
AB2 = [['English', 'The psalm is the Douay-Rheims. The rest was made for this site with AI from the Latin; it is unofficial, and no Dominican has checked it yet.'],
       ['Chant', 'The notes of the Litany are those of the Processionary of 1913 (pp. 126–130), which prints the notes for the first invocation of each kind; the others are set to them, as the book orders.']]
CH1 = {'1909': ' The psalm, the versicles and the prayers are said without chant (Cæremoniale, n. 675).', '1924': ' The psalm, the versicles and the prayers are sung as at table, as the Breviary says: by the rules of the Processionary (pp. 388, 395 and 407).'}
MISS = [['The absolution', 'The Breviary of 1924 sends to the Missal for the versicles, the prayer and the absolution; they stand here from the Missal of 1939, p. 54.']]


def both(fn, la, ab): return {y: dict(label=y, era=e, book=b, la=la, about=ab(y), parts=fn(y)) for y, e, b in YEARS}
RITES = [dict(id='penitential', sw=[], rows=[['pday', 'When', [['priv', 'On any day'], ['cin', 'Ash Wednesday, in choir'], ['cena', 'Maundy Thursday, in choir']], '']], editions=both(psalms, 'Septem Psalmi Pœnitentiales', lambda y: AB1 + ([] if y == '1909' else MISS))),
         dict(id='litany', sw=[], rows=[['lmin', 'Led by', [['priest', 'A priest'], ['other', 'Someone else']], '']], editions=both(litany, 'Litaniæ Sanctorum', lambda y: [AB2[0], [AB2[1][0], AB2[1][1] + CH1[y]]]))]
def tie(chant): chant.update(CH)
if __name__ == '__main__':   # python3 tools/rites/penitential.py : the prayers of the Litany set to their tone (caer_tones.js), after a change of their words
    old = json.load(open(TONES, encoding='utf-8')) if os.path.exists(TONES) else {}
    json.dump({k: old.get(k, '') for k in sorted(WANT)}, open(TONES, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); subprocess.check_call(['node', os.path.join(D, 'caer_tones.js'), TONES]); print(len(WANT), 'prayers')
