#!/usr/bin/env python3
"""The rubrics of bearing in choir (to stand, sit, kneel, bow, uncover the head), in both Offices.
  python3 tools/office/posture.py 1954|1909 [--check]     after finish24.py / finish09.py; a second run changes nothing
Source: Cæremoniale O.P. 1869 (Mechlin), Pars II, Cap. II, Art. I (nn. 632-682) and Art. IV (nn. 736-806); tools/caer/text/p2c2a1.txt,
p2c2a4.txt. For 1954 the later books print the same: Matutinum O.P. 1936 pp. 2-3 (invitatory, responsories), Completorium O.P. 1949
(Compline), the Ordo of 1944 ("Preces et Prostr." on ferias). Each line names its paragraph: "⟨642⟩" at its end (js/office.js
makes it a link to the Cæremoniale with Full rubrics, and leaves it out otherwise). Every line is for the choir (⟦c⟧): "acta reverentiales
... intelliguntur esse faciendi in Choro et non extra Chorum" (n. 737). A line stands only where the bearing changes.
A line for Full rubrics only (who sings or begins a part) is ⟦cf⟧.
Prostrations (nn. 781-786; Brev. S.O.P. 1924 § XLI, p. [47]; Brev. 1909 § XXXVIII.6, p. liv: "Prostrationes super formas faciendæ tantum
sunt quando Officium fit de Feria extra tempus Paschale"): they go with the ferial Preces of Lauds, Vespers and the little Hours ("Intermittuntur
etiam Preces in Nona, quandocumque in eadem intermittuntur prostrationes", § XLII.3), which both builders give by the book's rules, so an
Hour whose prayer has Kyrie eleison and Pater noster before it is prostrate; Matins and Prime as Lauds, Compline as Vespers (on the days
of the O antiphons, when Vespers have none, by the day and the next day: Ordo 1944, 18 Dec. "ad omnes Horas exc. Vesp.")."""
import datetime, glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|⟦\w*⟧', '', s)).strip()
def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = divmod(b, 4); g = (8 * b + 13) // 25; h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo, da = divmod(h + l - 7 * m + 114, 31); return datetime.date(y, mo, da + 1)
FER = re.compile(r'^(?:In )?(?:Feria|Sabbat|Vigilia|Quatuor)'); NOT = re.compile(r'infra (?:Octavam|Hebdomadam) (?:Pasch|Pentec)|Cena|Parasceve|Sabbato Sancto|Vigilia Epiph')    # Vigil of the Epiphany: "Omit. Preces et Prostr." (Ordo 1944, 5 Jan.)
def is_feria(t): return bool(FER.match(t)) and not NOT.search(t)
KY = re.compile(r'K[yý]rie,? el[eé]ison')
# who says the Confíteor (Joseph, 17 Dec 2026: "the prelate, what about if a priest is [hebdomadarian]"): the rubrics of the book, with the Cæremoniale's
# "Prelatus, vel eo absente Hebdomadarius" (nn. 643-644); each stands before its own words. The bare labels of v541 are taken away
LAB = [('Prælatus, vel eo absente Hebdomadarius, inclinatus cum ceteris, sine cantu: ', 'The Prelate, or in his absence the Hebdomadarian, bowed with the rest, without chant:', r'^Confíteor Deo .*vobis,? [Ff]ratres'),
       ('Chorus autem dicat: ', 'The Choir says:', r'^Misereátur tui'), ('Respondeat Prælatus, vel Hebdomadarius: ', 'The Prelate, or the Hebdomadarian, answers:', r'^Amen\.?$'),
       ('Postea Chorus replicet: ', 'Then the Choir in turn:', r'^Confíteor Deo .*tibi,? Pater'), ('Quo finito, Prælatus, vel Hebdomadarius, dicat Absolutionem: ', 'When this is finished, the Prelate, or the Hebdomadarian, says the Absolution:', r'^Misereátur vestri')]
BARE = re.compile(r'^⟦c⟧<n>(?:Prælatus|Chorus):</n>$')
SOLUS = ('⟦af⟧<n>Quando autem Frater solus dicit %s, dicat sic:</n>', '⟦af⟧<n>When a Friar says %s alone, let him say:</n>')
def confit(L, hour):
    P = [plain(a) for a, _ in L]
    if not any(re.match(LAB[0][2], x) for x in P): return L
    L = [x for x in L if not BARE.match(x[0]) and not re.match(r'^⟦af⟧<n>(?:¶ )?Quando autem Frater solus', x[0])]; out = []; n = 0
    for x in L:
        t = plain(x[0])
        if n < len(LAB) and re.match(LAB[n][2], t): out.append(N(LAB[n][0].rstrip(), LAB[n][1], '644')); n += 1
        elif re.match(r'^Confíteor Deo', t) and x[0].startswith('⟦a'): out.append((SOLUS[0] % ('Completorium' if hour == 'Completorium' else 'Primam, vel Completorium'), SOLUS[1] % ('Compline' if hour == 'Completorium' else 'Prime, or Compline')))
        out.append(x)
    return out
