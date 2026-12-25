"""plain.py: the rites as one uses them, not as the book prints them (Joseph, 25 Dec 2026: "verify that options aren't in the prayer, and are only actually in the settings box";
"it just looks like we've pasted in stuff from a book instead of really making this website nice to use").
 1. choices(r): every case and every choice that stood in the text (folded "If ...", "or ...", brackets) becomes a row of the settings (r['rows']) and a condition on its lines ('if').
    r['rows'] = [name, label, [[value, words] ...], where it is asked ('' = always)]; the first value is the one set at first. A row marked 'many' lets one choose several.
    A line's condition: "a=x&b=y,z"; "a=x/b=y" (one or the other); "a~x" (x is among those chosen).
 2. directions(r): the short direction of each rubric (dirs.txt): l['dir']; "-" = l['ab'] (said by the one before); "!" = l['gk'] ("Good to know", at the foot).
Nothing of the book is lost: the whole short rubric opens with a tap, "Rubrics: in full" gives the book's own words, and all the rites printed together show every case."""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
NY = [['no', 'No'], ['yes', 'Yes']]
first = lambda t: re.sub(r'\{([^{}|]*)\|[^{}]*\}', r'\1', t or '')
def norm(t):
    t = first(t); t = re.sub(r'(\[\[([a-z]+)=[a-z,]+\|[^\]]*\]\])(?:\[\[\2=[a-z,]+\|[^\]]*\]\])+', r'\1', t); t = re.sub(r'\[\[[a-z0-9]+=[a-z0-9,]+\|(.*?)\]\]', r'\1', t)
    return re.sub(r'\s+', ' ', re.sub(r'[*⁎]', '', t)).strip()
def add(l, c): l['if'] = l['if'] + '&' + c if l.get('if') else c
def parts(r, pid=None):
    for ed, e in r['editions'].items():
        for p in e['parts']:
            if pid is None or p['id'] == pid: yield ed, p
def folded(r, frag, pid=None):
    L = [l for _, p in parts(r, pid) for l in p['lines'] if l.get('fold') and re.search(frag, first(l['fold']))]
    assert L, (r['id'], frag); return L
def case(r, frag, c, pid=None):   # what was folded under its name now stands in the text when the settings say so
    for l in folded(r, frag, pid): add(l, c); l['cs'] = l.pop('fold')
def openup(r, frag, pid=None):   # what is always said stands open
    for l in folded(r, frag, pid): del l['fold']
def swap(r, field, a, b, n=None):
    k = 0
    for _, p in parts(r):
        for l in p['lines']:
            if a in (l.get(field) or ''): l[field] = l[field].replace(a, b); k += 1
    assert k and (n is None or k == n), (r['id'], field, a[:50], k)
def ors(r, pid):   # the Confíteor: said by the sick person, or by the others in his place
    for _, p in parts(r, pid):
        out = []
        for i, l in enumerate(p['lines']):
            if l.pop('or', None): add(l, 'spk=no')
            elif l['k'] == 'T' and l['la'].startswith('Confíteor Deo') and any(x.get('or') for x in p['lines'][i:]): add(l, 'spk=yes'); conf = l; add(p['lines'][i - 1], 'spk=yes') if p['lines'][i - 1].get('sh') and 'Confíteor' not in (p['lines'][i - 1].get('la') or '') and p['lines'][i - 1].get('ref') else None
            out.append(l)
            if l['k'] == 'R' and 'spk=no' in (l.get('if') or '') and norm(l.get('sh')).startswith('and the'): c = dict(conf); c['if'] = l['if']; c['dup'] = 1; out.append(c)
        p['lines'] = out
def mute(r):   # the Prelate who is too weak to speak: only what is done for the others
    k = 0
    for _, p in parts(r, 'ven'):
        for l in p['lines']:
            if l.get('cs') and re.match('If (sickness keeps|the Prelate is hindered)', norm(l.get('sh'))): add(l, 'spk=no'); k += 1
            elif l.get('cs'): add(l, 'spk=yes')
    assert k, r['id']
