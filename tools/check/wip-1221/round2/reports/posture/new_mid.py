def ky(text): return any(KY.search(l) for l in text.split('\n') if '<n>' not in l)      # the Kyrie as it is said, not the word in a rubric: Ash Wednesday, None ("finita Nona ... septem Psalmos Pœnitentiales") was taken for Preces
def prostrate(date, hour, day, nxt, text, rite):
    """the Office of this Hour is of the feria, and the prostrations are made; text(hour): the Latin of an Hour"""
    t = (day.get('t') or [''])[0]; d = datetime.date.fromisoformat(date)
    # Wednesday of Holy Week: "Ad Vesperas non dicatur ... nec Preces, nec fiant Prostrationes"; "Completorium more solito absque Prostrationibus" (Cæremoniale, nn. 1424-1425, p. 416; n. 786, p. 223)
    if hour in ('Vespera', 'Completorium') and (d - easter(d.year)).days == -4: return False
    # the feria's Vespers after a feast of three lessons, and Compline after them: the prostrations are left out "in Vesperis festi trium Lectionum usque ad Nonam sequentis
    # diei inclusive" (Brev. 1909, § XXXVIII.6; Brev. 1924, § XLI.1, "ad omnes Horas respective"), so from the Vespers after None they are made again
    if not is_feria(t): return hour in ('Vespera', 'Completorium') and ky(text('Vespera'))
    if hour in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera'): return ky(text(hour))
    # the Vigil of Christmas has none, at Matins either (Matins follows Lauds below, which has no Preces that day), in both Offices:
    # 1954: Brev. 1924, p. 248 (pdf 326), "AD MATUTINUM. Non fiant Prostrationes."; p. 250 (pdf 328), "in Laudibus et deinceps ... sicut in festo Duplici"; Cæremoniale, n. 1344, "Ad Matutinum nec prostrationes fiant"
    # 1909: Brev. 1909, vol. 1 p. 195 (pdf 281), "AD MATUTINUM. Non fiant Prostrationes." (Ordo 1913, 24 Dec.: "Prostr. et preces omitt.")
    if hour == 'Matutinum' and date[5:] == '12-24': return False
    if hour in ('Matutinum', 'Prima'): return ky(text('Laudes'))
    if '12-17' <= date[5:] <= '12-23': return is_feria((nxt or {}).get('t', [''])[0]) and ky(text('Laudes'))
    return ky(text('Vespera'))
def N(la, en, n, f='c'): return ('⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, la, n), '⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, en, n))
OWN = re.compile(r'^⟦[acfn]+⟧<n>.*⟨\w+⟩</n>$')
OLD = re.compile(r'^⟦\w*⟧<n>In choir \(Cæremoniale')                                     # the long English notes of the 1909 ordinary (⟦cf⟧ and ⟦ncf⟧), replaced by these
PATER = re.compile(r'^Pater noster\b.*secreto')
PN = ('<n>Pater noster, secreto.</n>', '<n>Our Father, silently.</n>')
CR = ('<n>Credo in Deum, secreto; deinde alte:</n>', '<n>I believe in God, silently; then aloud:</n>')
ENE = [('⟦f⟧<n>Post ℣. dicto Pater noster secreto, subjungatur alte:</n>', '⟦f⟧<n>After the versicle, the Our Father having been said silently, there is added aloud:</n>'),
       ('<r>℣.</r> Et ne nos indúcas in tentatiónem.', '<r>℣.</r> And lead us not into temptation.'), ('<r>℟.</r> Sed líbera nos a malo.', '<r>℟.</r> But deliver us from evil.')]
def book09(date, hour, cells):
    """1909: the Pater noster before the lessons of each Nocturn, which most days lacked: "Post ℣. dicto Pater noster. secreto, subjungatur alte: Et ne
    nos indúcas in tentatiónem. ℟. Sed líbera nos a malo. ¶ Et hoc semper observetur ante j. Lectionem et iv. et vij., nisi in triduo ante Pascha, et
    nisi in Officio Defunctorum" (vol. 1 pp. 294-295, pdf 380-381, read on the page 17 Dec 2026); and the Pater noster of Compline, which stood
    only in a rubric of the Full rubrics ("Dicto Pater noster. secreto, subdatur a Prælato", p. 148); so also the Pater noster and the Credo of the Preces of
    Compline ("et secreto Pater noster. Deinde subjungatur alte", "Secreto dicatur: Credo in Deum": Brev. 1909, the same place; Cæremoniale, n. 672, p. 191)"""
    d = datetime.date.fromisoformat(date); f = (d - easter(d.year)).days
    if hour == 'Completorium':
        for L in cells:
            k = next((k for k, (a, _) in enumerate(L) if 'Dicto Pater noster. secreto, subdatur' in a), None)
            if k is not None and not any(a == PN[0] for a, _ in L): L.insert(k, PN)
            for rx, x in ((r'^⟦f⟧<n>et secreto Pater noster', PN), (r'^⟦f⟧<n>Secreto dicatur: Credo in Deum', CR)):
                k = next((k for k, (a, _) in enumerate(L) if re.match(rx, a)), None)
                if k is not None and not any(a == x[0] for a, _ in L): L.insert(k + 1, x)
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
def blessing(L):
    """the blessing at the end of Compline, in choir: "Si Prælatus benedicit, dicat super vos, et si alius, dicat: super nos" (Cæremoniale, n. 222, p. 58; the
    same rubric in both Breviaries). The builders gave "super vos" to every priest: now "super nos" is the common one, and "super vos", the Prelate's, stands
    under its own rubric with Full rubrics. Only the flags and the order of the lines change, no word"""
    P = [plain(a) for a, _ in L]; j = [k for k, x in enumerate(P) if re.match(r'^Benedictio\. Benedíctio Dei', x)]
    vos = next((k for k in j if 'super vos' in P[k]), None); nos = next((k for k in j if 'super nos' in P[k]), None)
    if vos is None or nos is None: return L
    r1, r2 = (next((k for k, x in enumerate(P) if x.startswith(w)), None) for w in ('Deinde detur Benedictio hoc modo', 'Si sit alius, omisso super vos'))
    fl = lambda x, f: tuple('⟦%s⟧' % f + re.sub(r'^⟦\w*⟧', '', y) for y in x); used = [k for k in (r1, r2, vos, nos) if k is not None]; a = min(used)
    B = ([L[r1]] if r1 is not None else []) + [N('Benedictionem dat Prælatus, dicens super vos, vel alius, dicens super nos; omnes inclinant usque ad genua et signant se.', 'The Prelate gives the blessing, saying “upon you”, or another, saying “upon us”; all bow to the knees and sign themselves.', '669b'), fl(L[vos], 'cf')] + ([L[r2]] if r2 is not None else []) + [fl(L[nos], 'c')]
    return L[:a] + B + [x for k, x in enumerate(L) if k > a and k not in used]
