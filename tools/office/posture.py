#!/usr/bin/env python3
"""The rubrics of bearing in choir (to stand, sit, kneel, bow, uncover the head), in both Offices.
  python3 tools/office/posture.py 1954|1909 [--check]     after finish24.py / finish09.py; a second run changes nothing
Source: Cæremoniale O.P. 1869 (Mechlin), Pars II, Cap. II, Art. I (nn. 632-682) and Art. IV (nn. 736-806); tools/caer/text/p2c2a1.txt,
p2c2a4.txt. For 1954 the later books print the same: Matutinum O.P. 1936 pp. 2-3 (invitatory, responsories), Completorium O.P. 1949
(Compline), the Ordo of 1944 ("Preces et Prostr." on ferias). Each line names its paragraph: "⟨642⟩" at its end (js/office.js
makes it a link to the Cæremoniale with Full rubrics, and leaves it out otherwise). Every line is for the choir (⟦c⟧): "acta reverentiales
... intelliguntur esse faciendi in Choro et non extra Chorum" (n. 737). A line stands only where the bearing changes.
A line for Full rubrics only (who sings or begins a part) is ⟦cf⟧; the one bearing ordered outside choir also, the bow of the head (n. 748), is ⟦a⟧.
22 Dec 2026: gone over against the book, every paragraph that a rule stands on seen on its page (pdf page = page + 27 in 1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2.pdf);
the proper ceremonies of the seasons from Pars IV, Cap. I (nn. 1334-1687), the readers from n. 867, the Salve from nn. 1755-1766. The page and number stand
with each rule below; the table of the corrections, with the findings they answer, in the commit. A line keeps its own paragraph: one number to a line.
Prostrations (nn. 781-786; Brev. S.O.P. 1924 § XLI, p. [47]; Brev. 1909 § XXXVIII.6, p. liv: "Prostrationes super formas faciendæ tantum
sunt quando Officium fit de Feria extra tempus Paschale"): they go with the ferial Preces of Lauds, Vespers and the little Hours ("Intermittuntur
etiam Preces in Nona, quandocumque in eadem intermittuntur prostrationes", § XLII.3), which both builders give by the book's rules, so an
Hour whose prayer has Kyrie eleison and Pater noster before it is prostrate; Matins and Prime as Lauds, Compline as Vespers (on the days
of the O antiphons, when Vespers have none, by the day and the next day: Ordo 1944, 18 Dec. "ad omnes Horas exc. Vesp.")."""
import collections, datetime, glob, hashlib, json, os, re, sys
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
LITTLE = ('Prima', 'Tertia', 'Sexta', 'Nona')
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
VERS = re.compile(r'^℣\. (?!Glória Patri|Dómine,? exáudi|Dóminus vob|Convérte|Deus,? in adjut|Et ne nos|Benedicámus Dómino|Fidélium|Ne projícias|Jube)')     # "Glória et honóre coronásti", "Glóriam et magnum decórem" and, at Lauds, "Adjutórium nostrum" are versicles
def solemn(t, rite):
    """a solemn feast: "In Festis Solemnibus, in his scilicet quæ correspondent Duplicibus primæ aut secundæ classis", apart from the common Tota Duplicia and the days within
    solemn octaves (nn. 575-576, p. 163). The titles of 1924 name the class; those of 1909 do not, so by the list of nn. 132-133 (pp. 34-35): of the Lord, of our Lady,
    natalitia of the Apostles, the Saints of our Order, "Cætera ... ut Festum Exaltationis S. Crucis"; not the common ones (S. Ambrose; n. 134)"""
    if 'Totum Duplex' not in t: return False
    return bool(re.search(r'Totum Duplex I+ classis', t)) if rite == '1954' else bool(re.search(r'O\. ?P\.|Apost|Crucis|Dómini|B\. Mar[íi]æ|Joseph|Joánnis Baptístæ|Trinit|Córporis|Pentec|Paschæ|Ascensi', t))