SPK = ['spk', 'The Confíteor is said by', [['yes', 'The sick person'], ['no', 'The others']], '']
PREL = ['cprel', 'The sick person is the Prelate', NY, '']
def choices(r):
    f, R = r['id'], []
    if f == 'anointing':
        ors(r, 'ven'); case(r, 'the Prelate$', 'cprel=yes'); mute(r); openup(r, 'Confiteor and the Miser')
        for _, p in parts(r, 'mort'):
            for l in p['lines']:
                t = norm(l.get('sh'))
                if t.startswith('If the sick friar wishes'): add(l, 'cfs=yes')
                if t.startswith('If not, the priest moves'): add(l, 'cfs=no')
        R = [SPK + ['anointing'], PREL + ['anointing'], ['cfs', 'Wishes to confess first', NY, 'era=new&time=whole', 'dying'], ['cfs', 'Wishes to confess before the blessing', NY, 'era=new&death=yes', 'anointing']]
    elif f == 'viaticum':
        ors(r, 'ven'); case(r, 'the Prelate$', 'cprel=yes'); mute(r)
        for l in folded(r, 'Psalm 50'): add(l, 'wayps=mis'); del l['fold']
        for l in folded(r, 'fifteen Gradual'): l['if'] = 'via=viat/via=ord&wayps=gra' if l.get('if') != 'via=viat' else 'via=viat'; l['fold'] = 'The fifteen Gradual Psalms'; l['keep'] = 1
        R = [SPK, PREL, ['wayps', 'Psalm on the way', [['mis', 'Miserére'], ['gra', 'The Gradual Psalms']], 'via=ord']]
    elif f == 'penance':
        for _, p in parts(r, 'not'): del p['aside']; p['if'] = 'exco=yes'; [add(l, 'exco=yes') for l in p['lines']]
        openup(r, 'The days on which')
        swap(r, 'la', 'a Sanctíssimo Dómino nostro Papa (vel a {N})', '[[jfac=pap|a Sanctíssimo Dómino nostro Papa]] [[jfac=oth|(vel a {N})]]'); swap(r, 'en', 'by our most holy Lord the Pope (or by {N})', '[[jfac=pap|by our most holy Lord the Pope]] [[jfac=oth|(or by {N})]]')
        swap(r, 'la', '(sive irregularitátibus,) si quam, (vel si quas) contraxístis', '[[cau=all|(sive irregularitátibus,)]] si [[cau=one|quam]] [[cau=all|quam, (vel si quas)]] contraxístis'); swap(r, 'en', '(or irregularities,) if you have contracted any, (or more than one,)', '[[cau=all|(or irregularities,)]] if you have contracted any, [[cau=all|(or more than one,)]]')
        swap(r, 'la', 'Solemnitátibus, (vel Capítulis)', '[[elk=sol|Solemnitátibus,]] [[elk=cap|(vel Capítulis)]]'); swap(r, 'la', 'Solemnitátibus (vel Capítulis)', '[[elk=sol|Solemnitátibus]] [[elk=cap|(vel Capítulis)]]')
        swap(r, 'en', 'on the like solemnities, (or Chapters)', 'on the like [[elk=sol|solemnities]] [[elk=cap|(or Chapters)]]')
        r['sw'] += [{'id': a, 'vals': [[v, ''] for v in b.split()]} for a, b in (('jfac', 'pap oth'), ('cau', 'one all'), ('elk', 'sol cap'))]
        R = [['exco', 'Also from an excommunication', NY, 'form=com,brevior,jub', 'confession'], ['jfac', 'The Jubilee faculty is from', [['pap', 'The Pope'], ['oth', 'Another']], 'form=jub', 'confession'], ['elk', 'It is given at', [['sol', 'A solemnity'], ['cap', 'A Chapter']], 'occ=el', 'general']]
    elif f == 'benediction':
        case(r, 'another altar', 'altr=yes'); case(r, 'ciborium', 'cib=cib'); openup(r, 'How the cross')
        N = [['Adóro te', 'adoro'], ['Ave verum', 'ave'], ['Panis angélicus, another', 'panisb'], ['Panis angélicus$', 'panisa'], ['Veníte', 'venite'], ['O sacrum', 'sacrum'], ['O quam', 'suavis'], ['Homo quidam', 'homo'], ['Respéxit', 'elias'], ['Unus panis', 'unus'], ['For the Pope', 'papa']]
        for a, k in N: case(r, a, 'ants~' + k, 'ant')
        for _, p in parts(r, 'ant'):
            for l in p['lines']:
                if (l.get('g') or '').startswith('bensalut'): add(l, 'ants~salut'); l['cs'] = 'O salutáris'
        for a, k in [['sixth tone', 'six'], ['Cor Jesu', 'cor'], ['Parce', 'parce'], ['Te Deum', 'td']]: case(r, a, 'benaf=' + k, 'pos')
        for _, p in parts(r, 'pos'):
            for l in p['lines']:
                if l['k'] == 'T' and not l.get('cs'): add(l, 'benaf=five'); l['cs'] = 'Psalm 116, fifth tone'
        R = [['ants', 'Chants during the exposition', [['salut', 'O salutáris'], ['adoro', 'Adóro te'], ['ave', 'Ave verum'], ['panisa', 'Panis angélicus'], ['panisb', 'Panis angélicus (second melody)'], ['venite', 'Veníte, pópuli'], ['sacrum', 'O sacrum convívium'], ['suavis', 'O quam suávis'], ['homo', 'Homo quidam'], ['elias', 'Respéxit Elías'], ['unus', 'Unus panis'], ['papa', 'For the Pope']], '', 'many'],
             ['benaf', 'After the blessing', [['five', 'Psalm 116, tone v'], ['six', 'Psalm 116, tone vi'], ['cor', 'Cor Jesu'], ['parce', 'Parce, Dómine'], ['td', 'Te Deum'], ['none', 'Nothing']], ''],
             ['cib', 'The blessing is given with', [['mon', 'The monstrance'], ['cib', 'The ciborium']], ''], ['altr', 'Brought from another altar', NY, '']]
    elif f == 'burial':
        case(r, 'kept until the next day', 'nxt=yes'); case(r, 'Master of the Order has died', 'mag=yes')
        for _, p in parts(r, 'vig'):
            for l in p['lines']:
                t = norm(l.get('sh'))
                if t.startswith('If the friars had broken'): add(l, 'brk=yes')
                elif t.startswith('If they had not broken') or l['la'].startswith('Quod si refectionem'): add(l, 'brk=no')
        k = 0
        for _, p in parts(r):
            for l in p['lines']:
                if re.match('If Mass is (to be )?celebrated for', norm(l.get('sh'))): add(l, 'mnow=yes'); k += 1
        assert k >= 4, k
        case(r, 'Clementíssime is sung', 'clem=yes'); case(r, 'Miserére is finished before', 'depr=yes'); openup(r, 'too few'); openup(r, 'another form is kept')
        case(r, 'verse Creátor', 'crea=yes')
        for _, p in parts(r, 'cle'):   # with Clementíssime the Our Father before it is not said
            for l in p['lines']:
                if 'dead=extf' in (l.get('if') or '') and not l.get('cs'): add(l, 'clem=no')
        for _, p in parts(r, 'exs'):
            i = next(i for i, l in enumerate(p['lines']) if norm(l.get('sh')).startswith('When Amen has been answered'))
            for l in p['lines'][i + 1:]:
                if not l.get('fold'): add(l, 'far=no')
        case(r, 'very far from the choir', 'far=yes'); openup(r, 'Psalm 150')if any(re.search('Psalm 150', first(l.get('fold'))) for _, p in parts(r) for l in p['lines'] if l.get('fold')) else None
        for l in folded(r, 'fifteen Gradual'): l['keep'] = 1
        for _, p in parts(r, 'ppm'):   # one chapter of the book for three occasions: All Souls, the weekly procession, an Anniversary of the Order; what it has for burials stands in its own place above
            del p['aside']; reg = 'ppm=all,week,ann'; out = 'ppm=book'
            for i, l in enumerate(p['lines']):
                t = norm(l.get('sh')); la = l['la']; c = None
                if t.startswith('The two verses that follow'): c = 'ppm=all'; v2 = 2
                elif la.startswith(('Quid ego', 'Nunc Christe')): c = 'ppm=all'
                elif t.startswith('At the procession during the week'): c = 'ppm=week,ann'
                elif t.startswith('In the burial of those from'): c = out
                elif la.startswith('Réquiem ætérnam dona eis') and (l.get('g') or '').startswith(('bur13req', 'bur30req')): c = out
                elif t.startswith('The whole chapter of the book') or t.startswith('The prayers are said in this order'): c = out
                elif re.match('In Commemoratione [Dd]efunctorum', la): reg = 'ppm=all'; c = out
                elif la.startswith('In Processione per hebdomadam'): reg = 'ppm=week,ann'; c = out
                elif re.match('In [Ss]epultura [Ee]xtraneorum', la): reg = out
                elif t.startswith('When Amen has been answered'): reg = 'ppm=all,week,ann'
                elif t.startswith('If there is some Anniversary'): c = out
                elif la.startswith('Deus, véniæ largítor') and reg == 'ppm=week,ann': c = 'ppm=week'
                elif la.startswith('Deus indulgentiárum') and reg == 'ppm=week,ann': c = 'ppm=ann'
                add(l, c or reg)
        for _, p in parts(r, 'sep'):   # "one or other of the prayers that follow"
            i = next(i for i, l in enumerate(p['lines']) if 'fill=no' in (l.get('if') or '')); k = 1
            for l in p['lines'][i:]:
                if 'fill=no' not in (l.get('if') or ''): break
                if l['k'] == 'R': continue
                add(l, 'sepr=all,%s' % 'abcd'[k - 1])
                if l['k'] == 'A': k += 1
            assert k == 5, k
        R = [['mag', 'He was Master of the Order', NY, 'dead=rel&sex=m'], ['brk', 'The friars had left their meal', NY, 'dead=rel'], ['nxt', 'The body is kept until the next day', NY, 'dead=rel'], ['clem', 'Clementíssime is sung', NY, 'dead=extf'],
             ['sepr', 'While the grave is filled', [['all', 'All four prayers'], ['a', 'Deus, vitæ dator'], ['b', 'Deus, qui humanárum'], ['c', 'Deus, qui justis'], ['d', 'Temeritátis quidem']], 'dead=rel,extf&fill=no'],
             ['depr', 'The way back is long: add Psalm 129', NY, 'dead=rel,extf'], ['crea', 'At the exequies, add ℣. Creátor', NY, 'dead=rel,ext,extf'], ['far', 'After the exequies, return with', [['no', 'De profúndis'], ['yes', 'Miserére (a long way)']], 'dead=rel,ext,extf'], ['mnow', 'Mass is said at once', NY, 'dead=ext,extf&recv=nave,choir'], ['ppm', 'Also show the procession after Mass', [['no', 'No'], ['all', 'On All Souls'], ['week', 'Every week'], ['ann', 'On an Anniversary of the Order']], 'dead=rel,ext,extf']]
    elif f == 'profession':
        case(r, 'has no Master', 'mas=no'); openup(r, 'nuns'); openup(r, 'address on the aust')
        swap(r, 'la', 'vice Reverendíssimi Patris Fratris {Nm} Magístri', 'vice [[mas=yes|Reverendíssimi Patris Fratris {Nm}]] Magístri'); swap(r, 'en', 'in the stead of the Most Reverend Father Brother {Nm}, Master', 'in the stead of [[mas=yes|the Most Reverend Father Brother {Nm},]] [[mas=no|the]] Master')
        r['sw'].append({'id': 'mas', 'vals': [['yes', ''], ['no', '']]}); R = [['mas', 'The Order has a Master', [['yes', 'Yes'], ['no', 'Not at present']], '']]
    elif f == 'habit': openup(r, 'lay brother'); openup(r, 'Te Deum')
    elif f == 'chapter':
        for _, p in parts(r, 'lec'):
            i = next(i for i, l in enumerate(p['lines']) if norm(l.get('sh')).startswith('The Reading follows'))
            for l in p['lines'][i:]:
                if not l.get('fold'): add(l, 'chin=in')
        case(r, 'outside the choir', 'chin=out'); swap(r, 'la', 'Pontificáli (vel Sacerdotáli)', '[[mdig=bishop|Pontificáli]] [[mdig=priest|(vel Sacerdotáli)]]', 4); swap(r, 'en', 'in the dignity of a Bishop (or of a Priest)', 'in the dignity of [[mdig=bishop|a Bishop]] [[mdig=priest|(or a Priest)]]', 4)
        r.setdefault('sw', []); r['sw'].append({'id': 'mdig', 'vals': [['priest', ''], ['bishop', '']]}); R = [['mdig', 'The dead Master was', [['priest', 'A priest'], ['bishop', 'A Bishop']], 'obit=ob,both'], ['chin', 'Said', [['in', 'In the choir or the Chapter'], ['out', 'Elsewhere, with the short Lesson']], '']]
    elif f == 'child': openup(r, 'Psalm 112'); openup(r, 'Psalm 116')
    elif f == 'commendation':
        for _, p in parts(r, 'sig'):
            for i, l in enumerate(p['lines']):
                if not l.get('fold'): continue
                t = norm(l.get('sh')); fo = first(l['fold'])
                if 'Mass' in fo: add(l, 'cas=mis')
                elif t.startswith('If the friars are sitting'): add(l, 'cas=ini')
                elif l['la'].startswith('Confiteántur') or l['la'].startswith('Agimus'): last = 'cas=din'; add(l, last)
                elif l['la'].startswith('Memóriam') or l['la'].startswith('Benedíctus Deus'): last = 'cas=cen'; add(l, last)
                elif l['la'] == 'Amen.': add(l, last)
                elif t in ('or this:', 'or:'): l['if'] = 'cas=x'
                else: add(l, 'cas=din,cen')
                l['cs'] = l.pop('fold')
            assert sum('cas=din' in (l.get('if') or '') and 'cen' not in l['if'] for l in p['lines']) == 3, [(l['la'][:20], l.get('if')) for l in p['lines'] if l.get('cs')]
            p['lines'] = [l for l in p['lines'] if l.get('if') != 'cas=x']
        for _, p in parts(r, 'anx'):
            p['if'] = 'agon=yes,stay'
            for l in p['lines']:
                if l.get('fold') and 'does not come' in l['fold']: add(l, 'agon=stay'); l['cs'] = l.pop('fold')
                else: add(l, 'agon=yes,stay')
        openup(r, 'Meanwhile: the wrapping'); openup(r, 'Psalm 11[4-7]')
        for l in folded(r, 'Psalm 118'): l['keep'] = 1
        R = [['cas', 'When the signal is given they are', [['lib', 'Anywhere in the house'], ['ini', 'Early in a meal'], ['din', 'At the end of dinner'], ['cen', 'At the end of supper'], ['mis', 'At Mass or the Office']], 'dyp=rel'], ['agon', 'The agony', [['no', 'Death comes'], ['yes', 'Goes on: psalms'], ['stay', 'Death does not come yet']], '']]
    elif f == 'convent':
        case(r, 'Salve Regína', 'cant=salve'); case(r, 'Ave Regína', 'cant=ave'); R = [['cant', 'In the street they sing', [['salve', 'Salve Regína'], ['ave', 'Ave Regína']], '']]
    elif f == 'excom':
        for _, p in parts(r, 'oth'): p.pop('aside', None)
        swap(r, 'la', 'servum tuum (vel ancíllam tuam)', '[[sex=m|servum tuum]] [[sex=f|(vel ancíllam tuam)]]'); swap(r, 'en', 'thy servant (or thy handmaid)', '[[sex=m|thy servant]] [[sex=f|(or thy handmaid)]]')
        swap(r, 'la', 'in eo (vel in ea)', '[[sex=m|in eo]] [[sex=f|(vel in ea)]]'); swap(r, 'en', 'over him (or over her)', '[[sex=m|over him]] [[sex=f|(or over her)]]')
        swap(r, 'la', 'hunc fámulum tuum, quem', '[[sex=m|hunc fámulum tuum, quem]][[sex=f|hanc fámulam tuam, quam]]'); swap(r, 'en', 'this thy servant, whom', 'this thy [[sex=m|servant]][[sex=f|handmaid]], whom')
        for x in ('anctíssimi Dómini nostri Papæ',):
            for v in ('Revmi Epíscopi N., vel talis Superióris', 'Revmi Epíscopi N. vel talis Superióris'):
                swap(r, 'la', x + ' (vel ' + v + ')', x + ')))' )
            for c in 'sS': swap(r, 'la', c + x + ')))', '[[auth=pap|%s%s]] [[auth=epi|(vel Revmi Epíscopi N.)]] [[auth=sup|(vel talis Superióris)]]' % (c, x))
        swap(r, 'en', 'of our most holy Lord the Pope (or of the most reverend Bishop N., or of such a Superior)', 'of [[auth=pap|our most holy Lord the Pope]] [[auth=epi|(or the most reverend Bishop N.)]] [[auth=sup|(or such a Superior)]]')
        swap(r, 'la', 'in quam incurrísti (vel incurrísse declarátus es) propter tale factum (vel talem causam etc.)', 'in quam [[decl=no|incurrísti]] [[decl=yes|(vel incurrísse declarátus es)]] propter tale factum [[cau=all|(vel talem causam etc.)]]')
        swap(r, 'en', 'into which thou hast fallen (or hast been declared to have fallen) for such a deed (or such a cause, etc.)', 'into which thou [[decl=no|hast fallen]] [[decl=yes|(or hast been declared to have fallen)]] for such a deed [[cau=all|(or such a cause, etc.)]]')
        swap(r, 'la', 'et Domini N. Papæ IV vel VI vel VII. (si fuerit Absolutio Papalis) vel Domini N. Episcopi N. (si fuerit Absolutio Episcopalis) vel talis Superioris mihi commissa', 'et [[auth=pap|Domini N. Papæ]] [[cau=all|IV vel VI vel VII. (si fuerit Absolutio Papalis)]] [[auth=epi|(vel Domini N. Episcopi N.)]] [[cau=all|(si fuerit Absolutio Episcopalis)]] [[auth=sup|(vel talis Superioris)]] mihi commissa')
        swap(r, 'en', 'of the Lord N., Pope, the fourth, or the sixth, or the seventh (if it is a Papal Absolution), or of the Lord N., Bishop of N. (if it is an Episcopal Absolution), or of such a Superior, committed', 'of [[auth=pap|the Lord N., Pope,]] [[cau=all|the fourth, or the sixth, or the seventh (if it is a Papal Absolution)]] [[auth=epi|(or the Lord N., Bishop of N.)]] [[cau=all|(if it is an Episcopal Absolution)]] [[auth=sup|(or such a Superior)]] committed')
        swap(r, 'la', 'propter talem causam: puta propter manum violentam in Clericum, vel Religiosum; vel propter ingressum Monasterii Monialium in casu non concesso.', 'propter talem causam[[cau=one|.]][[cau=all|: puta propter manum violentam in Clericum, vel Religiosum; vel propter ingressum Monasterii Monialium in casu non concesso.]]')
        swap(r, 'en', 'for such a cause: for instance for laying violent hands on a Cleric or a Religious; or for entering a Monastery of Nuns in a case not allowed.', 'for such a cause[[cau=one|.]][[cau=all|: for instance for laying violent hands on a Cleric or a Religious; or for entering a Monastery of Nuns in a case not allowed.]]')
        for ed, p in parts(r, 'abs'):
            sh = False; sv = False
            for l in p['lines']:
                t = norm(l.get('sh'))
                if t.startswith('If the Superior has'): sh = True
                if t.startswith('If he is bound by'): sv = True
                if ed == '1913': add(l, 'exf=short' if sh else 'exf=whole') if l is not p['lines'][0] else None
                elif sv and not l['la'].startswith('In nomine Patris') and not t.startswith('He strikes'): add(l, 'sevs=yes')
        r.setdefault('sw', []); r['sw'] += [{'id': a, 'vals': [[v, ''] for v in b.split()]} for a, b in (('sex', 'm f'), ('auth', 'pap epi sup'), ('decl', 'no yes'), ('cau', 'one all'))]
        R = [['sex', 'The penitent is', [['m', 'A man'], ['f', 'A woman']], ''], ['auth', 'By the authority of', [['pap', 'The Pope'], ['epi', 'A Bishop'], ['sup', 'Another Superior']], ''], ['exf', 'The words', [['whole', 'The usual form'], ['short', 'The shorter, in a lighter matter']], 'era=new'], ['decl', 'The excommunication was', [['no', 'Incurred'], ['yes', 'Declared by a judge']], 'era=new&exf=whole'], ['sevs', 'Bound by several sentences', NY, 'era=old']]
    elif f == 'rosary':   # "if they have not been blessed yet"
        for _, p in parts(r, 'rec'):
            i = next(i for i, l in enumerate(p['lines']) if 'not been blessed' in (l.get('sh') or '')); l = p['lines'][i]; a = dict(l, sh='If the candles or the rosaries have not been blessed yet, they are blessed now.', dir='Bless the rosaries and the candles:', x='short'); a['if'] = 'rbl=no'; b = {k: v for k, v in l.items() if k != 'to'}; b.update(sh='Then the priest says:', x='short'); l['x'] = 'full'; p['lines'][i:i + 1] = [a, b, l]
        R = [['rbl', 'Rosaries and candles are already blessed', [['yes', 'Yes'], ['no', 'No']], 'rdo=recv']]
    elif f == 'visit':
        for _, p in parts(r, 'cae'): p.pop('aside', None)
    elif f == 'benefits':
        openup(r, 'Psalm 122')
        swap(r, 'la', 'quem ad Ordinem nostrum habetis, vel habet vestra Nobilitas, vel vestra Excellentia, vel Paternitas vestra, concedimus', 'quem ad Ordinem nostrum [[tit=vos|habetis,]] [[tit=nob|vel habet vestra Nobilitas,]] [[tit=exc|vel vestra Excellentia,]] [[tit=pat|vel Paternitas vestra,]] concedimus')
        swap(r, 'en', 'which you have, or which your Nobility, or your Excellency, or your Paternity has, for our Order', 'which [[tit=vos|you have]] [[tit=nob|, or which your Nobility]] [[tit=exc|, or your Excellency]] [[tit=pat|, or your Paternity]] [[tit=nob,exc,pat|has,]] for our Order')
        for _, p in parts(r, 'let'):
            for i, l in enumerate(p['lines']):
                if i in (2, 3): add(l, 'fav=big,max')
                if i in (4, 5): add(l, 'fav=max')
            assert len(p['lines']) == 6 and p['lines'][2]['k'] == p['lines'][4]['k'] == 'R'
        r['sw'].append({'id': 'tit', 'vals': [[v, ''] for v in ('vos', 'nob', 'exc', 'pat')]})
        R = [['tit', 'The letter is addressed to', [['vos', 'You (vos)'], ['nob', 'Your Nobility'], ['exc', 'Your Excellency'], ['pat', 'Your Paternity']], ''], ['fav', 'The letter grants', [['com', 'The common favour'], ['big', 'A greater favour'], ['max', 'The greatest favour']], '']]
    elif f == 'blessings':
        for l in folded(r, 'dying friar is heard'): l['cs'] = l.pop('fold'); add(l, 'mors=yes')
        for frag in ('Athanasius', 'antiphons of our Lady', 'three young men'): openup(r, frag, 'extem')
        for ed, p in parts(r):
            if p['id'] in ('itin', 'via'):   # "Dóminus vobíscum, vel Dómine exáudi": by who leads
                for i, l in enumerate(p['lines']):
                    if l.get('or'):
                        del l['or']; add(l, 'lead=other')
                        if l['k'] == 'V': [add(x, 'lead=priest') for x in p['lines'][i - 2:i]]; assert p['lines'][i - 2]['la'].startswith('Dóminus vobíscum')
            if p['id'] == 'via':
                for l in p['lines']:
                    l['la'] = l['la'].replace('beáti N. (vel beatórum N. et N.)', '[[sts=one|beáti N.]] [[sts=more|(vel beatórum N. et N.)]]'); l['en'] = l['en'].replace('of blessed N. (or of blessed N. and N.)', '[[sts=one|of blessed N.]] [[sts=more|(or of blessed N. and N.)]]')
            if p['id'] == 'mures':
                for l in p['lines']:
                    for a, b in (('múrium (vel locustárum seu bruchórum, vel vérmium sive aliorum animalium)', '[[pest=mus|múrium]] [[pest=loc|(vel locustárum]] [[pest=bru|seu bruchórum]] [[pest=ver|vel vérmium]] [[cau=all|sive aliorum animalium)]]'),
                                 ('expúlsi (vel expulsæ)', '[[pest=mus,bru,ver|expúlsi]] [[pest=loc|(vel expulsæ)]]'),
                                 ('hos pestíferos mures (vel locústas vel bruchos aut vermes sive alia animalia)', '[[pest=mus,bru,ver|hos pestíferos]][[pest=loc|has pestíferas]] [[pest=mus|mures]] [[pest=loc|(vel locústas]] [[pest=bru|vel bruchos]] [[pest=ver|aut vermes]] [[cau=all|sive alia animalia)]]'),
                                 ('vos pestíferos mures (vel locústas seu bruchos vel vermes sive alia animalia)', 'vos [[pest=mus,bru,ver|pestíferos]][[pest=loc|pestíferas]] [[pest=mus|mures]] [[pest=loc|(vel locústas]] [[pest=bru|seu bruchos]] [[pest=ver|vel vermes]] [[cau=all|sive alia animalia)]]'),
                                 ('maledícti (vel maledíctæ)', '[[pest=mus,bru,ver|maledícti]] [[pest=loc|(vel maledíctæ)]]'), ('vos ipsos (vel ipsas,)', 'vos [[pest=mus,bru,ver|ipsos]] [[pest=loc|(vel ipsas)]]')):
                        if a in l['la']: l['la'] = l['la'].replace(a, b); l['_n'] = l.get('_n', 0) + 1
                    l['en'] = l['en'].replace('mice (or of locusts or grasshoppers, or of worms or other animals)', '[[pest=mus|mice]] [[pest=loc|(or locusts]] [[pest=bru|or grasshoppers]] [[pest=ver|or worms]] [[cau=all|or other animals)]]').replace('mice (or locusts or grasshoppers or worms or other animals)', '[[pest=mus|mice]] [[pest=loc|(or locusts]] [[pest=bru|or grasshoppers]] [[pest=ver|or worms]] [[cau=all|or other animals)]]')
                    if l.get('_n') and 'has pestíferas' in l['la']: l['note'] = (l.get('note', '') + ' The book prints “hos pestíferos mures (vel locústas vel bruchos aut vermes sive alia animalia)”; for locusts the endings follow the noun, as the book itself gives “expulsæ”, “maledíctæ” and “ipsas”.').strip()
                assert sum(l.pop('_n', 0) for l in p['lines']) == 6
            if p['id'] == 'imago':
                for l in p['lines']: l['la'] = l['la'].replace('imágines (seu effígies)', '[[art=pic|imágines]] [[art=sculp|(seu effígies)]]'); l['en'] = l['en'].replace('the images (or likenesses)', 'the [[art=pic|images]] [[art=sculp|(or likenesses)]]')
            if p['id'] == 'mensa':
                on = False
                for l in p['lines']:
                    t = norm(l.get('sh'))
                    if t.startswith('If no Hour of the Office'): on = True
                    if on and 'tri=no' in (l.get('if') or ''): add(l, 'hora=no')
            if p['id'] == 'extem':
                i = next(i for i, l in enumerate(p['lines']) if norm(l.get('sh')).startswith('If the storm has not'))
                for l in p['lines'][i:]:
                    if norm(l.get('sh')).startswith('Other devout'): break
                    add(l, 'stm=yes')
        r['sw'] += [{'id': a, 'vals': [[v, ''] for v in b.split()]} for a, b in (('sts', 'one more'), ('pest', 'mus loc bru ver'), ('cau', 'one all'))]
        R = [['lead', 'It is led by', [['priest', 'A priest or deacon'], ['other', 'Another friar']], 'bl=itin,via'], ['sts', 'The church honours', [['one', 'One Saint'], ['more', 'Several Saints']], 'bl=via'], ['pest', 'Against', [['mus', 'Mice'], ['loc', 'Locusts'], ['bru', 'Grasshoppers'], ['ver', 'Worms']], 'bl=mures'],
             ['hora', 'An Hour of the Office follows', NY, 'bl=mensa&tri=no'], ['mors', 'The signal for a dying friar is heard', NY, 'bl=mensa'], ['stm', 'The storm goes on', NY, 'bl=extem']]
    for frag in ('Te Deum', 'Veni Creátor', 'Pater noster', 'De profúndis', 'Miserére, Psalm 50'):
        for _, p in parts(r):
            for l in p['lines']:
                if l.get('fold') and re.search(frag, first(l['fold'])): del l['fold']
    left = {first(l['fold']) for _, p in parts(r) for l in p['lines'] if l.get('fold') and not l.get('keep')} | {p['aside'] for _, p in parts(r) if p.get('aside')}
    assert not left, (f, left)
    assert not any(l.get('or') for _, p in parts(r) for l in p['lines']), f
    if R: r['rows'] = R