def prostrate(date, hour, day, nxt, text, rite):
    """the Office of this Hour is of the feria, and the prostrations are made; text(hour): the Latin of an Hour"""
    t = (day.get('t') or [''])[0]
    if not is_feria(t): return hour == 'Vespera' and bool(KY.search(text('Vespera')))      # the feria's Vespers after a feast of three lessons
    if hour in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera'): return bool(KY.search(text(hour)))
    # the Vigil of Christmas has none, at Matins either (Matins follows Lauds below, which has no Preces that day), in both Offices:
    # 1954: Brev. 1924, p. 248 (pdf 326), "AD MATUTINUM. Non fiant Prostrationes."; p. 250 (pdf 328), "in Laudibus et deinceps ... sicut in festo Duplici"; Cæremoniale, n. 1344, "Ad Matutinum nec prostrationes fiant"
    # 1909: Brev. 1909, vol. 1 p. 195 (pdf 281), "AD MATUTINUM. Non fiant Prostrationes." (Ordo 1913, 24 Dec.: "Prostr. et preces omitt.")
    if hour == 'Matutinum' and date[5:] == '12-24': return False
    if hour in ('Matutinum', 'Prima'): return bool(KY.search(text('Laudes')))
    if '12-17' <= date[5:] <= '12-23': return is_feria((nxt or {}).get('t', [''])[0]) and bool(KY.search(text('Laudes')))
    return bool(KY.search(text('Vespera')))
def N(la, en, n, f='c'): return ('⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, la, n), '⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, en, n))
OWN = re.compile(r'^⟦c\w?⟧<n>.*⟨\w+⟩</n>$')
OLD = re.compile(r'^⟦cf⟧<n>In choir \(Cæremoniale')                                     # the long notes of the 1909 ordinary, replaced by these
PATER = re.compile(r'^Pater noster\b.*secreto')
PN = ('<n>Pater noster, secreto.</n>', '<n>Our Father, silently.</n>')
ENE = [('⟦f⟧<n>Post ℣. dicto Pater noster secreto, subjungatur alte:</n>', '⟦f⟧<n>After the versicle, the Our Father having been said silently, there is added aloud:</n>'),
       ('<r>℣.</r> Et ne nos indúcas in tentatiónem.', '<r>℣.</r> And lead us not into temptation.'), ('<r>℟.</r> Sed líbera nos a malo.', '<r>℟.</r> But deliver us from evil.')]
def book09(date, hour, cells):
    """1909: the Pater noster before the lessons of each Nocturn, which most days lacked: "Post ℣. dicto Pater noster. secreto, subjungatur alte: Et ne
    nos indúcas in tentatiónem. ℟. Sed líbera nos a malo. ¶ Et hoc semper observetur ante j. Lectionem et iv. et vij., nisi in triduo ante Pascha, et
    nisi in Officio Defunctorum" (vol. 1 pp. 294-295, pdf 380-381, read on the page 17 Dec 2026); and the Pater noster of Compline, which stood
    only in a rubric of the Full rubrics ("Dicto Pater noster. secreto, subdatur a Prælato", p. 148)"""
    d = datetime.date.fromisoformat(date); f = (d - easter(d.year)).days
    if hour == 'Completorium':
        for L in cells:
            k = next((k for k, (a, _) in enumerate(L) if 'Dicto Pater noster. secreto, subdatur' in a), None)
            if k is not None and not any(a == PN[0] for a, _ in L): L.insert(k, PN)
    if hour != 'Matutinum' or -3 <= f <= -1 or any('Réquiem ætérnam dona eis' in a for L in cells for a, _ in L): return cells
    out = []
    for L in cells:
        if L and re.match(r'^(?:⟦\w*⟧)?<h>Lectio (?:j|iv|vij)</h>', L[0][0]):
            p = out[-1] if out else []
            if any('Pater noster, secreto' in a for a, _ in p):
                if not any('Et ne nos' in plain(a) and not OWN.match(a) for a, _ in p): p.extend(ENE)
            else: out.append([PN] + ENE)
        out.append(L)
    return out