def day_(date, hour, cells, pr, rite, title=''):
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
        if hour == 'Completorium' and any(x.startswith('℣. Ne projícias') for x in Q): prolix = True              # Média vita: they sit at its verse (n. 1396, p. 409; n. 656, p. 186), so "deinceps non sedent" (n. 666, p. 189) is not said
    allt = [x for Q in CH() for x in Q]; gp = any(re.match(r'(?:℣\. )?Glória Patri', x) for x in allt); dead = any(re.match(r'(?:℣\. )?Réquiem ætérnam dona eis', x) for x in allt) and not gp
    k0 = next((c for c, Q in enumerate(CH()) if any(re.match(r'^(?:Psalmus|Canticum) ', x) for x in Q)), 0); gps = False                   # is Glória Patri said after the psalms of this Hour? (not at Prime of All Souls, whose Pretiosa has one)
    for L, Q in list(zip(cells, CH()))[k0:]:
        if hd(Q, L).startswith(('Capitul', 'Confiteor', 'Oratio', 'Canticum: ', 'Lectio', 'Ad Pret', 'Martyr')): break
        gps = gps or any(x.startswith('Glória Patri') for x in Q)
    souls = md == '11-02' and hour in LITTLE                              # the Hours of All Souls: no Glória Patri, but the prayer and its bow as on other days (n. 1685, p. 498; n. 765, pp. 217-218)
    three = not any(re.match(r'^Lectio iv\b', hd(Q, L)) for L, Q in zip(cells, CH()))
    out = []; psalms = lesson = memo = collect = vers = begun = chapter = O_ = pret = False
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
            j = first(r'^℣\. Dómine,? lábia'); up = k is not None or hour == 'Matutinum' and any(PATER.match(plain(a)) for M_ in out for a, _ in M_); rise = ('Surgunt', 'All rise') if up else ('Stant', 'All stand')              # "se erigant" (n. 642, p. 180; n. 646, p. 182); the Pater noster of Matins stands in the cell before in the 1909 Office
            if j is not None: at(j, rise[0] + ', versi ad altare; ad Dómine lábia pollice signant os signo crucis.', rise[1] + ', facing the altar; at Dómine lábia they sign the mouth with the thumb.', '646')
            if j2 is not None:
                if hour != 'Completorium': at(j if j is not None else j2, ('Hebdomadarius dicit Dómine lábia et Deus in adjutórium' if j is not None else 'Deus in adjutórium inchoat Hebdomadarius') + '; Chorus respondet.', ('The Hebdomadarian says Dómine lábia and Deus in adjutórium' if j is not None else 'The Hebdomadarian begins Deus in adjutórium') + '; the Choir answers.', '646' if j is not None else '642b', 'cf')
                g = ('prosternunt se', 'they prostrate') if pr else ('profunde inclinant', 'they bow profoundly')
                at(j2, ('Signant se signo crucis' if j is not None or hour in ('Completorium',) else rise[0] + ', versi ad altare, et signant se signo crucis') + '; ad Glória Patri %s; ad Sicut erat surgunt, chorus contra chorum, et tegunt caput.' % g[0],
                   ('All sign themselves with the cross' if j is not None or hour in ('Completorium',) else rise[1] + ', facing the altar, and sign themselves with the cross') + '; at Glória Patri %s; at Sicut erat they rise, choir facing choir, and cover the head.' % g[1], '642b')
                j = first(r'^Glória Patri', j2)
                if j is not None:                                         # n. 748, p. 212: the names "tam in Choro quam extra Chorum"; Glória Patri "sive cum Fratres recitant privatim divinum Officium"
                    at(j, 'Qui privatim recitat, ad Glória Patri et ad nomina Jesu, Maríæ et Domínici caput inclinat.', 'One who recites privately bows the head at Glória Patri and at the names of Jesus, Mary and Dominic.', '748', 'a')
                    at(j, 'Quoties nomen Jesu, Maríæ vel Domínici pronuntiatur, caput inclinant, nisi amplius facere debeant.', 'Whenever the name of Jesus, of Mary or of Dominic is said, all bow the head, unless they must do more.', '748', 'cf')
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
        elif ps is not None and not head.startswith(('Commemoratio', 'Salve', 'Ad Pretiosa', 'Invitatorium')):
            if not psalms and not dead:
                psalms = True; k = ant if ant is not None and ant < ps else ps
                if not begun: begun = True; begin(k)
                if tri and hour == 'Matutinum': at(k, 'Ad inceptionem cujuslibet psalmi una candela exstinguitur; antiphona super Benedíctus incepta, ultima; reliqua in tenebris dicuntur.', 'At the beginning of each psalm one candle is put out; when the antiphon on the Benedictus has been begun, the last; the rest is said in darkness.', '1426b')
                if not (first(r'^Psalmus 116\b') is not None and f == -1):                       # Vespers of Holy Saturday have this psalm alone, at which all stand
                    at(k, 'Ad antiphonam stant, cooperto capite. Dum psalmus dicitur, stat chorus qui Horam inchoavit et alter sedet; deinde vicissim.' + (' Ad Glória Patri surgunt omnes et inclinant usque ad genua.' if gps else ''),
                       'All stand for the antiphon, heads covered. While a psalm is said, the choir that began the Hour stands and the other sits; then in turn.' + (' At Glória Patri all rise and bow to the knees.' if gps else ''), '652')
                at(k, 'Primum psalmum inchoat unus Cantor; versus dicuntur alternatim.', 'One cantor begins the first psalm; the verses are said alternately by the two choirs.', '651', 'cf')
                at(k, 'Antiphonæ ab utroque choro simul cantantur.', 'The antiphons are sung by both choirs together.', '656', 'cf')
                at(k, 'Qui legit vel inchoat aliquid, detecto capite id facit.', 'He who reads or begins anything does so with head uncovered.', '742', 'cf')          # p. 211
                at(k, 'Qui inchoavit, caput inclinat; Hebdomadarius etiam ad verba Dóminum nostrum Jesum Christum.', 'He who has begun it bows the head; the Hebdomadarian also at the words Dóminum nostrum Jesum Christum.', '750', 'cf')          # p. 213 (one number to a line: the button of the page opens one paragraph)
                if hour == 'Matutinum' and md == '01-06' and ant is not None and P[ant].startswith('Ant. Affért'): at(k, 'Antiphonam inchoat qui facit Officium.', 'He who does the Office begins the antiphon.', '1369b', 'cf')
                if gps: at(k, 'Qui ad Glória Patri primi psalmi non adfuerit, veniam facit.', 'He who was not there at the Glória Patri of the first psalm makes the venia, stretched on the ground on his right side.', '797', 'cf')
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
            j = first(r'(?i)^Ant\. O (?:Sapi|Ad[oó]n|Radix|Clavis|Oriens|Rex|Emm)')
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
            if tri and re.match(r'^Lectio (?:j|iv|vij)$', head): at(top, 'Ad lectiones sedent.', 'All sit for the lessons.', '665c')              # "Ad Lectiones autem sedeant omnes" (p. 189, the third part of n. 665); no Jube domne these days, on which the line of the other days hangs
            if head == 'Lectio j' and not lesson:
                k = j if j is not None else top; pasch = 0 <= f <= 55
                if tri: at(k, 'Lamentationem primam cantat qui facit Officium, qui et ultimam lectionem legit; secundam et tertiam digniores.', 'He who does the Office sings the first Lamentation, and reads the last lesson also; the worthier sing the second and the third.', '1430', 'cf')
                elif md == '11-01': at(k, 'Primam lectionem et ultimam legit qui facit Officium; ceteras Fratres a majoribus ad minores.', 'He who does the Office reads the first lesson and the last; the friars read the others, from the seniors to the juniors.', '867b', 'cf')
                elif three and pasch and (g is not None or d.weekday() in (2, 5, 6) or solemn(title, rite)): at(k, 'Lectiones leguntur ut in III. Nocturno alterius temporis: prima a Diacono, ultima ab eo qui facit Officium, vel ab Hebdomadario.', 'The lessons are read as in the third nocturn at other times: the first by a deacon, the last by the one who does the Office, or the Hebdomadarian.', '869', 'cf')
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
            if j is not None: at(j, 'Allelúia cum Versu a toto choro cantatur, Cantore hebdomadæ incipiente.', 'The whole choir sings Alleluia with its verse, the cantor of the week beginning.', '1558', 'cf')
        # the versicle after the hymn, in the nocturns, and "post ℟℟. Horarum" (n. 664, p. 188)
        chapter = chapter or head.startswith(('Capitulum', 'Responsori')); ok = hour in ('Matutinum', 'Laudes', 'Vespera', 'Completorium') or chapter
        if not vers and ok and not head.startswith(('Incipit', 'Versus', 'Ante', 'Memoria', 'Confiteor', 'Lectio', 'Oratio', 'Preces', 'Conclusio', 'Evang', 'Genea')) and not (resp and not endr):
            after = first(r'^Amen\.?$') if first(r'^Hymnus$') is not None or head == 'Hymnus' else endr
            if after is None and head.startswith('Capitulum') and hour in LITTLE: after = first(r'^℟\. Deo grátias')           # Passiontide: ℟. Jesu Christe is left out at Prime, and the versicle stands under the chapter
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
        if not collect and (gp or souls) and (head == 'Oratio' or first(r'^Orémus\.?$') is not None) and not head.startswith(('Memoria', 'Salve', 'Ad Pretiosa', 'Commemoratio', 'Preces')):
            j = first(r'^℣\. (?:Dóminus vobíscum|Dómine,? exáudi)'); j = j if j is not None else first(r'^Orémus'); j = j if j is not None or not souls else first(r'^Fidélium Deus')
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
            if d.day <= 7:
                at(len(L), 'Prima Dominica mensis: post Vesperas fit processio sanctissimi Rosarii.', 'First Sunday of the month: after Vespers the procession of the most holy Rosary is made.', '1731', 'cf')
                at(len(L), 'Cantor incipit hymnum Ave maris stella; ad primam stropham genua flectunt.', 'The cantor begins the hymn Ave maris stella; at the first strophe all kneel.', '1732', 'cf')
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
        if hour == 'Completorium' and rite == '1909' and head.startswith('Litaniæ beat'):                          # the Litany of Our Lady on Saturday (nn. 1764, 772, pp. 522-523, 220)
            at(top, 'Litaniis inceptis, omnes Fratres processionaliter conveniunt ad Altare B. V. SS. Rosarii, ibique flexis genibus prosequuntur Litanias.', 'When the Litany has been begun, all the friars come in procession to the altar of the Blessed Virgin of the most holy Rosary, and there on their knees go on with the Litany.', '1764', 'cf')
            at(top, 'Genuflexi usque ad Orationem post Invioláta. inclusive.', 'All kneel, as far as the prayer after the Inviolata inclusive.', '772')
        if hour == 'Completorium' and rite == '1909' and head.startswith('Litaniæ Sanct'):                               # the Litany after Compline (pp. 192-193); in the Office of 1924 it is no longer said (§ XXXIX.2)
            at(top, 'Prostrati usque ad ultimam orationem inclusive.' if pr else 'Genuflexi usque ad ultimam orationem inclusive.', 'All prostrate, to the last prayer inclusive.' if pr else 'All kneel, to the last prayer inclusive.', '675')
            at(top, 'Caput discooperiunt usque ad Sancta María, et ab Agnus Dei usque ad finem.', 'They uncover the head until Sancta María, and from Agnus Dei to the end.', '678')
        if mart and rite == '1909':                                       # the solemn lessons of the Martyrology of 1890; those of 1925: martyr54.py. The two rubrics of the book stand in the text
            j = first(r'^Prosternant se fratres')
            if j is not None:                                             # n. 1347, p. 395
                at(top, 'Ad signum Prælati surgunt; Cantor lectionem cantat.', 'At a sign from the Prelate all rise; the cantor sings the lesson.', '1347'); at(j + 1, 'Sedent, dum Cantor lectionem prosequitur.', 'All sit while the cantor continues the lesson.', '1347')
            j = next((k for k in range(len(P)) if ANN.match(P[k])), None)
            if j is not None: at(j, 'Pronuntiata Annuntiatióne beátæ Maríæ, omnes veniam faciunt, donec Prior signum fecerit.', 'When the Annunciation of blessed Mary has been pronounced, all make the venia, stretched on the ground on the right side, until the Prior gives the sign.', '792')                 # pp. 224-225; whatever day it is pronounced (n. 1633b, p. 481)
            j = first(r'^Hac die,? quam fecit')
            if j is not None: at(j, 'Stant detecto capite.', 'All stand with heads uncovered.', '1546'); at(j + 1, 'Sedent.', 'All sit.', '1546')                # p. 453
        # the Pretiosa; in the three days before Easter it stands in several cells without its title (1954), or with its Gospel in the same cell (1909); "more solito dicatur, sine Gloria Patri" (n. 1435c, p. 420)
        j = first(r'^℣\. Pretiósa')
        if hour == 'Prima' and (head == 'Ad Pretiosa' or not h and j is not None): pret = True; at(top if h else j, 'Stant detecto capite.', 'All stand with heads uncovered.', '743')
        if head.startswith(('Lectio', 'Evangelium', 'Commemoratio')): pret = False
        if pret:
            j = first(r'Sancta María et omnes Sancti')
            if j is not None: at(j, 'Inclinant usque ad genua.', 'All bow to the knees.', '758')
            j = first(r'^Glória Patri')
            if j is not None: at(j, 'Ad Glória Patri inclinant usque ad genua.', 'At Glória Patri all bow to the knees.', '757')            # "Ad omnia Gloria Patri (excepto primo in inchoatione Horarum) ... in Pretiosa" (p. 215)
            j = first(PATER); j = j if j is not None else first(r'Kyrie eléison\. Pater noster')
            if j is not None: at(j, 'Profunde inclinant; ad Et ne nos surgunt.', 'All bow profoundly; at Et ne nos they rise.', '764')
            j = first(r'^Evangelium\. ')
            if j is not None: at(j, 'Ad Evangelium stant, detecto capite.', 'At the Gospel they stand, heads uncovered.', '665c')
        if hour == 'Prima' and (head.startswith(('Lectio', 'Evangelium')) or first(r'^Lectio de Regula$') is not None):
            j = first(r'^(?:℣\. )?Jube'); g = first(r'^(?:Secúndum|L[ée]ctio sancti|In illo témpore)'); b = first(r'^Benedictio\. |^Reguláribus disciplínis'); rule = first(r'^(?:Benedictio\. )?Reguláribus disciplínis') is not None
            if g is not None and not rule: at(j if j is not None else top, 'Ad benedictionem inclinant usque ad genua; ad Evangelium stant, detecto capite.' if b is not None else 'Ad Evangelium stant, detecto capite.', 'At the blessing all bow to the knees; at the Gospel they stand, heads uncovered.' if b is not None else 'At the Gospel they stand, heads uncovered.', '665c')
            else:                                                         # the Rule or the Constitutions: "in omnibus Benedictionibus ante Lectiones, sive in Choro, sive in Capitulo" (n. 758, p. 215); sitting, the head covered (n. 743, p. 211, "nisi dum legitur de Constitutionibus ... et dum ibidem sedent")
                if j is not None and b is not None: at(j, 'Ad benedictionem inclinant usque ad genua.', 'At the blessing all bow to the knees.', '758')
                k = first(r'^Séquitur in Régula'); k = k if k is not None else (first(r'^℟\. Amen', b) + 1 if b is not None and first(r'^℟\. Amen', b) is not None else top)
                at(k, 'Ad lectionem sedent, cooperto capite.', 'At the lesson all sit, heads covered.', '743')
        if hour == 'Prima' and head.startswith('Commemoratio') and md == '12-24':                                  # pp. 395-396
            j = first(r'^Psalmus 116\b'); add.setdefault(j if j is not None else len(L), [])[0:0] = [N('Fit sermo, consedentibus Fratribus.', 'There is a sermon, the friars sitting.', '1348', 'cf'),
                N('Deinde Prælatus Fratres breviter invitat, dat absolutionem generalem, et ipse incipit psalmum Laudáte Dóminum.', 'Then the Prelate briefly addresses the friars, gives the general absolution, and himself begins the psalm Laudáte Dóminum.', '1349', 'cf')]
        for k in range(len(L) + 1):
            M += add.get(k, [])
            if k < len(L): M.append(L[k])
        out.append(M)
    if souls and psalm_(out) is not None: open_(hour, out, psalm_(out), shown(out), False, '1686')
    return tri_(hour, out, rite, f) if tri else out