RS = re.compile(r'^℟\.(?:br\.)? ?')
def bare(x): return re.sub(r'[^a-záéíóúýæœǽ]', '', RS.sub('', x).lower())
def respons(P, hour, season):
    """a responsory in the lines of a cell: (first line, verse, Glória Patri, short?), or None. A short one is said twice before its verse (n. 217, p. 57); at the
    Hours it is long only "in Officio de Tempore tantum, sive Dominicis diebus infra Septuagesimam, sive quotidie a Dominica I. Quadragesimæ usque ad Feriam
    IV. Hebdomadæ sanctæ inclusive" (n. 218, p. 57; n. 660, p. 187)"""
    r0 = next((k for k, x in enumerate(P) if RS.match(x) and '*' in x), None)
    if r0 is None: return None
    v = next((k for k in range(r0 + 1, len(P)) if re.match(r'^℣\. (?!Glória Patri)', P[k])), None); g = next((k for k in range(r0 + 1, len(P)) if P[k].startswith('℣. Glória Patri')), None)
    short = any(bare(P[k]) == bare(P[r0]) for k in range(r0 + 1, v or r0 + 1)) or hour in ('Tertia', 'Sexta', 'Nona') and not season or hour == 'Prima'
    return r0, v, g, short and hour not in ('Matutinum', 'Vespera')
KNEEL = [('O Crux ave spes', 'O Crux ave'), ('Veni Creátor', 'Veni Creátor'), ('Ave maris stella', 'Ave maris stella'), ('Tantum ergo Sacr', 'Tantum ergo'), ('Adsumus et nos cérnui', 'Adsumus et nos cérnui'),
         ('Quos Sánguine mercátus es', 'Quos Sánguine mercátus es')]             # n. 770, p. 219, "Item ad verba ... et ad illa: Quos sanguine mercatus es"; n. 1392, p. 408; Completorium 1911, p. 53