def day_(date, hour, cells, pr, rite):
    """cells: [[(la, en)...]]; returns them with the lines of bearing"""
    bow = ('Prosternunt se super formas', 'All prostrate on the forms') if pr else ('Omnes profunde inclinant', 'All bow profoundly')
    prolix = False
    for L in cells:                                                       # a responsory of the Hour with a verse at which the choir sits
        Q = [plain(a) for a, _ in L]
        if Q and Q[0].startswith('Responsori') and hour != 'Matutinum':
            q = [x for x in Q if re.match(r'^[℟℣]\.', x)]; b_ = lambda x: re.sub(r'\W', '', re.sub(r'^℟\.(?:br\.)?', '', x))
            prolix = len(q) > 1 and not (q[1].startswith('℟') and b_(q[0]) == b_(q[1])) and any('*' in x for x in q[:1])
    out = []; psalms = lesson = memo = collect = vers = False; allt = [plain(a) for L in cells for a, _ in L]; gp = any(re.match(r'(?:℣\. )?Glória Patri', x) for x in allt); dead = any(re.match(r'(?:℣\. )?Réquiem ætérnam dona eis', x) for x in allt) and not gp
    for c, L in enumerate(cells):
        if not (L and L[0][0] == '<h>Martyrologium</h>'): L = [x for x in L if not OWN.match(x[0]) and not OLD.match(x[0])]      # (the Martyrology's own: martyr54.py)
        if hour in ('Prima', 'Completorium'): L = confit(L, hour)
        if rite == '1954' and not any('A Septuagesima' in a for a, _ in L):                                # the book's rubric (Brev. 1924, p. 1), in full where it applies
            j = next((k for k, (a, _) in enumerate(L) if plain(a).startswith('Laus tibi Dómine')), None)
            if j is not None: L = L[:j] + [('⟦f⟧<n>A Septuagesima vero usque ad Feriam quintam in Cena Domini exclusive, omisso Allelúia, dicitur:</n>', '⟦f⟧<n>But from Septuagesima until Holy Thursday exclusive, Alleluia is omitted and there is said:</n>')] + L[j:]
        if not L: out.append(L); continue
        h = re.match(r'^(?:⟦\w*⟧)?<h>([^<]*)</h>', L[0][0]); head = h.group(1) if h else ''; P = [plain(a) for a, _ in L]; M = []
        top = 1 if h else 0; add = {}
        def at(k, *x): add.setdefault(k, []).append(N(*x))
        first = lambda rx, s=0: next((k for k in range(s, len(P)) if re.search(rx, P[k])), None)
        resp = re.match(r'^Responsori', head)
        if head == 'Incipit' or head.startswith(('Versus ante', 'Ante Matutinum')) or hour == 'Completorium' and (head == 'Confiteor' or not h and first(r'^℣\. Adjutórium|^℣\. Deus,? in adjut') is not None):
            k = first(r'^Pater noster\b.*secreto')
            if hour == 'Completorium':
                j = first(r'^℣\. Jube')
                if j is not None: at(j, 'Versicularius dicit Jube domne, et Hebdomadarius, versus ad chorum, benedictionem; Lectionem brevem legit Versicularius.', 'The versicularian says Jube domne, and the Hebdomadarian, turned to the choir, the blessing; the versicularian reads the short lesson.', '643', 'cf')
                i_ = first(r'^℣\. Adjutórium')
                if i_ is not None: at(i_, 'Adjutórium dicit Prælatus, vel eo absente Hebdomadarius.', 'The Prelate, or in his absence the Hebdomadarian, says Adjutórium.', '643', 'cf')
                if j is not None: at(j, 'Stant omnes versi ad invicem, detecto capite; ad benedictionem inclinant usque ad genua.', 'All stand facing each other, heads uncovered; at the blessing they bow to the knees.', '643')
                if k is not None and first(r'^℣\. Adjutórium') is not None: at(k, bow[0] + ', et sic manent ad Confíteor.', bow[1] + ', and remain so for the Confíteor.', '644')
                j = first(r'^℣\. Convérte')
                if j is not None: at(j, 'Surgunt, versi ad altare.', 'All rise, facing the altar.', '645'); at(j, 'Hebdomadarius inchoat Convérte nos, et deinde Deus in adjutórium.', 'The Hebdomadarian begins Convérte nos, and then Deus in adjutórium.', '645', 'cf')
            elif k is not None: at(k, bow[0] + ', detecto capite.', bow[1] + ', heads uncovered.', '642')
            j = first(r'^℣\. Dómine,? lábia'); rise = 'Surgunt' if k is not None else 'Stant', 'All rise' if k is not None else 'All stand'
            if j is not None: at(j, rise[0] + ', versi ad altare; ad Dómine lábia pollice signant os signo crucis.', rise[1] + ', facing the altar; at Dómine lábia they sign the mouth with the thumb.', '646')
            j2 = first(r'^℣\. Deus,? ?✠? ?in adjutórium')
            if j2 is not None:
                if hour != 'Completorium': at(j if j is not None else j2, ('Hebdomadarius dicit Dómine lábia et Deus in adjutórium' if j is not None else 'Deus in adjutórium inchoat Hebdomadarius') + '; Chorus respondet.', ('The Hebdomadarian says Dómine lábia and Deus in adjutórium' if j is not None else 'The Hebdomadarian begins Deus in adjutórium') + '; the Choir answers.', '646' if j is not None else '642b', 'cf')
                g = ('prosternunt se', 'they prostrate') if pr else ('profunde inclinant', 'they bow profoundly')
                at(j2, ('Signant se signo crucis' if j is not None or hour in ('Completorium',) else rise[0] + ', versi ad altare, et signant se signo crucis') + '; ad Glória Patri %s; ad Sicut erat surgunt, chorus contra chorum, et tegunt caput.' % g[0],
                   ('All sign themselves with the cross' if j is not None or hour in ('Completorium',) else rise[1] + ', facing the altar, and sign themselves with the cross') + '; at Glória Patri %s; at Sicut erat they rise, choir facing choir, and cover the head.' % g[1], '642b')
        elif head == 'Invitatorium':
            at(top, 'Stant omnes versi ad altare.', 'All stand facing the altar.', '647')
            at(top, 'In Duplicibus et supra quatuor Fratres Invitatorium inchoant, in medio chori; in Dominicis et infra Octavas solemnes duo; in Feriis et festis trium Lectionum Versicularius.', 'On Duplex feasts and above four Friars begin the Invitatory, in the middle of the choir; on Sundays and within solemn octaves two; on ferias and feasts of three lessons the versicularian.', '650', 'cf')
            j = first(r'^(?:℣\. )?Quóniam ipsíus est mare')
            if j is not None: at(j, 'Ad verba Veníte, adorémus, et procidámus ante Deum genua flectunt, detecto capite.', 'At the words Veníte, adorémus, et procidámus ante Deum all kneel, heads uncovered.', '647')
            j = first(r'^(?:℣\. )?Glória Patri')
            if j is not None: at(j, 'Ad Glória Patri, versi ad invicem, inclinant usque ad genua.', 'At Glória Patri, facing each other, all bow to the knees.', '647')
        j = first(r'^Hymnus$')
        if j is not None:
            z = first(r'^Amen\.?$', j) or len(P); body = re.sub(r'[,.]', '', ' '.join(P[j + 1:z]))
            kn = [w for k_, w in (('O Crux ave spes', 'O Crux ave'), ('Veni Creátor', 'Veni Creátor'), ('Ave maris stella', 'Ave maris stella'), ('Tantum ergo Sacr', 'Tantum ergo'), ('Adsumus et nos cérnui', 'Adsumus et nos cérnui')) if k_ in body]
            at(j + 1, 'Stant, chorus contra chorum; ' + ''.join('ad %s genua flectunt; ' % w for w in kn) + 'ad ultimam stropham inclinant usque ad genua.', 'All stand, choir facing choir; ' + ''.join('at %s they kneel; ' % w for w in kn) + 'at the last strophe they bow to the knees.', '770' if kn else '757')
            if hour in ('Matutinum', 'Laudes', 'Vespera'): at(j + 1, 'Hymnum inchoant in Duplicibus et supra duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin the hymn, otherwise one; and it is said alternately.', '654', 'cf')
        ps = first(r'^(?:Psalmus|Canticum) ')
        ant = first(r'^Ant\. ')
        if re.match(r'^(Magnificat|Benedictus|Nunc dimittis|Canticum: (Magnificat|Benedictus|Nunc dimittis))', head) or ps is not None and re.search(r'^Canticum (?:B\. Mariæ|beátæ Maríæ|Zachar|Sime[oó]n)', P[ps]):
            k = ps if ps is not None else top
            at(k, 'Stant omnes detecto capite, et sic manent usque ad finem Horæ.', 'All stand with heads uncovered, and remain so to the end of the Hour.', '655')
            if hour in ('Laudes', 'Vespera'): at(k, 'Canticum inchoant in Duplicibus et supra duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin the canticle, otherwise one; and it is said alternately.', '654', 'cf')
        elif ps is not None and head != 'Commemoratio Defunctorum' and not head.startswith(('Commemoratio', 'Salve', 'Ad Pretiosa')):
            if not psalms and not dead:
                psalms = True
                at(ant if ant is not None and ant < ps else ps, 'Ad antiphonam stant, cooperto capite. Dum psalmus dicitur, stat chorus qui Horam inchoavit et alter sedet; deinde vicissim.' + (' Ad Glória Patri surgunt omnes et inclinant usque ad genua.' if gp else ''),
                   'All stand for the antiphon, heads covered. While a psalm is said, the choir that began the Hour stands and the other sits; then in turn.' + (' At Glória Patri all rise and bow to the knees.' if gp else ''), '652')
                at(ant if ant is not None and ant < ps else ps, 'Primum psalmum inchoat unus Cantor; versus dicuntur alternatim.', 'One cantor begins the first psalm; the verses are said alternately by the two choirs.', '651', 'cf')
                at(ant if ant is not None and ant < ps else ps, 'Antiphonæ ab utroque choro simul cantantur.', 'The antiphons are sung by both choirs together.', '656', 'cf')
            for n_, w in ((112, 'Sit nomen Dómini benedíctum'), (110, 'Sanctum et terríbile nomen ejus')):
                j = first(r'^Psalmus %d\b' % n_)
                if j is not None and any(re.search(w.split()[0] + r'.{0,4}' + w.split()[1], x) for x in P): at(j, 'Ad verba %s inclinant caput, detecto capite.' % w, 'At the words %s all bow the head, uncovered.' % w, '749')
            if rite == '1909' and hour == 'Laudes':
                j = first(r'^Psalmus 148\b')
                if j is not None: at(j, 'Ad hunc psalmum et duos sequentes stant omnes.', 'At this psalm and the two that follow all stand.', '652')
            j = first(r'^Canticum trium Puer')
            if j is not None: at(j, 'Ad penultimum versum inclinant usque ad genua.', 'At the last verse but one all bow to the knees.', '757')
        j = first(r'^Psalmus 116\b')
        if j is not None: at(j, 'Ad hunc psalmum stant omnes.', 'At this psalm all stand.', '652')
        if hour == 'Matutinum' and not head.startswith('Incipit') and head != 'Ante Matutinum':
            j = first(r'^Pater noster\b.*secreto')
            if j is not None: at(j, 'Omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'All bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
        if re.match(r'^Lectio', head) and hour == 'Matutinum':
            j = first(r'^℣\. Jube'); g = first(r'^Léctio sancti Evangélii')
            if j is not None and (not lesson or re.match(r'^Lectio (?:j|iv|vij)$', head)): at(j, 'Ad benedictionem inclinant usque ad genua, cooperto capite; ad lectionem sedent.', 'At the blessing all bow to the knees, heads covered; at the lesson they sit.', '665b')
            if head == 'Lectio j' and not lesson: at(j if j is not None else top, 'Lectiones singulas singuli Fratres legunt, incipiendo a junioribus; septimam Diaconus, ultimam qui facit Officium, vel Hebdomadarius.', 'A different friar reads each lesson, beginning with the juniors; the seventh is read by a deacon, the last by the one who does the Office, or the Hebdomadarian.', '867', 'cf')
            if g is not None: at(g, 'Dum Evangelium legitur stant omnes, detecto capite.', 'While the Gospel is read all stand, heads uncovered.', '665c')
            lesson = True
        if resp:
            v = first(r'^℣\. (?!Glória)'); g = first(r'^℣\. Glória Patri'); r0 = first(r'^℟\.(?:br\.)? '); bare = lambda x: re.sub(r'[^a-záéíóúýæœǽ]', '', re.sub(r'^℟\.(?:br\.)?', '', x).lower())
            short = r0 is not None and any(bare(P[k_]) == bare(P[r0]) for k_ in range(r0 + 1, v or r0 + 1))       # the short responsory: said twice before its verse
            if hour == 'Matutinum':
                if g is not None: at(top, 'Sedent; ad Glória Patri surgunt, et inclinant usque ad genua, et stant usque ad finem responsorii.', 'All sit; at Glória Patri they rise and bow to the knees, and stand to the end of the responsory.', '659')
                if head == 'Responsorium j': at(top, 'In Duplicibus et supra duo Fratres responsorium cantant, ultimum vero quatuor; alias unus.', 'On Duplex feasts and above two Friars sing a responsory, but the last four; otherwise one.', '661', 'cf')
            elif short:
                if g is not None: at(top, 'Ad Glória Patri inclinant usque ad genua.', 'At Glória Patri all bow to the knees.', '757')
                at(top, 'In Duplicibus et supra duo Fratres responsorium cantant, in medio chori; alias unus, in loco suo; et repetit totus chorus.', 'On Duplex feasts and above two Friars sing the responsory, in the middle of the choir; otherwise one, in his place; and the whole choir repeats it.', '663', 'cf')
            elif v is not None and r0 is not None and any('*' in x for x in P[r0:v]):
                at(top, 'Stant, chorus contra chorum, usque ad versum; dum versus dicitur sedent; ' + ('ad Glória Patri surgunt et inclinant usque ad genua.' if g is not None else 'ad resumptionem surgunt.'), 'All stand, choir facing choir, up to the verse; while the verse is said they sit; ' + ('at Glória Patri they rise and bow to the knees.' if g is not None else 'at the part repeated they rise.'), '659' if hour == 'Vespera' else '660')
                if hour == 'Vespera': at(top, 'In Duplicibus et supra quatuor Fratres responsorium cantant, quos Cantor assignaverit.', 'On Duplex feasts and above four Friars, named by the cantor, sing the responsory.', '661', 'cf')
        if not vers and hour in ('Matutinum', 'Laudes', 'Vespera', 'Completorium') and not head.startswith(('Incipit', 'Versus', 'Ante', 'Memoria', 'Confiteor', 'Lectio')) and not resp:
            after = first(r'^Amen\.?$') if first(r'^Hymnus$') is not None or head == 'Hymnus' else None
            j = first(r'^℣\. (?!Glória|Dómine,? exáudi|Dóminus vob|Adjutórium|Convérte|Deus,? in adjut|Et ne nos)', after or 0) if not h or after is not None else None
            if j is not None and j + 1 < len(P) and P[j + 1].startswith('℟.'):
                vers = True; at(j, 'Versiculum in Duplicibus et Totis Duplicibus dicunt duo, in medio chori; alias Versicularius, in loco suo.', 'On Duplex and Totum Duplex feasts two say the versicle, in the middle of the choir; otherwise the versicularian, in his place.', '664', 'cf')
        if re.match(r'^Te Deum', head) or re.match(r'^Hymnus Te Deum', head): at(top, 'In Duplicibus et supra inchoant duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin it, otherwise one; and it is said alternately.', '654', 'cf'); at(top, 'Stant, chorus contra chorum; ad versum Te ergo quǽsumus genua flectunt.', 'All stand, choir facing choir; at the verse Te ergo quǽsumus they kneel.', '770')
        cap_ = re.match(r'^Capitulum', head) and (rite == '1909' or not any(x.startswith('Non dicatur Capitulum') for x in P))          # 1954, Christmas Lauds: "Non dicatur Capitulum, neque Hymnus neque ℣." (Brev. 1924, p. 266, pdf 344)
        if cap_: at(top, 'Capitulum legit Hebdomadarius, stans versus ad altare; Chorus respondet Deo grátias.', 'The Hebdomadarian reads the chapter, standing, facing the altar; the Choir answers Deo grátias.', '666', 'cf')
        if cap_: at(top, 'Stant versi ad invicem, et deinceps non sedent usque ad finem Horæ.' if not (hour in ('Tertia', 'Sexta', 'Nona', 'Completorium', 'Vespera') and prolix) else 'Stant versi ad invicem.', 'All stand facing each other, and do not sit again until the end of the Hour.' if not (hour in ('Tertia', 'Sexta', 'Nona', 'Completorium', 'Vespera') and prolix) else 'All stand facing each other.', '666')
        if (head.startswith('Preces') or head == 'Oratio') and any(KY.search(x) for x in P) and gp:
            j = first(r'^Pater noster\b.*secreto'); k = first(r'K[yý]rie'); w = '672' if hour == 'Completorium' else '673' if hour == 'Prima' else '674'
            if k is not None: at(k, 'Cantor inchoat Kýrie, eléison, et chorus prosequitur.', 'The cantor begins Kýrie, eléison, and the choir goes on.', w, 'cf')
            if j is not None: at(j, bow[0] + ', detecto capite.', bow[1] + ', heads uncovered.', w)
        if not collect and gp and (head == 'Oratio' or first(r'^Orémus\.?$') is not None) and not head.startswith(('Memoria', 'Salve', 'Ad Pretiosa', 'Commemoratio', 'Preces')):
            j = first(r'^℣\. (?:Dóminus vobíscum|Dómine,? exáudi)'); j = j if j is not None else first(r'^Orémus')
            if j is not None:
                collect = True
                at(j, ('Prostrati manent' if pr else 'Stant detecto capite; ad orationem profunde inclinant') + ' usque ad Qui tecum vel Qui vivis.', ('All remain prostrate' if pr else 'All stand with heads uncovered; at the prayer they bow profoundly') + ' until Qui tecum or Qui vivis.', '667b' if not pr else '783')
                at(j, 'Ad nomina Jesu, Maríæ et Domínici, quoties in orationibus proferuntur, inclinant usque ad genua.', 'Whenever the names of Jesus, Mary and Dominic are said in the prayers, all bow to the knees.', '760', 'cf')
        if head.startswith('Memoria') and not memo:
            memo = True; at(top, 'Ad memorias stant, detecto capite; ad conclusionem ultimæ orationis, si nomen Jesu in ea exprimitur, ' + ('prosternunt se.' if pr else 'profunde inclinant.'), 'At the Memoriæ all stand, heads uncovered; at the conclusion of the last prayer, if the name of Jesus is said in it, they ' + ('prostrate.' if pr else 'bow profoundly.'), '667b')
        if (head == 'Conclusio' or head.startswith('Salve')) and gp:
            j = first(r'^Benedictio\. Benedíctio Dei')
            if j is not None: at(j, 'Benedictionem dat Prælatus, vel Hebdomadarius; omnes inclinant usque ad genua et signant se.', 'The Prelate, or the Hebdomadarian, gives the blessing; all bow to the knees and sign themselves.', '669b')
            j = first(r'^℣\. Fidélium')
            if j is not None: at(j, 'Fidélium dicit Prælatus, vel Hebdomadarius, graviter et distincte.', 'The Prelate, or the Hebdomadarian, says Fidélium, gravely and distinctly.', '669', 'cf')
            j = first(r'^Pater noster\b.*secreto', first(r'^℣\. Fidélium') or 0)
            if j is not None and first(r'^℣\. Fidélium') is not None:
                at(j, bow[0] + '.', bow[1] + '.', '669b', 'cn')
                k = first(r'^Ant\. Salve Reg', j)
                if k is not None and hour != 'Completorium': at(k, 'Genua flectunt, corpore erecto et detecto capite, versi ad invicem, usque ad finem; Hebdomadarius surgit ad versiculos et orationes.', 'All kneel upright, heads uncovered, facing each other, to the end; the Hebdomadarian rises for the versicles and prayers.', '669b', 'cn')
            j = first(r'^℣\. Benedicámus Dómino')
            if j is not None: at(j, 'Benedicámus dicit Hebdomadarius.' if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') else 'Benedicámus dicunt qui Versiculum dixerunt; si Officium non cantatur, Hebdomadarius.', 'The Hebdomadarian says Benedicámus.' if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') else 'Those who said the versicle say Benedicámus; when the Office is not sung, the Hebdomadarian.', '668', 'cf')
        if head.startswith('Salve'):
            at(top, 'Ad Salve Regína genua flectunt, versi ad invicem; iterum ad Eja ergo, versi ad altare, usque ad O clemens.', 'At Salve Regína all kneel, facing each other; again at Eja ergo, facing the altar, until O clemens.', '771')
        if head == 'Ad Pretiosa':
            at(top, 'Stant detecto capite.', 'All stand with heads uncovered.', '743')
            j = first(r'^Sancta María et omnes')
            if j is not None: at(j, 'Inclinant usque ad genua.', 'All bow to the knees.', '758')
            j = first(r'^Pater noster\b.*secreto')
            if j is not None: at(j, 'Profunde inclinant; ad Et ne nos surgunt.', 'All bow profoundly; at Et ne nos they rise.', '764')
        if hour == 'Prima' and head.startswith('Lectio'):
            j = first(r'^℣\. Jube'); gos = any(re.match(r'^(?:Secúndum|Léctio sancti|In illo témpore)', x) for x in P)
            k = j if j is not None else top
            if gos: at(k, 'Ad benedictionem inclinant usque ad genua; ad Evangelium stant, detecto capite.', 'At the blessing all bow to the knees; at the Gospel they stand, heads uncovered.', '665c')
            elif j is not None and rite != '1909':          # the lesson of the Rule at the Pretiosa, its blessing: "at all the blessings before the lessons, whether in choir, in chapter or at table" (Cæremoniale, n. 758)
                at(j, 'Ad benedictionem inclinant usque ad genua.', 'At the blessing all bow to the knees.', '758')
                k = first(r'^Séquitur in Régula'); at(j if k is None else k, 'Ad lectionem sedent.', 'At the lesson all sit.', '665c')
            else: at(k, 'Ad lectionem sedent.', 'At the lesson all sit.', '665c')
        for k in range(len(L) + 1):
            M += add.get(k, [])
            if k < len(L): M.append(L[k])
        out.append(M)
    return out