ANN = re.compile(r'^Annuntiátio (?:beat[íi]ssimæ|beátæ|B\.).{0,40}Mar[íi]æ')          # "Annuntiátio beatíssimæ Vírginis Genitrícis Dei Maríæ", in both Martyrologies (1890, 1925), 25 March
def memo_ok(P): return any(x.startswith('℣. Ora pro nobis sancta Dei') for x in P)
def open_(hour, cells, c, says, prost, n):
    """an Hour begun without Deus in adjutórium: the Pater noster, and the sign of the cross "versis vultibus ad Altare" (n. 1427, p. 417; nn. 1479-1480, p. 432; n. 1686, p. 499)"""
    k = next((k for k, (a, _) in enumerate(cells[c]) if re.match(r'^(?:Ant\.|Psalmus|Canticum) ', plain(a)) or OWN.match(a)), 0); sg = says(r'signaverint|signet|signent')
    if not prost: cells[c].insert(k, N('Ad Pater noster omnes profunde inclinant, detecto capite' + ('.' if sg else '; deinde surgunt, et versi ad altare signant se signo crucis.'), 'At the Our Father all bow profoundly, heads uncovered' + ('.' if sg else '; then they rise and, facing the altar, sign themselves with the cross.'), '764' if sg else n))
    elif not says(r'prostrati super formas|prosternant se Fratres'): cells[c].insert(k, N('Ad Pater noster prosternunt se super formas; deinde surgunt, et versi ad altare signant se signo crucis.', 'At the Our Father all prostrate on the forms; then they rise and, facing the altar, sign themselves with the cross.', n))