def table():
    T, cur = {}, None
    for n, l in enumerate(open(os.path.join(D, 'dirs.txt'), encoding='utf-8'), 1):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l[0] == '@': cur = T.setdefault(l[1:], []); continue
        a, b = l.split(' => '); cur.append([a.strip(), b.strip(), 0, n])
    return T
TAB = table()
def directions(r):
    long = []
    for _, p in parts(r):
        for l in p['lines']:
            if l['k'] != 'R' or not l.get('sh'): continue
            t = norm(l['sh']); h = [x for x in TAB.get(r['id'], []) if t.startswith(x[0])]
            if not h:
                if len(t) > 105 and r['id'] != 'rules': long.append((p['id'], t[:90]))
                continue
            x = max(h, key=lambda x: len(x[0])); x[2] += 1
            if x[1] == '!': l['gk'] = 1
            elif x[1] == '-': l['ab'] = 1
            else:
                l['dir'] = x[1]; assert x[1].count('[[') == x[1].count(']]') and x[1].count('*') % 2 == 0, x
                for q in re.findall(r'\{([^{}]*)\}', x[1]): assert q.count('|') == 3, x
    return long
def apply(rites):
    for r in rites: choices(r)
    L = {r['id']: directions(r) for r in rites}
    dead = [(k, x[0], x[3]) for k, v in TAB.items() for x in v if not x[2]]
    return {k: v for k, v in L.items() if v}, dead