VERS = re.compile(r'^℣\. (?!Glória Patri|Dómine,? exáudi|Dóminus vob|Convérte|Deus,? in adjut|Et ne nos|Benedicámus|Fidélium|Ne projícias|Jube)')     # "Glória et honóre coronásti", "Glóriam et magnum decórem" and, at Lauds, "Adjutórium nostrum" are versicles
def day_(date, hour, cells, pr, rite):
    """cells: [[(la, en)...]]; returns them with the lines of bearing"""
    d = datetime.date.fromisoformat(date); f = (d - easter(d.year)).days; tri = -3 <= f <= -1; md = date[5:]; little = hour in ('Tertia', 'Sexta', 'Nona')
    season = -42 <= f <= -4 or -63 <= f < -42 and d.weekday() == 6; proc = hour == 'Vespera' and 0 <= f <= 2; adv = datetime.date(d.year, 11, 27); adv += datetime.timedelta((6 - adv.weekday()) % 7)      # adv: the first Sunday of Advent
    bow = ('Prosternunt se super formas', 'All prostrate on the forms') if pr else ('Omnes profunde inclinant', 'All bow profoundly')
    CH = lambda: [[plain(a) for a, _ in L if not OWN.match(a)] for L in cells]
    isresp = lambda head, P: head.startswith(('Responsori', 'Capitulum')) and not (proc and any(x.startswith('℟. Christus resúrgens') for x in P))
    def hd(P, L): m = re.match(r'^(?:⟦\w*⟧)?<h>([^<]*)</h>', L[0][0]) if L else None; return m.group(1) if m else ''
    prolix = False
    for L, Q in zip(cells, CH()):                                         # a responsory of the Hour with a verse at which the choir sits
        if hour not in ('Matutinum', 'Laudes', 'Prima') and Q and isresp(hd(Q, L), Q):
            r = respons(Q, hour, season); prolix = prolix or bool(r and not r[3])
    allt = [x for Q in CH() for x in Q]; gp = any(re.match(r'(?:℣\. )?Glória Patri', x) for x in allt); dead = any(re.match(r'(?:℣\. )?Réquiem ætérnam dona eis', x) for x in allt) and not gp
    k0 = next((c for c, Q in enumerate(CH()) if any(re.match(r'^(?:Psalmus|Canticum) ', x) for x in Q)), 0); gps = False                   # is Glória Patri said after the psalms of this Hour? (not at Prime of All Souls, whose Pretiosa has one)
    for L, Q in list(zip(cells, CH()))[k0:]:
        if hd(Q, L).startswith(('Capitul', 'Confiteor', 'Oratio', 'Canticum: ', 'Lectio', 'Ad Pret', 'Martyr')): break
        gps = gps or any(x.startswith('Glória Patri') for x in Q)
    three = not any(re.match(r'^Lectio iv\b', hd(Q, L)) for L, Q in zip(cells, CH()))
    out = []; psalms = lesson = memo = collect = vers = begun = chapter = O_ = False
    for c, L in enumerate(cells):
        mart = bool(L) and L[0][0] == '<h>Martyrologium</h>'
        if not (mart and rite == '1954'): L = [x for x in L if not OWN.match(x[0]) and not OLD.match(x[0])]      # (the Martyrology's own in the 1954 Office: martyr54.py)
        if hour in ('Prima', 'Completorium'): L = confit(L, hour)
        if hour == 'Completorium': L = blessing(L)
        if rite == '1954' and not any('A Septuagesima' in a for a, _ in L):                                # the book's rubric (Brev. 1924, p. 1), in full where it applies
            j = next((k for k, (a, _) in enumerate(L) if plain(a).startswith('Laus tibi Dómine')), None)
            if j is not None: L = L[:j] + [('⟦f⟧<n>A Septuagesima vero usque ad Feriam quintam in Cena Domini exclusive, omisso Allelúia, dicitur:</n>', '⟦f⟧<n>But from Septuagesima until Holy Thursday exclusive, Alleluia is omitted and there is said:</n>')] + L[j:]
        if not L: out.append(L); continue
        head = hd(None, L); h = bool(head); P = [plain(a) for a, _ in L]; M = []
        top = 1 if h else 0; add = {}
        def at(k, *x): add.setdefault(k, []).append(N(*x))
        first = lambda rx, s=0: next((k for k in range(s, len(P)) if re.search(rx, P[k])), None)
        nf = lambda k, fl='c': fl + ('n' if re.match(r'^⟦\w*n\w*⟧', L[k][0]) else '')      # a note goes with its line: where that is said only when no other Hour follows, so the note
        resp = re.match(r'^Responsori', head); psalm = first(r'^(?:Psalmus|Canticum) ')
        def begin(k):                                                     # on which side the Hour is begun (nn. 639-640, pp. 179-180), and the week of Advent (n. 1334, p. 391)
            if hour in ('Matutinum', 'Laudes', 'Vespera'): at(k, 'Hora incipit in ea parte chori in qua pendet tabella; in Duplicibus et supra, in parte dextra.', 'The Hour is begun on the side of the choir where the table hangs; on Duplex feasts and above, on the right side.', '640', 'cf')
            else: at(k, 'Hora incipit in ea parte chori in qua pendet tabella.', 'The Hour is begun on the side of the choir where the table hangs.', '639', 'cf')
            if hour == 'Vespera' and d == adv - datetime.timedelta(1): at(k, 'Hebdomada incipit in choro dextro.', 'The week begins in the right choir.', '1334', 'cf')
        if head == 'Incipit' or head.startswith(('Versus ante', 'Ante Matutinum')) or hour == 'Completorium' and (head == 'Confiteor' or not h and first(r'^℣\. Adjutórium|^℣\. Deus,? in adjut') is not None):
            k = first(PATER)
            if not begun: begun = True; begin(top)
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
            j2 = first(r'^℣\. Deus,? ?✠? ?in adjutórium')
            if hour == 'Laudes':                                          # "Ante Laudes præmittitur similiter (absque signo Crucis), Versiculus pro tempore notatus" (n. 646, p. 182)
                j = first(r'^℣\. (?!Deus,? ?✠? ?in adjut|Dómine,? lábia|Glória Patri)')
                if j is not None and (j2 is None or j < j2): at(j, 'Versiculum præmittit Hebdomadarius, absque signo crucis.', 'The Hebdomadarian says the versicle first, without the sign of the cross.', '646', 'cf')
            j = first(r'^℣\. Dómine,? lábia'); rise = 'Surgunt' if k is not None else 'Stant', 'All rise' if k is not None else 'All stand'
            if j is not None: at(j, rise[0] + ', versi ad altare; ad Dómine lábia pollice signant os signo crucis.', rise[1] + ', facing the altar; at Dómine lábia they sign the mouth with the thumb.', '646')
            if j2 is not None:
                if hour != 'Completorium': at(j if j is not None else j2, ('Hebdomadarius dicit Dómine lábia et Deus in adjutórium' if j is not None else 'Deus in adjutórium inchoat Hebdomadarius') + '; Chorus respondet.', ('The Hebdomadarian says Dómine lábia and Deus in adjutórium' if j is not None else 'The Hebdomadarian begins Deus in adjutórium') + '; the Choir answers.', '646' if j is not None else '642b', 'cf')
                g = ('prosternunt se', 'they prostrate') if pr else ('profunde inclinant', 'they bow profoundly')
                at(j2, ('Signant se signo crucis' if j is not None or hour in ('Completorium',) else rise[0] + ', versi ad altare, et signant se signo crucis') + '; ad Glória Patri %s; ad Sicut erat surgunt, chorus contra chorum, et tegunt caput.' % g[0],
                   ('All sign themselves with the cross' if j is not None or hour in ('Completorium',) else rise[1] + ', facing the altar, and sign themselves with the cross') + '; at Glória Patri %s; at Sicut erat they rise, choir facing choir, and cover the head.' % g[1], '642b')
                j = first(r'^Glória Patri', j2)
                if j is not None:                                         # n. 748, p. 212: the names "tam in Choro quam extra Chorum"; Glória Patri "sive cum Fratres recitant privatim divinum Officium"; n. 750, p. 213
                    at(j, 'Qui solus recitat, ad Glória Patri et ad nomina Jesu, Maríæ et Domínici caput inclinat.', 'One who recites alone bows the head at Glória Patri and at the names of Jesus, Mary and Dominic.', '748', 'a')
                    at(j, 'Quoties nomen Jesu, Maríæ vel Domínici pronuntiatur, caput inclinant, nisi amplius facere debeant.', 'Whenever the name of Jesus, of Mary or of Dominic is said, all bow the head, unless they must do more.', '748', 'cf')
                    at(j, 'Qui aliquid inchoat vel dicit, caput inclinat; Hebdomadarius etiam ad verba Dóminum nostrum Jesum Christum.', 'He who begins or says anything bows the head; the Hebdomadarian also at the words Dóminum nostrum Jesum Christum.', '750', 'cf')
        elif head == 'Invitatorium':
            at(top, 'Stant omnes versi ad altare.', 'All stand facing the altar.', '647')
            at(top, 'In Duplicibus et supra quatuor Fratres Invitatorium inchoant, in medio chori (vel duo, si non solemniter celebrantur), et bini versus psalmi alternatim dicunt; in Dominicis, in diebus Octavis et infra Octavas solemnes duo; in Feriis, Vigiliis, festis trium Lectionum et infra Octavas simplices Versicularius.',
               'On Duplex feasts and above four Friars begin the Invitatory, in the middle of the choir (or two, if the feast is not kept solemnly), and two and two say the verses of the psalm in turn; on Sundays, octave days and within solemn octaves two; on ferias, Vigils, feasts of three lessons and within simple octaves the versicularian.', '650', 'cf')
            at(top, 'Accedentes ad medium chori, vel recedentes, caput inclinant versus crucem altaris.', 'Those who go to the middle of the choir, or leave it, bow the head towards the cross of the altar.', '751', 'cf')
            j = first(r'^(?:℣\. )?Quóniam ipsíus est mare')
            if j is not None:
                at(j, 'Ad verba Veníte, adorémus, et procidámus ante Deum genua flectunt, detecto capite.', 'At the words Veníte, adorémus, et procidámus ante Deum all kneel, heads uncovered.', '647')
                at(j, 'Post hunc versum, et post Glória Patri, qui Invitatorium cantant ad invicem inclinant.', 'After this verse, and after Glória Patri, those who sing the Invitatory bow to each other.', '649', 'cf')
            j = first(r'^(?:℣\. )?Glória Patri')
            if j is not None: at(j, 'Ad Glória Patri, versi ad invicem, inclinant usque ad genua.', 'At Glória Patri, facing each other, all bow to the knees.', '647')
        j = first(r'^Hymnus$')
        if j is not None:
            z = first(r'^Amen\.?$', j) or len(P); body = re.sub(r'[,.]', '', ' '.join(P[j + 1:z]))
            kn = [w for k_, w in KNEEL if k_ in body]
            at(j + 1, 'Stant, chorus contra chorum; ' + ''.join('ad %s genua flectunt; ' % w for w in kn) + 'ad ultimam stropham inclinant usque ad genua.', 'All stand, choir facing choir; ' + ''.join('at %s they kneel; ' % w for w in kn) + 'at the last strophe they bow to the knees.', '770' if kn else '757')
            if hour in ('Matutinum', 'Laudes', 'Vespera'): at(j + 1, 'Hymnum inchoant in Duplicibus et supra duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin the hymn, otherwise one; and it is said alternately.', '654', 'cf')
            elif hour == 'Tertia' and 49 <= f <= 51: at(j + 1, 'Hymnum inchoant duo Cantores.', 'Two cantors begin the hymn.', '1585', 'cf')       # Pentecost "et duabus sequentibus" (p. 464)
            else: at(j + 1, 'Hymnum unus inchoat; et dicitur alternatim.', 'One begins the hymn; and it is said alternately.', '654', 'cf')                 # "In cæteris autem Horis ... ab uno inchoantur" (p. 185)
        ps = psalm
        ant = first(r'^Ant\. ')
        canticle = re.match(r'^(Magnificat|Benedictus|Nunc dimittis|Canticum: (Magnificat|Benedictus|Nunc dimittis))', head) or ps is not None and re.search(r'^Canticum (?:B\. Mariæ|beátæ Maríæ|Zachar|Sime[oó]n)', P[ps])
        if canticle:
            k = ps if ps is not None else top; a = ant if ant is not None and ant < k else None
            if a is not None:
                if hour == 'Laudes' and md == '12-25': at(a, 'Antiphonam inchoat Prior, Cantore ei deferente; quæ tota ante Canticum dicitur.', 'The Prior begins the antiphon, which the cantor brings him; it is said whole before the canticle.', '1361', 'cf')
                if hour == 'Laudes' and tri: at(a, 'Antiphonam inchoat qui facit Officium, Cantore ei deferente.', 'He who does the Office begins the antiphon, which the cantor brings him.', '1431', 'cf')
                if hour == 'Vespera' and f == -3: at(a, 'Antiphonam inchoat Prior, Cantore ei deferente.', 'The Prior begins the antiphon, which the cantor brings him.', '1452', 'cf')
            if hour == 'Vespera' and f == -1: at(a if a is not None else k, 'Antiphonam inchoat Sacerdos ad altare, Cantore ei deferente; quæ tota ante Canticum dicitur.', 'The priest at the altar begins the antiphon, which the cantor brings him; it is said whole before the canticle.', '1536', 'cf')
            # "discooperto capite, quod deinceps non cooperiant usque ad finem Horæ" (n. 655, p. 185): the head stays uncovered; to stand to the end is not said, since they kneel, prostrate, or sit at ℣. Ne projícias
            at(k, 'Stant omnes detecto capite, quod deinceps non cooperiunt usque ad finem Horæ.', 'All stand with heads uncovered, and do not cover them again until the end of the Hour.', '655')
            if hour in ('Laudes', 'Vespera'): at(k, 'Canticum inchoant in Duplicibus et supra duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin the canticle, otherwise one; and it is said alternately.', '654', 'cf')
            else: at(k, 'Canticum unus inchoat; et dicitur alternatim.', 'One begins the canticle; and it is said alternately.', '654', 'cf')
            j = first(r'^℣\. Ne projícias')                               # Média vita: "Ad Versum autem sedeat Chorus, qui cantetur ab uno cui injunctum fuerit, in medio Chori" (n. 1396, p. 409; n. 656, p. 186; Completorium 1911, p. 55)
            if j is not None: at(j, 'Versum cantat unus, in medio chori; ceteri sedent.', 'One sings the verse, in the middle of the choir; the others sit.', '1396')
        elif ps is not None and head != 'Commemoratio Defunctorum' and not head.startswith(('Commemoratio', 'Salve', 'Ad Pretiosa')):
            if not psalms and not dead:
                psalms = True; k = ant if ant is not None and ant < ps else ps
                if not begun: begun = True; begin(k)
                if tri and hour == 'Matutinum': at(k, 'Ad inceptionem cujuslibet psalmi una candela exstinguitur; antiphona super Benedíctus incepta, ultima; reliqua in tenebris dicuntur.', 'At the beginning of each psalm one candle is put out; when the antiphon on the Benedictus has been begun, the last; the rest is said in darkness.', '1426b')
                if not (first(r'^Psalmus 116\b') is not None and f == -1):                       # Vespers of Holy Saturday have this psalm alone, at which all stand
                    at(k, 'Ad antiphonam stant, cooperto capite. Dum psalmus dicitur, stat chorus qui Horam inchoavit et alter sedet; deinde vicissim.' + (' Ad Glória Patri surgunt omnes et inclinant usque ad genua.' if gps else ''),
                       'All stand for the antiphon, heads covered. While a psalm is said, the choir that began the Hour stands and the other sits; then in turn.' + (' At Glória Patri all rise and bow to the knees.' if gps else ''), '652')
                at(k, 'Primum psalmum inchoat unus Cantor; versus dicuntur alternatim.', 'One cantor begins the first psalm; the verses are said alternately by the two choirs.', '651', 'cf')
                at(k, 'Antiphonæ ab utroque choro simul cantantur.', 'The antiphons are sung by both choirs together.', '656', 'cf')
                at(k, 'Qui legunt vel inchoant aliquid, detecto capite id faciunt.', 'Those who read or begin anything do so with head uncovered.', '742', 'cf')
                if hour == 'Matutinum' and md == '01-06' and ant is not None and P[ant].startswith('Ant. Affért'): at(k, 'Antiphonam inchoat qui facit Officium.', 'He who does the Office begins the antiphon.', '1369b', 'cf')
                if gps: at(k, 'Qui ad Glória Patri primi psalmi non adfuerit, veniam facit.', 'He who was not there at the Glória Patri of the first psalm makes the venia.', '797', 'cf')
            j = first(r'^Psalmus 148\b')
            if hour == 'Laudes' and j is not None:                        # "usque ad Ps. Laudate Dominum de Cœlis cum duobus sequentibus, ad quos manemus erecti" (n. 652, p. 184); in the Psalter of 1924 it mostly stands alone
                two = first(r'^Psalmus 149\b', j) is not None or any(x.startswith('Psalmus 149') for x in [plain(a) for a, _ in (cells[c + 1] if c + 1 < len(cells) else [])])
                at(j, 'Ad hunc psalmum et duos sequentes stant omnes.' if two else 'Ad hunc psalmum stant omnes.', 'At this psalm and the two that follow all stand.' if two else 'At this psalm all stand.', '652')
            j = first(r'^Canticum trium Puer')
            if j is not None: at(j, 'Ad penultimum versum inclinant usque ad genua.', 'At the last verse but one all bow to the knees.', '757')
        # n. 749, p. 213: "stando et capite detecto, quotiescumque dicuntur". The psalms stand in the data by reference (§...), so the note goes with the psalm; elsewhere with the words
        for n_, w, rx in ((112, 'Sit nomen Dómini benedíctum', r'[Ss]it nomen D[óo]mini bened[íi]ctum'), (110, 'Sanctum et terríbile nomen ejus', r'[Ss]anctum,? et terr[íi]bile nomen')):
            js = [j for j in (first(r'^Psalmus %d\b' % n_), first(rx)) if j is not None]
            if js and not dead: at(min(js), 'Ad verba %s stantes caput inclinant, detecto capite.' % w, 'At the words %s all, standing, bow the head, uncovered.' % w, '749')
        j = first(r'^Psalmus 116\b')
        if j is not None: at(j, 'Ad hunc psalmum stant omnes.', 'At this psalm all stand.', '652')
        for j in [k for k, x in enumerate(P) if re.match(r'^Ant\. Sub tuum præs[íi]dium', x)]: at(j, 'Ad totam antiphonam Sub tuum genua flectunt.', 'For the whole antiphon Sub tuum all kneel.', '771')       # p. 219; Completorium 1911, p. 20, "Hic genuflectitur"
        if hour == 'Vespera' and '12-17' <= md <= '12-23' and not O_:     # pp. 392-393
            j = first(r'^Ant\. O (?:Sapi|Adon|Radix|Clavis|Oriens|Rex|Emm)')
            if j is not None: O_ = True; at(j, 'Antiphonam O inchoat Frater cui Cantor imposuerit, incipiendo a majoribus.', 'The antiphon O is begun by the friar to whom the cantor gives it, beginning with the seniors.', '1339', 'cf')
        if hour == 'Matutinum' and not head.startswith('Incipit') and head != 'Ante Matutinum':
            j = first(PATER)
            if tri:                                                       # "non pronuntietur Et ne nos, sed facto signo a Prælato, Lector incipiat" (n. 1429, p. 417; both Breviaries on the page)
                j = first(r'Pater noster\.?,? secreto') if not lesson or j is None else j
                if j is not None and first(r'^(?:Post ℣|Dicto Pater|Pater noster)') is not None and not head.startswith(('Lectio', 'Resp')): at(j, 'Ad Pater noster omnes profunde inclinant, detecto capite; facto signo a Prælato surgunt.', 'At the Our Father all bow profoundly, heads uncovered; at the sign of the Prelate they rise.', '1429')
            elif j is not None: at(j, 'Omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'All bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
        if re.match(r'^Lectio', head) and hour == 'Matutinum':
            j = first(r'^℣\. Jube'); g = first(r'^L[ée]ctio sancti Ev')
            if g is None and re.match(r'^Lectio (?:j|vij|viij|ix)$', head) and first(r'^Benedictio\. (?:Evangélica|Per Evangélica|Ille)') is not None:                 # the title is lost in the text: before the Gospel's own first line
                g = first(r'^In illo témpore'); g = g - 1 if g is not None and re.match(r'^Cap\. ', P[g - 1]) else g
            if j is not None and (not lesson or re.match(r'^Lectio (?:j|iv|vij)$', head)): at(j, 'Ad benedictionem inclinant usque ad genua, cooperto capite; ad lectionem sedent.', 'At the blessing all bow to the knees, heads covered; at the lesson they sit.', '665b')
            if head == 'Lectio j' and not lesson:
                k = j if j is not None else top; pasch = 0 <= f <= 55
                if tri: at(k, 'Lamentationem primam cantat qui facit Officium, qui et ultimam lectionem legit; secundam et tertiam digniores.', 'He who does the Office sings the first Lamentation, and reads the last lesson also; the worthier sing the second and the third.', '1430', 'cf')
                elif md == '11-01': at(k, 'Primam lectionem et ultimam legit qui facit Officium; ceteras Fratres a majoribus ad minores.', 'He who does the Office reads the first lesson and the last; the friars read the others, from the seniors to the juniors.', '867b', 'cf')
                elif three and pasch and g is not None: at(k, 'Lectiones leguntur ut in III. Nocturno alterius temporis: prima a Diacono, ultima ab eo qui facit Officium, vel ab Hebdomadario.', 'The lessons are read as in the third nocturn at other times: the first by a deacon, the last by the one who does the Office, or the Hebdomadarian.', '869', 'cf')
                elif three: at(k, 'Lectiones singulas singuli Fratres legunt, incipiendo a junioribus; ultimam Hebdomadarius.', 'A different friar reads each lesson, beginning with the juniors; the Hebdomadarian reads the last.', '867', 'cf')
                else: at(k, 'Lectiones singulas singuli Fratres legunt, incipiendo a junioribus; septimam Diaconus, ultimam qui facit Officium, vel Hebdomadarius.', 'A different friar reads each lesson, beginning with the juniors; the seventh is read by a deacon, the last by the one who does the Office, or the Hebdomadarian.', '867', 'cf')
                # the reader after his lesson: n. 766, p. 218, "nisi fiant prostrationes"; n. 784, pp. 222-223; Good Friday and Holy Saturday, nn. 1479, 1519
                if pr or f in (-2, -1): at(k, 'Lector, finita lectione, prosternit se inter pulpitum et gradus presbyterii.', 'When he has finished the lesson the reader prostrates between the lectern and the steps of the sanctuary.', '1479' if tri else '784', 'cf')
                else: at(k, 'Lector, finita lectione, profunde inclinat inter pulpitum et gradus presbyterii.', 'When he has finished the lesson the reader bows profoundly between the lectern and the steps of the sanctuary.', '766', 'cf')
            if g is not None: at(g, 'Dum Evangelium legitur stant omnes, detecto capite.', 'While the Gospel is read all stand, heads uncovered.', '665c')
            lesson = True
        if hour == 'Matutinum' and re.match(r'^(?:Evangelium|Genealogia)', head):                                 # Christmas and the Epiphany, after the ninth responsory (pp. 397, 401; n. 741, p. 211)
            at(top, 'Stant omnes, detecto capite, dum Evangelium cantatur.', 'All stand, heads uncovered, while the Gospel is sung.', '741')
            at(top, 'Dum cantatur nonum Responsorium, Diaconus a Prælato petit benedictionem; quo finito, Evangelium cantat ad pulpitum.', 'While the ninth responsory is sung, the deacon asks the blessing of the Prelate; when it is finished, he sings the Gospel at the lectern.', '1354' if md == '12-25' else '1369c', 'cf')
        r = respons(P, hour, season) if resp or head.startswith('Capitulum') and hour != 'Matutinum' else None; endr = None
        if proc and first(r'^℟\. Christus resúrgens') is not None:         # Easter Day and the two days after: the procession (nn. 1551-1554, pp. 454-455)
            r = None; j = first(r'^℟\. Christus resúrgens')
            at(j, 'Dicta oratione, fit processio de choro in ecclesiam, dum cantatur ℟. Christus resúrgens.', 'When the prayer has been said, the procession goes from the choir into the church, while ℟. Christus resúrgens is sung.', '1551')
            at(j, 'Cantores responsorium inchoant; Versum duo Fratres cantant.', 'The cantors begin the responsory; two friars sing the verse.', '1553', 'cf')
        if proc and first(r'^Ant\. Regína cæli') is not None and memo_ok(P): at(first(r'^Ant\. Regína cæli'), 'Cantores Regína cæli inchoant, et Fratres eam prosequendo revertuntur in chorum.', 'The cantors begin Regína cæli, and the friars, singing it, return into the choir.', '1554')
        if r:
            r0, v, g, short = r; k = top if resp else r0; endr = max([x for x in (r0, v, g) if x is not None]) + 1
            again = [x for x in range((v if v is not None else r0) + 1, len(P)) if RS.match(P[x]) and '*' in P[x] and bare(P[x])[:16] == bare(P[r0])[:16]]
            if hour == 'Matutinum':
                if g is not None: at(k, 'Sedent; ad Glória Patri surgunt, et inclinant usque ad genua, et stant usque ad finem responsorii.', 'All sit; at Glória Patri they rise and bow to the knees, and stand to the end of the responsory.', '659')
                if head == 'Responsorium j':
                    if tri: at(k, 'Singula responsoria unus cantat, in medio chori.', 'One friar sings each responsory, in the middle of the choir.', '1430', 'cf')
                    else: at(k, 'In Duplicibus et supra duo Fratres responsorium cantant, ultimum vero quatuor; alias unus.', 'On Duplex feasts and above two Friars sing a responsory, but the last four; otherwise one.', '661', 'cf')
                if P[r0].startswith('℟. Aspíciens') and d == adv: at(k, 'Hoc responsorium cantat Prior, vel alius cui Cantor injunxerit; et finita repetitione post Glória Patri idem reincipit.', 'The Prior, or another whom the cantor has named, sings this responsory; and when the part after Glória Patri has been repeated he begins it again.', '1335b', 'cf')
                if again: at(again[-1], 'Dum responsorium reincipitur, stant donec totum fuerit percantatum.', 'While the responsory is begun again, all stand until it has been sung through.', '659')
            elif short:
                if g is not None: at(k, 'Ad Glória Patri inclinant usque ad genua.', 'At Glória Patri all bow to the knees.', '757')
                at(k, 'In Duplicibus et supra duo Fratres responsorium cantant, in medio chori; alias unus, in loco suo; et repetit totus chorus.', 'On Duplex feasts and above two Friars sing the responsory, in the middle of the choir; otherwise one, in his place; and the whole choir repeats it.', '663', 'cf')
            elif hour != 'Laudes':
                gl = g is not None or v is None
                at(k, 'Stant, chorus contra chorum, usque ad versum; dum versus dicitur sedent; ' + ('ad Glória Patri surgunt et inclinant usque ad genua.' if gl else 'ad resumptionem surgunt.'), 'All stand, choir facing choir, up to the verse; while the verse is said they sit; ' + ('at Glória Patri they rise and bow to the knees.' if gl else 'at the part repeated they rise.'), '659' if hour == 'Vespera' else '660')
                if hour == 'Vespera': at(k, 'In Duplicibus et supra quatuor Fratres responsorium cantant, quos Cantor assignaverit.', 'On Duplex feasts and above four Friars, named by the cantor, sing the responsory.', '661', 'cf')
                else: at(k, 'Responsorium unus cantat, in medio chori, etiam in Duplicibus.', 'One friar sings the responsory, in the middle of the choir, on Duplex feasts also.', '661', 'cf')          # "Item Responsoria Horarum de quibus n.° præcedenti, ab uno cantentur" (p. 187); In pace: n. 1392, p. 408
        if hour == 'Vespera':                                             # the Prosa of the Purification (n. 1619, p. 475)
            j = first(r'^Invioláta')
            if j is not None: at(j, 'Prosam cantat uterque chorus alternatim.', 'The two choirs sing the prose in turn.', '1619', 'cf')
        if little and f == 6 and psalms:                                  # Saturday in the octave of Easter (p. 456)
            j = first(r'^(?:℟\. )?Allelúia')
            if j is not None: at(j, 'Allelúia cum Versu a toto choro cantatur, Cantore hebdomadæ incipiente.', 'The whole choir sings Allelúia with its verse, the cantor of the week beginning.', '1558', 'cf')
        # the versicle after the hymn, in the nocturns, and "post ℟℟. Horarum" (n. 664, p. 188)
        chapter = chapter or head.startswith(('Capitulum', 'Responsori')); ok = hour in ('Matutinum', 'Laudes', 'Vespera', 'Completorium') or chapter
        if not vers and ok and not head.startswith(('Incipit', 'Versus', 'Ante', 'Memoria', 'Confiteor', 'Lectio', 'Oratio', 'Preces', 'Conclusio', 'Evang', 'Genea')) and not (resp and not endr):
            after = first(r'^Amen\.?$') if first(r'^Hymnus$') is not None or head == 'Hymnus' else endr
            j = next((k for k in range(after or 0, len(P)) if VERS.match(P[k]) and not (hour in ('Prima', 'Completorium') and P[k].startswith('℣. Adjutórium'))), None) if not h or after is not None else None
            if j is not None and j + 1 < len(P) and P[j + 1].startswith('℟.'):
                vers = True
                if tri: at(j, 'Versiculum in Nocturnis cantat unus, sub tono speciali.', 'One sings the versicle in the nocturns, in its special tone.', '1428', 'cf')
                else: at(j, 'Versiculum in Duplicibus et Totis Duplicibus dicunt duo, in medio chori; alias Versicularius, in loco suo.', 'On Duplex and Totum Duplex feasts two say the versicle, in the middle of the choir; otherwise the versicularian, in his place.', '664', 'cf')
        if re.match(r'^(?:Hymnus |Canticum:? )?Te Deum', head): at(top, 'In Duplicibus et supra inchoant duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin it, otherwise one; and it is said alternately.', '654', 'cf'); at(top, 'Stant, chorus contra chorum; ad versum Te ergo quǽsumus genua flectunt.', 'All stand, choir facing choir; at the verse Te ergo quǽsumus they kneel.', '770')
        cap_ = re.match(r'^Capitulum', head) and (rite == '1909' or not any(x.startswith('Non dicatur Capitulum') for x in P))          # 1954, Christmas Lauds: "Non dicatur Capitulum, neque Hymnus neque ℣." (Brev. 1924, p. 266, pdf 344)
        if cap_:
            q = add.setdefault(top, []); q[0:0] = [N('Capitulum legit Hebdomadarius, stans versus ad altare; Chorus respondet Deo grátias.', 'The Hebdomadarian reads the chapter, standing, facing the altar; the Choir answers Deo grátias.', '666', 'cf'),
                N('Stant versi ad invicem, et deinceps non sedent usque ad finem Horæ.' if not prolix else 'Stant versi ad invicem.', 'All stand facing each other, and do not sit again until the end of the Hour.' if not prolix else 'All stand facing each other.', '666')]
        k = next((k for k in range(len(P)) if KY.search(P[k]) and '<n>' not in L[k][0]), None)
        if (head.startswith('Preces') or head == 'Oratio') and k is not None and gp and not (hour in ('Vespera', 'Completorium') and f == -4):
            j = first(PATER); w = '672' if hour == 'Completorium' else '673' if hour == 'Prima' else '674'
            # "In Vesperis, Laudibus et cæteris Horis ... dicitur a Fratribus prostratis super formas: Kyrie eleison, etc., Pater noster" (n. 674, p. 192): before the Kyrie; at Prime and Compline at the Pater noster (nn. 672-673)
            if w == '674' and pr or j is None and 'Pater noster' in P[k]: at(k, bow[0] + ', detecto capite.', bow[1] + ', heads uncovered.', w)
            elif j is not None: at(j, bow[0] + ', detecto capite.', bow[1] + ', heads uncovered.', w)
            at(k, 'Cantor inchoat Kýrie, eléison, et chorus prosequitur.', 'The cantor begins Kýrie, eléison, and the choir goes on.', w, 'cf')
            j = first(r'^℣\. Carnis') if hour == 'Completorium' else first(r'^℣\. Dignáre') if hour == 'Prima' else first(r'^℣\. Et ne nos'); j = j if j is not None or w != '674' else k
            if j is not None: at(j, *(('Hebdomadarius solus erectus, versus ad altare, dicit alte hunc versum et sequentia.', 'The Hebdomadarian alone, upright and facing the altar, says this versicle aloud and what follows.', w, 'cf') if w != '674' else ('Hebdomadarius erectus dicit ℣. Et ne nos, et reliqua.', 'The Hebdomadarian, upright, says ℣. Et ne nos, and the rest.', w, 'cf')))
        if not collect and gp and (head == 'Oratio' or first(r'^Orémus\.?$') is not None) and not head.startswith(('Memoria', 'Salve', 'Ad Pretiosa', 'Commemoratio', 'Preces')):
            j = first(r'^℣\. (?:Dóminus vobíscum|Dómine,? exáudi)'); j = j if j is not None else first(r'^Orémus')
            if j is not None:
                collect = True
                at(j, ('Prostrati manent' if pr else 'Stant detecto capite; ad orationem profunde inclinant') + ' usque ad Qui tecum vel Qui vivis.', ('All remain prostrate' if pr else 'All stand with heads uncovered; at the prayer they bow profoundly') + ' until Qui tecum or Qui vivis.', '667b' if not pr else '783')
                at(j, 'Ad nomina Jesu, Maríæ et Domínici, quoties in orationibus proferuntur, inclinant usque ad genua.', 'Whenever the names of Jesus, Mary and Dominic are said in the prayers, all bow to the knees.', '760', 'cf')
        if head.startswith('Memoria') and not memo:
            memo = True; at(top, 'Ad memorias stant, detecto capite; ad conclusionem ultimæ orationis, si nomen Jesu in ea exprimitur, ' + ('prosternunt se.' if pr else 'profunde inclinant.'), 'At the Memoriæ all stand, heads uncovered; at the conclusion of the last prayer, if the name of Jesus is said in it, they ' + ('prostrate.' if pr else 'bow profoundly.'), '667b')
        j = first(r'^℣\. Benedicámus Dómino')
        if j is not None and not dead: at(j, 'Benedicámus dicit Hebdomadarius.' if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') else 'Benedicámus dicunt qui Versiculum dixerunt; si Officium non cantatur, Hebdomadarius.', 'The Hebdomadarian says Benedicámus.' if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') else 'Those who said the versicle say Benedicámus; when the Office is not sung, the Hebdomadarian.', '668', 'cf')
        if j is not None and hour == 'Prima':                             # after Prime: who reads the Martyrology (n. 871, p. 252); the solemn Chapters (nn. 1346, 1633b, pp. 395, 481)
            m = next((Q for L_, Q in zip(cells, CH()) if L_ and L_[0][0] == '<h>Martyrologium</h>'), [])
            if any(re.match(r'^J(?:esus|ESUS) C(?:hristus|HRISTUS),? ætérnus Deus', x) for x in m): at(len(L), 'Fratres ad Capitulum progrediuntur, præcedente Prælato, et majoribus subsequentibus.', 'The friars go to the Chapter, the Prelate first, and the seniors after him.', '1346', 'cf')
            elif any(ANN.match(x) for x in m): at(len(L), 'Habetur Capitulum solemne, ut in Vigilia Nativitatis Domini.', 'The solemn Chapter is held, as on the Vigil of Christmas.', '1633b', 'cf')
            elif m: at(len(L), 'Deinde Calendas legit unus novitiorum, vel alius.', 'Then one of the novices, or another, reads the Martyrology.', '871', 'cf')
        if j is not None and hour == 'Vespera' and d.weekday() == 6 and not tri:                                  # pp. 512, 514
            if d.day <= 7: at(len(L), 'Prima Dominica mensis: post Vesperas fit processio sanctissimi Rosarii; ad primam stropham Ave maris stella genua flectunt.', 'First Sunday of the month: after Vespers the procession of the most holy Rosary is made; at the first strophe of Ave maris stella all kneel.', '1731', 'cf')
            elif d.day <= 14: at(len(L), 'Secunda Dominica mensis: post Vesperas fit processio sanctissimi Nominis Dei.', 'Second Sunday of the month: after Vespers the procession of the most holy Name of God is made.', '1735', 'cf')
        k = first(r'^℣\. Fidélium')
        if k is not None and not dead:
            at(k, 'Fidélium dicit Prælatus, vel Hebdomadarius, graviter et distincte.', 'The Prelate, or the Hebdomadarian, says Fidélium, gravely and distinctly.', '669', nf(k, 'cf'))
            j = first(PATER, k)
            if j is not None:
                at(j, bow[0] + '.', bow[1] + '.', '669b', nf(j))          # at Compline the Pater noster and Credo are said "etiamsi sequatur Matutinum" (n. 223, p. 58)
                k = first(r'^Ant\. Salve Reg', j)
                if k is not None and hour != 'Completorium': at(k, 'Genua flectunt, corpore erecto et detecto capite, versi ad invicem, usque ad finem; Hebdomadarius surgit ad versiculos et orationes.', 'All kneel upright, heads uncovered, facing each other, to the end; the Hebdomadarian rises for the versicles and prayers.', '669b', nf(k))
        if head.startswith('Salve'):
            at(top, 'Ad Salve Regína genua flectunt, versi ad invicem; iterum ad Eja ergo, versi ad altare, usque ad O clemens.', 'At Salve Regína all kneel, facing each other; again at Eja ergo, facing the altar, until O clemens.', '771')
            at(top, 'Ad nomina Jesu et Maríæ inclinant usque ad genua.', 'At the names of Jesus and Mary they bow to the knees.', '760')
            at(top, 'Ad aspersionem aquæ benedictæ caput detectum inclinant.', 'At the sprinkling with holy water they bow the head, uncovered.', '752')
            at(top, 'In Duplicibus et Totis Duplicibus duo antiphonam incipiunt, in medio chori; alias unus, in sede sua, versus ad altare.', 'On Duplex and Totum Duplex feasts two begin the antiphon, in the middle of the choir; otherwise one, in his place, facing the altar.', '1755', 'cf')
            at(top, 'Dum cantatur antiphona, Hebdomadarius Fratres aqua benedicta aspergit.', 'While the antiphon is sung, the Hebdomadarian sprinkles the friars with holy water.', '1758', 'cf')
            j = first(r'^℣\. Dignáre me')
            if j is not None: at(j, 'Versiculum dicunt Ceroferarii.', 'The candle-bearers say the versicle.', '1761', 'cf')
            j = first(r'^Ant\. O lumen')
            if j is not None: at(j, 'Antiphonam O lumen incipiunt Ceroferarii; quam cantando Fratres intrant chorum.', 'The candle-bearers begin the antiphon O lumen; and singing it the friars enter the choir.', '1762', 'cf')
            k = first(r'^De S\. P\. N\. Dominico'); k = k if k is not None else j
            if k is not None and d.weekday() == 6 and 22 <= d.day <= 28: at(k, 'Quarta Dominica mensis: Cantor incipit ℟. O spem miram, quod Fratres genuflexi prosequuntur ad altare S. P. Domínici.', 'Fourth Sunday of the month: the cantor begins ℟. O spem miram, which the friars go on with, kneeling, at the altar of Saint Dominic.', '1766', 'cf')
        if hour == 'Completorium' and rite == '1909' and head.startswith('Litani'):                               # the Litany after Compline (pp. 192-193); in the Office of 1924 it is no longer said (§ XXXIX.2)
            at(top, 'Prostrati usque ad ultimam orationem inclusive.' if pr else 'Genuflexi usque ad ultimam orationem inclusive.', 'All prostrate, to the last prayer inclusive.' if pr else 'All kneel, to the last prayer inclusive.', '675')
            at(top, 'Caput discooperiunt usque ad Sancta María, et ab Agnus Dei usque ad finem.', 'They uncover the head until Sancta María, and from Agnus Dei to the end.', '678')
        if mart and rite == '1909':                                       # the solemn lessons of the Martyrology of 1890; those of 1925: martyr54.py. The two rubrics of the book stand in the text
            j = first(r'^Prosternant se fratres')
            if j is not None:                                             # n. 1347, p. 395
                at(top, 'Ad signum Prælati surgunt; Cantor lectionem cantat.', 'At a sign from the Prelate all rise; the cantor sings the lesson.', '1347'); at(j + 1, 'Sedent, dum Cantor lectionem prosequitur.', 'All sit while the cantor continues the lesson.', '1347')
            j = first(ANN)
            if j is not None: at(j + 1, 'Omnes prosternunt se, donec Prior signum fecerit.', 'All prostrate until the Prior gives the sign.', '792')                 # pp. 224-225
            j = first(r'^Hac die,? quam fecit')
            if j is not None: at(j, 'Stant detecto capite.', 'All stand with heads uncovered.', '1546'); at(j + 1, 'Sedent.', 'All sit.', '1546')                # p. 453
        if head == 'Ad Pretiosa':
            at(top, 'Stant detecto capite.', 'All stand with heads uncovered.', '743')
            j = first(r'^Sancta María et omnes')
            if j is not None: at(j, 'Inclinant usque ad genua.', 'All bow to the knees.', '758')
            j = first(r'^Glória Patri')
            if j is not None: at(j, 'Ad Glória Patri inclinant usque ad genua.', 'At Glória Patri all bow to the knees.', '757')            # "Ad omnia Gloria Patri (excepto primo in inchoatione Horarum) ... in Pretiosa" (p. 215)
            j = first(PATER)
            if j is not None: at(j, 'Profunde inclinant; ad Et ne nos surgunt.', 'All bow profoundly; at Et ne nos they rise.', '764')
        if hour == 'Prima' and head.startswith(('Lectio', 'Evangelium')):
            j = first(r'^℣\. Jube'); g = first(r'^(?:Secúndum|L[ée]ctio sancti|In illo témpore)'); b = first(r'^Benedictio\. '); rule = first(r'Régula|Constitutión|Regula|Constitution') is not None and first(r'^Benedictio\. Regulár') is not None
            if g is not None and not rule: at(j if j is not None else top, 'Ad benedictionem inclinant usque ad genua; ad Evangelium stant, detecto capite.' if b is not None else 'Ad Evangelium stant, detecto capite.', 'At the blessing all bow to the knees; at the Gospel they stand, heads uncovered.' if b is not None else 'At the Gospel they stand, heads uncovered.', '665c')
            else:                                                         # the Rule or the Constitutions: "in omnibus Benedictionibus ante Lectiones, sive in Choro, sive in Capitulo" (n. 758, p. 215); sitting, the head covered (n. 743, p. 211, "nisi dum legitur de Constitutionibus ... et dum ibidem sedent")
                if j is not None and b is not None: at(j, 'Ad benedictionem inclinant usque ad genua.', 'At the blessing all bow to the knees.', '758')
                k = first(r'^Séquitur in Régula'); k = k if k is not None else (first(r'^℟\. Amen', b) + 1 if b is not None and first(r'^℟\. Amen', b) is not None else top)
                at(k, 'Ad lectionem sedent, cooperto capite.', 'At the lesson all sit, heads covered.', '743')
        if hour == 'Prima' and head.startswith('Commemoratio') and md == '12-24':                                  # pp. 395-396
            j = first(r'^Psalmus 116\b'); add.setdefault(j if j is not None else len(L), []).insert(0, N('Fit sermo; deinde Prælatus Fratres invitat, dat absolutionem generalem, et ipse incipit psalmum Laudáte Dóminum.', 'There is a sermon; then the Prelate addresses the friars, gives the general absolution, and himself begins the psalm Laudáte Dóminum.', '1349', 'cf'))
        for k in range(len(L) + 1):
            M += add.get(k, [])
            if k < len(L): M.append(L[k])
        out.append(M)
    return tri_(hour, out, rite, f) if tri else out