def dead_(date, hour, cells, rite):
    """All Souls (2 Nov.) and the Vespers of the Dead after Vespers of All Saints: the Cæremoniale's own rules for this Office (nn. 1685-1686,
    1976-1978; Joseph, 17 Dec 2026). "No prostrations are made" on this day (n. 1685), so the bows are those of the time of bows"""
    if date[5:] == '11-02' and hour in ('Matutinum', 'Laudes', 'Vespera'): a0 = 0
    elif date[5:] == '11-01' and hour == 'Vespera': a0 = next((c for c, L in enumerate(cells) if L and plain(L[0][0]) == 'Vesperæ Defunctorum'), None)
    else: return cells
    if a0 is None or not any(re.match(r'(?:℣\. )?Réquiem ætérnam dona', plain(a)) for L in cells[a0:] for a, _ in L): return cells
    out = cells[:a0]; psalms = lesson = False; after = False; resp = False
    for L in cells[a0:]:
        L = [x for x in L if '⟨664⟩' not in x[0]]; P = [plain(a) for a, _ in L]; add = {}; h = re.match(r'^<h>([^<]*)</h>', L[0][0]) if L else None; head = h.group(1) if h else ''
        at = lambda k, *x: add.setdefault(k, []).append(N(*x)); first = lambda rx, s_=0: next((k for k in range(s_, len(P)) if re.search(rx, P[k])), None); top = 1 if h else 0
        if hour == 'Matutinum' and first(r'^Non dicatur Dómine') is not None: at(len(L), 'Dicto Pater noster et Credo, signant se signo crucis, versi ad altare.', 'When the Our Father and the Creed have been said, all sign themselves with the cross, facing the altar.', '1686')
        a, ps = first(r'^Ant\. '), first(r'^(?:Psalmus|Canticum) ')
        if not psalms and a is not None and ps is not None:
            psalms = True
            if hour == 'Matutinum': at(a, 'Ad omnes psalmos et antiphonas sedent; surgunt dum tertia antiphona cujusque Nocturni dicitur.', 'All sit for all the psalms and antiphons; they rise while the third antiphon of each nocturn is said.', '1978')
            elif hour == 'Laudes': at(a, 'Ad psalmos et antiphonas sedent usque ad psalmum Laudáte Dóminum, ad quem stant.', 'All sit for the psalms and antiphons until the psalm Laudáte Dóminum, at which they stand.', '1978')
            else: at(a, 'Ad antiphonas et psalmos sedent; post ultimum psalmum, ad Réquiem ætérnam, surgunt, et stant chorus contra chorum.', 'All sit for the antiphons and psalms; after the last psalm, at Réquiem ætérnam, they rise and stand, choir facing choir.', '1977')
            at(a, 'Antiphonas inchoant Fratres utriusque chori a Cantoribus designati, incipiendo a senioribus; primum psalmum inchoat Cantor.', 'The friars of both choirs named by the cantors begin the antiphons, beginning with the seniors; the cantor begins the first psalm.', '1685', 'cf')
        v = first(r'^℣\. ')
        if hour == 'Matutinum' and not head and v == 0 and len(P) == 2 and not P[0].startswith('℣. Et ne'): at(0, 'Versiculum dicunt duo.', 'Two say the versicle.', '1686', 'cf')
        k = first(r'^Pater noster\.?$')
        if hour == 'Matutinum' and k is not None: at(k, 'Omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'All bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
        if head.startswith('Lectio') and not lesson:
            lesson = True; at(top, 'Ad lectiones sedent; Lector incipit absque Jube domne et absque titulo, in medio chori.', 'All sit for the lessons; the reader begins without Jube domne and without a title, in the middle of the choir.', '1978b')
            at(top, 'Lector, finita lectione, profunde inclinat.', 'When he has finished the lesson the reader bows profoundly.', '766', 'cf')
        if head.startswith('Responsorium') and not resp: resp = True; at(top, 'Si unus versum cantat, Cantor inchoat responsorium; si duo, ipsi inchoant.', 'When one sings the verse, the cantor begins the responsory; when two, they begin it themselves.', '1978c', 'cf')
        k = first(r'^℣\. Creátor ómnium')
        if k is not None: at(k, 'Surgunt ad ℣. Creátor, et stant usque ad finem responsorii; ad mentionem pretiosi Sanguinis caput detegunt et inclinant.', 'All rise at ℣. Creátor and stand to the end of the responsory; where the precious Blood is named they uncover and bow the head.', '1978d')
        if head.startswith('Canticum') and a is not None: at(a, 'Antiphonam inchoat Prior, Cantore eam deferente.', 'The Prior begins the antiphon, which the cantor brings him.', '1685', 'cf')
        k = first(r'^Finita post Canticum Antiphona')
        if k is not None: after = True; at(k + 1, 'Omnes profunde inclinant ad Pater noster; deinde Cantor inchoat psalmum, quem Fratres stantes legunt.', 'All bow profoundly for the Our Father; then the cantor begins the psalm, which the friars say standing.', '1977b')
        k = first(r'^℣\. A porta ínferi')
        if after and k is not None: at(k, 'Versiculum, Dóminus vobíscum et Orationem dicit Prior alta voce, in stallo suo.', 'The Prior says the versicle, Dóminus vobíscum and the prayer aloud, in his stall.', '1685', 'cf')
        k = first(r'^Requiéscant in pace')
        if k is not None: at(k, 'Requiéscant dicit qui Orationem dixit, eadem voce.', 'He who said the prayer says Requiéscant, in the same voice.', '1685', 'cf')
        M = []
        for q in range(len(L) + 1):
            M += add.get(q, [])
            if q < len(L): M.append(L[q])
        out.append(M)
    return out
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = os.path.join(R, 'data', 'office1909' if rite == '1909' else 'office'); check = '--check' in sys.argv
    cp = base + '/common.json'; C = json.load(open(cp, encoding='utf-8')) if rite == '1909' else {}; new = {'_fin': 1}
    files = sorted(glob.glob(base + '/20??/*.json')); D = {f[-15:-5].replace('/', '-'): (f, json.load(open(f, encoding='utf-8'))) for f in files}; n = lines = changed = 0
    for date, (f, d) in D.items():
        if rite == '1954' and not d.get('fin'): continue
        nx = D.get((datetime.date.fromisoformat(date) + datetime.timedelta(1)).isoformat()); B = d.get('b') or {}; b2 = {}; k2 = {}; before = json.dumps(d, ensure_ascii=False, sort_keys=True)
        d0h = dict(d['h'])
        for hour, rows in d0h.items():
            cells = []; text = lambda h_: '\n'.join(B.get(r_[0], C.get(r_[0], '')) for r_ in d0h.get(h_, []))
            for r in rows:
                a = B.get(r[0], C.get(r[0], '')); e = B.get(r[1], C.get(r[1], '')) if len(r) > 1 and r[1] else a
                A, E_ = a.split('\n'), e.split('\n')
                if len(A) != len(E_): E_ = (E_ + [''] * len(A))[:len(A)]
                cells.append(list(zip(A, E_)))
            if rite == '1909': cells = book09(date, hour, cells)
            X = dead_(date, hour, day_(date, hour, cells, prostrate(date, hour, d, nx and nx[1], text, rite), rite), rite); rr = []
            for r, L in zip(rows + [None] * len(X), X) if len(rows) == len(X) else ((None, L) for L in X):
                la, en = '\n'.join(x for x, _ in L), '\n'.join(y for _, y in L); i = hid(la); j = hid('en' + en) if en != la else i; T = new if rite == '1909' else b2
                T[i], T[j] = la, en; rr.append([i, j]); lines += sum('⟨' in x for x, _ in L)
                if r and (d.get('k') or {}).get(r[0]): k2[i] = d['k'][r[0]]
            d['h'][hour] = rr
        if rite == '1954': d['b'], d['k'] = b2, k2
        n += 1; changed += json.dumps(d, ensure_ascii=False, sort_keys=True) != before
        if not check: json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909' and not check: json.dump(new, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('posture %s: %d days, %d lines of bearing, %d days changed' % (rite, n, lines, changed))
if __name__ == '__main__': main()