def shown(cells):
    show = [plain(a) for L in cells for a, _ in L if '<n>' in a and not OWN.match(a) and not re.match(r'^⟦\w*f\w*⟧', a)]
    return lambda rx: any(re.search(rx, x) for x in show)
def psalm_(cells): return next((c for c, L in enumerate(cells) if any(re.match(r'^(?:Psalmus|Canticum) ', plain(a)) for a, _ in L)), None)
def tri_(hour, cells, rite, f):
    """the Hours of the three days before Easter (nn. 1427-1435, 1479-1481, 1519). The Breviary's own rubrics tell most of it; in the 1909 Office they stand only with
    Full rubrics, so the bearing is said here too, wherever no rubric shown to all says it (when the builder shows them, these lines go away of themselves)"""
    if f == -1 and hour in ('Vespera', 'Completorium'): return cells
    says = shown(cells); ins = lambda c, k, *x: cells[c].insert(k, N(*x)); psc = psalm_(cells)
    p50 = next((c for c, L in enumerate(cells) if c > (psc or 0) and any(re.match(r'^Psalmus 50\b', plain(a)) for a, _ in L) and any('Christus factus est' in plain(a) or re.match(r'^(?:Canticum: )', plain(a)) for M in cells[:c] for a, _ in M)), None)
    ora = next((c for c, L in enumerate(cells) if any(plain(a).startswith('Réspice') for a, _ in L)), None)
    if hour in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium') and f == -3 and ora is not None:            # "ad quam Fratres inclinent" (n. 1435, p. 419); no prostration this day after Lauds (n. 786)
        k = next(k for k, (a, _) in enumerate(cells[ora]) if plain(a).startswith('Réspice')); ins(ora, k, 'Ad orationem Fratres inclinant.', 'At the prayer the friars bow.', '1435')
    # the Prelate gives two signs (n. 1433, p. 419): at the first they begin Miserére, still prostrate; at the second, after the last Pater noster, "surgant omnes"
    if p50 is not None and (hour == 'Laudes' or f != -3) and not says(r'pros?tern(?:ant|unt) se'):
        k = 1 if cells[p50] and '<h>' in cells[p50][0][0] else 0
        if hour == 'Laudes': ins(p50, k, 'Finito versu Mortem autem crucis, prosternunt se super formas ad Pater noster, et sic manent ad psalmum Miserére et orationem; dicto ultimo Pater noster, facto signo a Prælato surgunt.', 'When the verse Mortem autem crucis is finished, all prostrate on the forms for the Our Father, and remain so for the psalm Miserére and the prayer; when the last Our Father has been said, at the sign of the Prelate they rise.', '1433')
        else: ins(p50, k, 'Finita antiphona, prosternunt se super formas ad Pater noster, et sic manent ad psalmum Miserére et orationem; dicto ultimo Pater noster, facto signo a Prælato surgunt.', 'When the antiphon is finished, all prostrate on the forms for the Our Father, and remain so for the psalm Miserére and the prayer; when the last Our Father has been said, at the sign of the Prelate they rise.', '1480')
    if hour == 'Laudes' and not says(r'versi ad [Aa]ltare'):
        c = next((c for c, L in enumerate(cells) if L and plain(L[0][0]) == 'Canticum: Benedictus'), None)
        if c is not None: ins(c, len(cells[c]), 'Dum cantantur Kýrie et versus, stant versi ad altare.', 'While the Kýrie and the verses are sung, all stand facing the altar.', '1432')
    if psc is not None and (hour not in ('Laudes', 'Vespera') or hour == 'Vespera' and f == -2): open_(hour, cells, psc, says, f in (-2, -1), {-3: '1427'}.get(f, '1479' if hour == 'Matutinum' else '1480'))
    return cells