ANN = re.compile(r'^Annuntiátio(?:nis)?,? (?:beat[íi]ssimæ|beátæ|B\.) ?(?:semper )?(?:Vírginis )?Mar[íi]æ')
def memo_ok(P): return any(x.startswith('℣. Ora pro nobis sancta Dei') for x in P)
def tri_(hour, cells, rite, f):
    """the Hours of the three days before Easter (nn. 1427-1435, 1479-1481, 1519). The Breviary's own rubrics tell most of it; in the 1909 Office they stand only with
    Full rubrics, so the bearing is said here too, wherever no rubric shown to all says it (when the builder shows them, these lines go away of themselves)"""
    if f == -1 and hour in ('Vespera', 'Completorium'): return cells
    show = [plain(a) for L in cells for a, _ in L if '<n>' in a and not OWN.match(a) and not re.match(r'^⟦\w*f\w*⟧', a)]
    says = lambda rx: any(re.search(rx, x) for x in show); ins = lambda c, k, *x: cells[c].insert(k, N(*x))
    psc = next((c for c, L in enumerate(cells) if any(re.match(r'^(?:Psalmus|Canticum) ', plain(a)) for a, _ in L)), None)
    p50 = next((c for c, L in enumerate(cells) if c > (psc or 0) and any(re.match(r'^Psalmus 50\b', plain(a)) for a, _ in L) and any(plain(a).startswith('Christus factus') or re.match(r'^(?:Canticum: )', plain(a)) for M in cells[:c] for a, _ in M)), None)
    ora = next((c for c, L in enumerate(cells) if any(plain(a).startswith('Réspice') for a, _ in L)), None)
    if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') and f == -3 and ora is not None:            # "ad quam Fratres inclinent" (n. 1435, p. 419); no prostration this day after Lauds (n. 786)
        k = next(k for k, (a, _) in enumerate(cells[ora]) if plain(a).startswith('Réspice')); ins(ora, k, 'Ad orationem Fratres inclinant.', 'At the prayer the friars bow.', '1435')
    if p50 is not None and (hour == 'Laudes' or f != -3) and not says(r'pros?tern(?:ant|unt) se'):
        k = 1 if cells[p50] and '<h>' in cells[p50][0][0] else 0
        if hour == 'Laudes': ins(p50, k, 'Finito versu Mortem autem crucis, prosternunt se super formas ad Pater noster, et sic manent donec Prælatus signum fecerit.', 'When the verse Mortem autem crucis is finished, all prostrate on the forms for the Our Father, and remain so until the Prelate gives the sign.', '1433')
        else: ins(p50, k, 'Finita antiphona, prosternunt se super formas ad Pater noster, et sic manent donec Prælatus signum fecerit.', 'When the antiphon is finished, all prostrate on the forms for the Our Father, and remain so until the Prelate gives the sign.', '1480')
    if hour == 'Laudes' and not says(r'versi ad [Aa]ltare'):
        c = next((c for c, L in enumerate(cells) if L and plain(L[0][0]) == 'Canticum: Benedictus'), None)
        if c is not None: ins(c, len(cells[c]), 'Dum cantantur Kýrie et versus, stant versi ad altare.', 'While the Kýrie and the verses are sung, all stand facing the altar.', '1432')
    if hour not in ('Laudes', 'Vespera') and psc is not None or hour == 'Vespera' and f == -2:                  # the beginning of the Hour (n. 1427, p. 417; nn. 1479-1480, p. 432)
        k = next((k for k, (a, _) in enumerate(cells[psc]) if re.match(r'^(?:Ant\.|Psalmus|Canticum) ', plain(a)) or OWN.match(a)), 0); sg = says(r'signaverint|signet')
        if f == -3: ins(psc, k, 'Ad Pater noster omnes profunde inclinant, detecto capite' + ('.' if sg else '; deinde surgunt, et versi ad altare signant se signo crucis.'), 'At the Our Father all bow profoundly, heads uncovered' + ('.' if sg else '; then they rise and, facing the altar, sign themselves with the cross.'), '642' if sg else '1427')
        elif not says(r'prostrati super formas|prosternant se Fratres'): ins(psc, k, 'Ad Pater noster prosternunt se super formas; deinde surgunt, et versi ad altare signant se signo crucis.', 'At the Our Father all prostrate on the forms; then they rise and, facing the altar, sign themselves with the cross.', '1479' if hour == 'Matutinum' else '1480')
    return cells