def dead_(date, hour, cells, rite):
    """All Souls (2 Nov.) and the Vespers of the Dead after Vespers of All Saints: the Cæremoniale's own rules for this Office (nn. 1685-1686,
    1976-1978; Joseph, 17 Dec 2026). "No prostrations are made" on this day (n. 1685), so the bows are those of the time of bows"""
    if date[5:] == '11-02' and hour in ('Matutinum', 'Laudes', 'Vespera'): a0 = 0
    elif date[5:] == '11-01' and hour == 'Vespera': a0 = next((c for c, L in enumerate(cells) if L and plain(L[0][0]) == 'Vesperæ Defunctorum'), None)
    else: return cells
    if a0 is None or not any(re.match(r'(?:℣\. )?Réquiem ætérnam dona', plain(a)) for L in cells[a0:] for a, _ in L): return cells
    out = cells[:a0]; psalms = lesson = False; after = False; resp = False
    for L_ in cells[a0:]:
        L = [x for x in L_ if not re.search(r'⟨(?:640|659|661|664|766|784|867b?)⟩', x[0])]; P = [plain(a) for a, _ in L]; add = {}; h = re.match(r'^<h>([^<]*)</h>', L[0][0]) if L else None; head = h.group(1) if h else ''
        at = lambda k, *x: add.setdefault(k, []).append(N(*x)); first = lambda rx, s_=0: next((k for k in range(s_, len(P)) if re.search(rx, P[k])), None); top = 1 if h else 0
        if hour == 'Matutinum' and first(r'^(?:AD MATUTINUM\. )?Non dicatur Dómine') is not None: at(len(L), 'Dicto Pater noster et Credo, signant se signo crucis, versi ad altare.', 'When the Our Father and the Creed have been said, all sign themselves with the cross, facing the altar.', '1686')
        a, ps = first(r'^Ant\. '), first(r'^(?:Psalmus|Canticum) ')
        if not psalms and (a is not None or ps is not None) and not head.startswith('Canticum'):          # (in the 1909 Office the antiphon and its psalm stand in two cells)
            psalms = True; a = min(x for x in (a, ps) if x is not None)
            at(a, 'Hora incipit in parte dextra chori.', 'The Hour is begun on the right side of the choir.', '640', 'cf')          # "in die Animarum" (p. 180)
            if hour == 'Matutinum': at(a, 'Ad omnes psalmos et antiphonas sedent; surgunt dum tertia antiphona cujusque Nocturni dicitur.', 'All sit for all the psalms and antiphons; they rise while the third antiphon of each nocturn is said.', '1978')
            elif hour == 'Laudes': at(a, 'Ad psalmos et antiphonas sedent usque ad psalmum Laudáte Dóminum, ad quem stant.', 'All sit for the psalms and antiphons until the psalm Laudáte Dóminum, at which they stand.', '1978')
            else: at(a, 'Ad antiphonas et psalmos sedent; post ultimum psalmum, ad Réquiem ætérnam, surgunt, et stant chorus contra chorum.', 'All sit for the antiphons and psalms; after the last psalm, at Réquiem ætérnam, they rise and stand, choir facing choir.', '1977')
            at(a, 'Antiphonas inchoant Fratres utriusque chori a Cantoribus designati, incipiendo a senioribus; primum psalmum inchoat Cantor.', 'The friars of both choirs named by the cantors begin the antiphons, beginning with the seniors; the cantor begins the first psalm.', '1685', 'cf')
        v = first(r'^℣\. ')
        pn = len(P) > 2 and P[2].startswith('Pater noster')          # (since 23 Dec 2026 the Pater noster may stand written out in the same piece)
        if hour == 'Matutinum' and not head and v == 0 and (len(P) == 2 or pn) and not P[0].startswith('℣. Et ne'):
            at(0, 'Versiculum dicunt duo.', 'Two say the versicle.', '1686', 'cf')
            if not pn and not any(re.match(r'^<n>Pater noster', x) for c in range(cells.index(L_) + 1, min(cells.index(L_) + 3, len(cells))) for x, _ in cells[c]):          # 1909: the Pater noster stands only in a rubric of the Full rubrics
                at(len(L), 'Ad Pater noster omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'At the Our Father all bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
        k = first(r'^Pater noster\.?$')
        if hour == 'Matutinum' and k is not None: at(k, 'Omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'All bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
        if hour == 'Matutinum' and re.match(r'^Lectio (?:iv|vij)$', head): at(top, 'Ad lectiones sedent.', 'All sit for the lessons.', '1978b')          # p. 602: after Et ne nos "incipiatur Lectio absque titulo, et Fratres sedeant"
        if head.startswith('Lectio') and not lesson:
            lesson = True; at(top, 'Ad lectiones sedent; Lector incipit absque Jube domne et absque titulo, in medio chori.', 'All sit for the lessons; the reader begins without Jube domne and without a title, in the middle of the choir.', '1978b')
            at(top, 'Lectiones legunt qui per hebdomadam ad eas notati sunt, nisi Cantor aliter ordinaverit.', 'Those who are named for them that week read the lessons, unless the cantor has ordered otherwise.', '1978c', 'cf')
            at(top, 'Lector, finita lectione, profunde inclinat.', 'When he has finished the lesson the reader bows profoundly.', '766', 'cf')
        # "Singula Responsoria cantentur a duobus, etiam nonum Responsorium cum quinque Versibus. Finito ultimo Versu reincipiatur a Cantoribus ℟. Libera" (n. 1686b, p. 499)
        if head.startswith('Responsorium') and not resp: resp = True; at(top, 'Singula responsoria duo cantant, etiam nonum; cujus finito ultimo versu, Cantores reincipiunt ℟. Líbera.', 'Two sing each responsory, the ninth also; when its last verse is finished, the cantors begin ℟. Líbera again.', '1686b', 'cf')
        k = first(r'^℣\. Creátor ómnium')
        if k is not None: at(k, 'Surgunt ad ℣. Creátor, et stant usque ad finem responsorii; ad mentionem pretiosi Sanguinis caput detegunt et inclinant.', 'All rise at ℣. Creátor and stand to the end of the responsory; where the precious Blood is named they uncover and bow the head.', '1978d')
        if head.startswith('Canticum: '): at(a if a is not None else top, 'Antiphonam inchoat Prior, Cantore eam deferente.', 'The Prior begins the antiphon, which the cantor brings him.', '1685', 'cf')
        k = first(r'^Finita post Canticum Antiphona')
        if k is not None: after = True; at(k + 1, 'Omnes profunde inclinant ad Pater noster; deinde Cantor inchoat psalmum, quem Fratres stantes legunt.', 'All bow profoundly for the Our Father; then the cantor begins the psalm, which the friars say standing.', '1977b')
        k = first(r'^℣\. A porta ínferi')
        if after and k is not None: at(k, 'Versiculum, Dóminus vobíscum et Orationem dicit Prior alta voce, in stallo suo.', 'The Prior says the versicle, Dóminus vobíscum and the prayer aloud, in his stall.', '1685', 'cf')
        k = first(r'^Fidélium Deus')
        if k is not None and hour in ('Laudes', 'Vespera'):               # n. 1685, "eodem modo quo in Vesperis Oratio dici solet"; the bow, n. 765
            k = k - 1 if k and P[k - 1].startswith('Orémus') else k; at(k, 'Ad orationem profunde inclinant, detecto capite, usque ad Qui vivis.', 'At the prayer all bow profoundly, heads uncovered, until Qui vivis.', '765')
        k = first(r'^(?:℣\. )?Requiéscant in pace')
        if k is not None: at(k, 'Requiéscant dicit qui Orationem dixit, eadem voce.', 'He who said the prayer says Requiéscant, in the same voice.', '1685', 'cf')
        M = []
        for q in range(len(L) + 1):
            M += add.get(q, [])
            if q < len(L): M.append(L[q])
        out.append(M)
    return out
# the Office of the Dead on the four Anniversaries, 1954 (25 Dec 2026; the Office of 1909 has the same directions from its builder, tools/b09/lay/5_dead.py): Cæremoniale nn. 640, 652, 654, 655,
# 665, 1976-1978 ("in quatuor vero Anniversariis Ordinis tertium et sextum et nonum Responsorium a duobus"). (the line it stands at, before or after it, which time the line comes, the directions)
N_ = lambda q, la, en, n: ('⟦%s⟧<n>%s ⟨%s⟩</n>' % (q, la, n), '⟦%s⟧<n>%s ⟨%s⟩</n>' % (q, en, n))
SIDE_ = N_('cf', 'Hora incipit in ea parte chori in qua pendet tabella.', 'The Hour is begun on the side of the choir where the choir table hangs.', '640')
ANT_ = N_('cf', 'Primam antiphonam inchoat, si Officium cantatur, qui ℟℟. Horarum dicit; primum psalmum Cantor hebdomadæ; ceteras antiphonas Fratres in utroque choro secundum ordinem.',
          'If the Office is sung, he who says the responsories of the Hours begins the first antiphon; the cantor of the week the first psalm; the friars in each choir the other antiphons, in order.', '1976')
CANT_ = [N_('c', 'Stant omnes detecto capite, quod deinceps non cooperiunt usque ad finem Horæ.', 'All stand with heads uncovered, and do not cover them again until the end of the Hour.', '655'),
         N_('cf', 'Canticum inchoant in Duplicibus et supra duo Cantores, alias unus; et dicitur alternatim.', 'On Duplex feasts and above two cantors begin the canticle, otherwise one; and it is said alternately.', '654')]
PN_ = N_('c', 'Ad Pater noster omnes profunde inclinant, detecto capite; ad Et ne nos surgunt.', 'At the Our Father all bow profoundly, heads uncovered; at Et ne nos they rise.', '665')
SIT_ = N_('c', 'Ad lectiones sedent.', 'All sit for the lessons.', '1978b')
PRAY_ = [N_('c', 'Omnes profunde inclinant ad Pater noster; deinde Cantor inchoat psalmum, quem Fratres stantes legunt.', 'All bow profoundly for the Our Father; then the cantor begins the psalm, which the friars say standing.', '1977b')]
HEB_ = [N_('cf', 'Versiculum, Dóminus vobíscum et Orationes dicit Hebdomadarius, erectus et conversus ad altare, alta voce.', 'The Hebdomadarian, upright and turned to the altar, says the versicle, Dóminus vobíscum and the prayers aloud.', '1977b')]
DEAD54 = [('Ant. Placébo Dómino', 'before', 1, [SIDE_, ANT_, N_('c', 'Ad antiphonas et psalmos sedent; post ultimum psalmum, ad Réquiem ætérnam, surgunt, et stant chorus contra chorum.',
                                                           'All sit for the antiphons and psalms; after the last psalm, at Réquiem ætérnam, they rise and stand, choir facing choir.', '1977')]),
          ('Canticum B. Mariæ V.', 'before', 1, CANT_), ('Finita post Canticum Antiphona', 'after', 1, PRAY_), ('℣. A porta ínferi.', 'before', 1, HEB_),
          ('Ant. Dírige Dómine Deus meus', 'before', 1, [SIDE_, ANT_, N_('c', 'Ad omnes psalmos et antiphonas sedent; surgunt dum tertia antiphona cujusque Nocturni dicitur.',
                                                                          'All sit for all the psalms and antiphons; they rise while the third antiphon of each nocturn is said.', '1978')]),
          ('Pater noster.', 'before', 1, [PN_]), ('Pater noster.', 'before', 2, [PN_]), ('Pater noster.', 'before', 3, [PN_]),
          ('Lectio j', 'after', 1, [N_('cf', 'Lectiones legunt qui per hebdomadam ad eas notati sunt, nisi Cantor aliter ordinaverit.', 'Those who are named for them that week read the lessons, unless the cantor has ordered otherwise.', '1978c'),
                                    N_('c', 'Ad lectiones sedent; Lector incipit absque Jube domne et absque titulo, in medio chori.', 'All sit for the lessons; the reader begins without Jube domne and without a title, in the middle of the choir.', '1978b')]),
          ('Responsorium j', 'after', 1, [N_('cf', 'Tertium, sextum et nonum responsorium duo cantant, cetera unus.', 'Two sing the third, sixth and ninth responsories, one the others.', '1978c')]),
          ('Lectio iv', 'after', 1, [SIT_]), ('Lectio vij', 'after', 1, [SIT_]),
          ('Responsorium ix', 'after', 1, [N_('cf', 'Dicto ultimo versu, Cantor reincipit ℟. Líbera.', 'When the last verse has been said, the cantor begins ℟. Líbera again.', '1978d')]),
          ('℣. Creátor ómnium rerum', 'before', 1, [N_('c', 'Surgunt ad ℣. Creátor, et stant usque ad finem responsorii; ad mentionem pretiosi Sanguinis caput detegunt et inclinant.',
                                                      'All rise at ℣. Creátor and stand to the end of the responsory; where the precious Blood is named they uncover and bow the head.', '1978d')]),
          ('Ant. Exsultábunt Dómino ossa', 'before', 1, [SIDE_, ANT_, N_('c', 'Ad psalmos et antiphonas sedent usque ad psalmum Laudáte Dóminum, ad quem stant.',
                                                                          'All sit for the psalms and antiphons until the psalm Laudáte Dóminum, at which they stand.', '1978')]),
          ('Psalmus 150', 'after', 1, [N_('c', 'Ad hunc psalmum stant omnes.', 'At this psalm all stand.', '652')]),
          ('Canticum Zachariæ.', 'before', 1, CANT_), ('Finita post Canticum Antiphona', 'after', 2, PRAY_), ('℣. A porta ínferi.', 'before', 3, HEB_)]
def dead54(rows, B, b2, K, k2, date):
    seen = collections.Counter(); done = set(); out = []
    for r in rows:
        A, E = B[r[0]].split('\n'), B[r[1] if len(r) > 1 and r[1] else r[0]].split('\n')
        if len(A) != len(E): raise SystemExit('dead54: %s: the lines do not agree: %s' % (date, A[0]))
        L = [(x, y) for x, y in zip(A, E) if not re.search(r'⟨[0-9a-z]+⟩</n>$', x)]; M = []
        for x, y in L:
            t = plain(x); bef = []; aft = []
            for i, (w, where, n, notes) in enumerate(DEAD54):
                hit = t == w if w in ('Pater noster.', 'Lectio j', 'Lectio iv', 'Lectio vij', 'Responsorium j', 'Responsorium ix') else t.startswith(w)
                if not hit: continue
                k = seen[w] + 1
                if k == n: (bef if where == 'before' else aft).extend(notes); done.add(i)
            for w in {q[0] for q in DEAD54}:
                if (t == w if w in ('Pater noster.', 'Lectio j', 'Lectio iv', 'Lectio vij', 'Responsorium j', 'Responsorium ix') else t.startswith(w)): seen[w] += 1
            M += bef + [(x, y)] + aft
        la, en = '\n'.join(x for x, _ in M), '\n'.join(y for _, y in M); i = hid(la); j = hid('en' + en) if en != la else i; b2[i], b2[j] = la, en; out.append([i, j])
        if r[0] in K: k2[i] = K[r[0]]
    if len(done) != len(DEAD54): raise SystemExit('dead54: %s: no place for %s' % (date, [DEAD54[i][:3] for i in range(len(DEAD54)) if i not in done]))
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
            if hour == 'Defunctorum':          # the Office of the Dead on the Anniversaries: its own rubrics (pp. 146*-164*); the general notes of the choir (n. 661) are against n. 1978 there
                if rite == '1954': d['h'][hour] = dead54(rows, B, b2, d.get('k') or {}, k2, date); continue
                for r in rows:
                    for i in r:
                        if i in B: b2[i] = B[i]
                        elif i in C: new[i] = C[i]          # (1909: what an earlier step has put into common.json; it was lost here, the English of the prayers and of Lesson iv, 23 Dec 2026)
                        if i in (d.get('k') or {}): k2[i] = d['k'][i]
                continue
            own = [r for r in rows if (B.get(r[0]) or '').startswith('<h>In privata recitatione')]; rows = [r for r in rows if r not in own]      # matend54.py: for one alone, no bearing of the choir
            cells = []; text = lambda h_: '\n'.join(B.get(r_[0], C.get(r_[0], '')) for r_ in d0h.get(h_, []))
            for r in rows:
                a = B.get(r[0], C.get(r[0], '')); e = B.get(r[1], C.get(r[1], '')) if len(r) > 1 and r[1] else a
                A, E_ = a.split('\n'), e.split('\n')
                if len(A) != len(E_): E_ = (E_ + [''] * len(A))[:len(A)]
                cells.append(list(zip(A, E_)))
            if rite == '1909': cells = book09(date, hour, cells)
            X = dead_(date, hour, day_(date, hour, cells, prostrate(date, hour, d, nx and nx[1], text, rite), rite, (d.get('t') or [''])[0]), rite); rr = []
            for r, L in zip(rows + [None] * len(X), X) if len(rows) == len(X) else ((None, L) for L in X):
                la, en = '\n'.join(x for x, _ in L), '\n'.join(y for _, y in L); i = hid(la); j = hid('en' + en) if en != la else i; T = new if rite == '1909' else b2
                T[i], T[j] = la, en; rr.append([i, j]); lines += sum('⟨' in x for x, _ in L)
                if r and (d.get('k') or {}).get(r[0]): k2[i] = d['k'][r[0]]
            for r in own:
                for i in r: b2[i] = B[i]
            d['h'][hour] = rr + own
        if rite == '1954': d['b'], d['k'] = b2, k2
        n += 1; changed += json.dumps(d, ensure_ascii=False, sort_keys=True) != before
        if not check: json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909' and not check: json.dump(new, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('posture %s: %d days, %d lines of bearing, %d days changed' % (rite, n, lines, changed))
if __name__ == '__main__': main()
