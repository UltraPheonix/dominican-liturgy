# The finishing pass of the 1909 Office (Joseph, 17 Dec 2026), beside tools/office/b24/finish24.py: the same order, the same
# wording of the options, and nothing abbreviated, in Latin and in English.
#   python3 tools/b09/finish09.py [--check] [-v]        (after tools/b09/build.py and psalter09.py; a second run changes nothing)
# What is written in full, and where the Breviarium of 1909 prints it: the endings of the prayers, "Modus terminandi Orationes"
# (vol. 1, pdf 71; vol. 2, pdf 67: the first, the last or the only prayer has the long ending, one between them the short); the
# repetitions of the responsories from the words of the responsory itself. The verses of a strophe stand together (<br>). The
# English of a line that has none is the English of the same Latin line in the 1954 Office.
import collections, difflib, glob, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path[:0] = [os.path.join(R, 'tools', 'office', 'b24'), os.path.dirname(os.path.abspath(__file__))]
import finish24 as F
from psalter09 import house
PREP, plain, hid = F.PREP, F.plain, F.hid
# The cue of a repetition, for this Office only (finish24.from_cue finds it, also with a letter apart): every word must be the
# cue's own word. The end of a verse, "Víndica Dómine sánguinem nostrum.", is no cue of "Víndica Dómine sánguinem Sanctórum
# tuórum" (SS. Innocents, ℟. vij: vol. 1 p. 768, pdf 854; 4 January, ℟. j: p. 803, pdf 889)
from_cue24 = F.from_cue
def from_cue(resp, cue):
    r = from_cue24(resp, cue)
    if not r: return r
    c, w = F.words(cue.replace('...', '')), F.words(r[0]); w = w[:len(c)]
    if w == c or (len(w) == len(c) and w[:-1] == c[:-1] and w[-1].startswith(c[-1])): return r
    return r if len(w) == len(c) and all(difflib.SequenceMatcher(None, x, y).ratio() > .8 for x, y in zip(w, c)) else None
F.from_cue = from_cue
F.GLORIA = (F.GLORIA[0].replace('Spirítui Sancto', 'Spirítui sancto'), F.GLORIA[1])      # a small s in the Breviary of 1909 (vol. 1 pp. 1, 2, 17, 148)
# words after a large initial: the book prints them in capitals, without accents
CAPS = {'Confiteor': 'Confíteor', 'Misereatur': 'Misereátur', 'Concede': 'Concéde', 'Protege': 'Prótege', 'Ecclesiæ': 'Ecclésiæ', 'Dirigere': 'Dirígere', 'Visita': 'Vísita', 'Oremus': 'Orémus', 'Alleluia': 'Allelúia', 'Gloria': 'Glória', 'Actiones': 'Actiónes', 'Domine': 'Dómine', 'Venite': 'Veníte'}
def decap(l):
    def f(m):
        w = m.group(1) + m.group(2); return CAPS.get(w, w)
    return re.sub(r'<[ch]>([A-ZÆŒÁÉÍÓÚ])</[ch]>(\w*)', f, l)
KEEP = re.compile(r'^(?:Hic genuflect|Hic n(?:on|unquam) dicitur Glória|Ad hunc Vers|Sequens versus|Pater noster,? (?:et Credo in Deum,? )?secreto|Orémus|Oratio absque|De S\. P\. N\.|Credo in Deum, secreto)|præparatione|^Dies infra|^Preces feriales|^Commemorátio|^Officium|^Prædicto modo dicantur Laudes|^Non dicatur Capitulum, neque|^Repetita post Canticum|^Subjungat Diaconus|^Et sic terminentur simul|^hic altiori voce|^Prosternant se fratres|^(?:Alii d|D)uo Fratres (?:ante gradus Altaris|in medio Chori):$|^Fratres ante gradus, alta voce:$|^Chorus:$')     # the last seven: what the choir does on Christmas Eve and in Christmas night, shown to the choir also without the full rubrics
SHORT = {                                                           # the ordinary rubrics in the short words of both Offices
    'Secreto dicatur Pater noster.': 'Pater noster, secreto.', 'Pater noster. secreto.': 'Pater noster, secreto.', 'Pater noster secreto.': 'Pater noster, secreto.', 'Pater noster...': 'Pater noster, secreto.',
    'Secreto Pater noster et Credo in Deum.': 'Pater noster, et Credo in Deum, secreto.', 'Pater noster et Credo in Deum secreto.': 'Pater noster, et Credo in Deum, secreto.',
    'Credo in Deum...': 'Credo in Deum, secreto; deinde alte:', 'Chorus autem dicat:': 'Chorus:', 'Postea Chorus replicet:': 'Chorus:', 'Quo finito, Prælatus dicat Absolutionem:': 'Prælatus:', 'Respondeat Prælatus:': 'Prælatus:'}
REV = re.compile(r'<n>\((?:Fit reverentia(?:, secundum consuetudinem)?|genuflectitur|Sequens versus dicitur flexis genibus)\)</n> ?')    # Divinum Officium's notes, not the book's
def cell(L, hour, warn):
    """the lines of one piece (Latin, English) → finished; the prayers' endings come after, when the Hour is known"""
    out = []
    L = [y for a, e in L for y in ([(a[:a.index(' R. Deo')], e), (F.R + 'Deo grátias.', '')] if a.endswith(' R. Deo grátias.') else [(a, e)])]
    for a, e in L:
        fl = re.match(r'^(⟦\w*⟧)?', a).group(0); b = a[len(fl):]; fe = re.match(r'^(⟦\w*⟧)?', e).group(0); g = e[len(fe):]
        same = plain(b) == plain(g)
        if '(Fit reverentia' in b or '(genuflect' in b or '(Sequens versus' in b:
            if 'Sequens versus' in b: out.append((F.n_('Hic genuflectitur usque ad Ætérna fac.'), F.n_('Here all kneel, until Make them to be numbered.')))
            b = REV.sub('', b); g = re.sub(r'<n>\([^)]*\)</n> ?', '', g)
        b = house(decap(b)); g = re.sub(r'<([ch])>([A-Z])</\1>', r'\2', g)
        if re.match(r'^Iam ', b): b = 'J' + b[1:]
        if same: g = ''                                            # the Latin again is no English
        if re.match(r'^<r>℣\.</r> ?(Glória Patri|Sicut)[^*]* \* ', b) or re.match(r'^<r>℟\.</r> ?Sicut erat[^*]* \* ', b) or re.match(r'^<r>℣\.</r> ?Glória Patri[^*]*\. Sicut erat', b): b = re.sub(r'^<r>[℣℟]\.</r> ?', '', b); g = re.sub(r'^<r>[℣℟]\.</r> ?', '', g)
        b = re.sub(r'(Spirítui) Sancto\b', r'\1 sancto', b)      # so the book prints it everywhere (fix/psalter_words09.json)
        m = re.match(r'^<n>(.*)</n>( Amen\.)?$', b)
        if m:
            t = m.group(1)
            if t in SHORT: b = F.n_(SHORT[t]); g = ''
            elif 'f' not in fl and not KEEP.search(t): fl = '⟦f⟧' if not fl else '⟦' + fl[1:-1] + 'f⟧'
            if t == 'Deinde Glória Patri... Sicut erat...' or t.startswith('Deinde Confíteor. et Misereátur'): continue
            if m.group(2): out.append((fl + b, fl + g)); out.append((fl + 'Amen.', fl + 'Amen.')); continue
        # at the Confíteor the first words are the Prelate's
        if fl == '⟦c⟧' and plain(b).startswith('confiteor deo') and 'vobis fratres' in plain(b): out.append((fl + F.n_('Prælatus:'), fl + F.n_('The Prelate:')))
        if b == 'Et ne nos indúcas in tentatiónem.' or b == 'Carnis resurrectiónem.': b = F.V + b
        out.append((fl + b, fl + g))
    L = out
    # what is said when no other Hour follows
    k = next((i for i, x in enumerate(L) if plain(x[0]).startswith('fidelium anime') and hour != 'Completorium' and any(plain(y[0]).startswith('ant salve regina') for y in L[i:])), None)
    if k is not None:
        n = lambda s: re.sub(r'^⟦', '⟦n', s) if s.startswith('⟦') else '⟦n⟧' + s if s.strip() else s
        i = next(j for j in range(k, len(L)) if plain(L[j][0]).startswith('ant salve regina'))
        L = L[:k] + [(n(a), n(e)) if not a.startswith('⟦f') else (a, e) for a, e in L[k:i]] + [(n(F.PN[0]), n(F.PN[1]))] + [(n(a), n(e)) if not re.match(r'^⟦c?f', a) else (a, e) for a, e in L[i:]]
    if hour == 'Completorium':
        o = []
        for a, e in L:
            if plain(a).startswith('benedictio benedictio dei omnipotentis') and 'super vos' in a:
                o += [(a.replace('⟦c⟧', '⟦cs⟧'), e.replace('⟦c⟧', '⟦cs⟧')), (a.replace('⟦c⟧', '⟦cl⟧').replace('super vos', 'super nos'), '⟦cl⟧')]; continue
            if 'Poterit deinde addi' in a: o += [('', ''), (F.n_('De S. P. N. Dominico:'), F.n_('Of our holy Father Dominic:'))]
            o.append((a, e))
        L = o
    # the responsories and the hymns
    out = []; k = 0
    while k < len(L):
        a = L[k][0]
        if re.match(r'^<r>℟\.(?:br\.)?</r>.* \* ', a):
            br = 'br.' in a[:12]; z = k + 1; nr = '\u2063' in a; L[k] = tuple(t.replace('\u2063', '') for t in L[k])      # U+2063: 'Non repetatur' (build.py, NR9)
            while z < len(L) and L[z][0].strip() and re.match(r'^<r>[℣℟]', L[z][0]): z += 1
            # the whole ℟. again on the line of its last cue ('Glória Patri. Ecce vox. ℟. Ubi est Abel.', the Sundays from Septuagesima, vol. 1 p. 335, pdf 421;
            # 'Ut enárrem. ℟. In próximo est.', p. 405, pdf 491; § XIV n. 2): a line of its own, so that it is written out like the others
            Y = []
            for p, q in L[k:z]:
                m = re.match(r'^(<r>℣\.</r> .*?) (<r>℟\.</r> [^<]+)$', p)
                if m: h = re.split(r' (?=<r>℟\.</r>)', q or ''); Y += [(m.group(1), h[0]), (m.group(2), h[1] if len(h) == 2 else PREP)]
                else: Y.append((p, q))
            # U+2064 at the end of a repetition (r2_rules.json, _r9def): 'Quando cæli. usque ad Dum véneris. exclusive.' (vol. 2 pp. 941-942, pdf 1023-1024): it ends there, though the ℟. goes on
            EX = [p.replace('\u2064', '') for p, q in Y if '\u2064' in p]; Y = [(p.replace('\u2064', ''), q) for p, q in Y]
            x = F.responsory([(p, q or PREP) for p, q in Y])
            while F.NOTE: warn(*F.NOTE.pop())
            for i_ in range(1, len(x or ())):
                e_ = next((e for e in EX if x[i_][0].startswith(e.rstrip('.') + ': * ')), None)
                if e_: x[i_] = (e_, re.sub(r'[:;,.]*$', '.', x[i_][1].split(' * ')[0]))
            if x is None: warn('RESP', ' || '.join(re.sub('<[^>]+>', '', p) for p, _ in L[k:z])[:240]); out += L[k:z]
            else:
                if br:
                    x[0] = (x[0][0].replace('℟.', '℟.br.', 1), x[0][1].replace('℟.', '℟.br.', 1))
                    w = tuple(t.replace('br.', '') for t in x[0])
                    # begun again after the cantor, as the book prints it ('℟. In manus tuas Dómine * Comméndo spíritum meum. In manus.', vol. 1 p. 150, pdf 236;
                    # 'Sana ánimam meam, * Quia peccávi tibi. Sana.', p. 39, pdf 125; Completorium 1911 p. 8), save where it says 'Non repetatur'
                    if len(x) > 1 and x[1][0].startswith('<r>℣') and not nr: x.insert(1, w)
                    # and at the end, though Glória Patri is left out (Passiontide): 'Et omisso Glória Patri., reincipitur ℟. In manus.' (p. 153, pdf 239); 'Et de manu. ℟. Erue.' (p. 406, pdf 492)
                    if len(x) > 2 and not any('Glória Patri' in p for p, _ in x) and x[-1][0] != w[0]: x.append(w)
                out += x
            k = z; continue
        out.append(L[k]); k += 1
    L = out
    m = next((z for z, x in enumerate(L) if re.match(r'^<[hr]>(?:[^<]* )?Hymnus\.?</[hr]>$', x[0])), None)
    if m is not None and 'præparatione' not in ' '.join(a for a, _ in L[m:m + 3]):
        z = m + 1
        while z < len(L) and not re.match(r'^<r>[℣℟]|^<h>(?!.</h>)', L[z][0]): z += 1
        H = F.hymn([(a, e or PREP) for a, e in L[m + 1:z]], warn)
        # the second verse has nine syllables, and the division by syllables put 'Cum' at its end; as printed (vol. 1 pp. 247, 256, 260): 'Qui apparuísti hódie, / Cum Patre et sancto Spíritu'
        H = [(re.sub(r'(Qui apparuísti hódie,?) Cum<br> Patre', r'\1<br> Cum Patre', a), e) for a, e in H]
        L = L[:m + 1] + H + ([('', '')] if z < len(L) else []) + L[z:]
    return L
T09 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'titles_en09.json'), encoding='utf-8'))
T54 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office', 'b24', 'fix', 'titles_en.json'), encoding='utf-8'))
TT = {plain(k[8:]): v.replace('Commemoration of ', '', 1) for k, v in T54.items() if k.startswith('Memoria ')}
TT.update({plain(k): v for k, v in T09.get('more', {}).items()}); TT.update({plain(k): v for k, v in T09['titles'].items()})
TT.update({plain(k): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'r2_rules.json'), encoding='utf-8')).get('_titles_en', {}).items() if k != '_about'})
TT.update({'de s joanne': 'Saint John', 'de s ioanne': 'Saint John', 'de ss innocentibus': 'the Holy Innocents', 'de s stephano': 'Saint Stephen', 'de s silvestro': 'Saint Silvester', 'de b maria v': 'the Blessed Virgin Mary', 'de b maria virgine': 'the Blessed Virgin Mary', 'de beata maria': 'the Blessed Virgin Mary', 'de cruce': 'the Cross', 'de s p n dominico': 'our holy Father Dominic'})
ABB = (('MM.', 'Martyrum'), ('Mart.', 'Martyris'), ('Conf.', 'Confessoris'), ('Virg.', 'Virginis'), ('Ep.', 'Episcopi'), ('Eccl.', 'Ecclesiæ'), ('Doct.', 'Doctoris'), ('Vid.', 'Viduæ'), ('Abb.', 'Abbatis'))
def title_en(n):
    if plain(n) in TT: return TT[plain(n)]
    m = re.sub(r',? O\. ?P\.', '', n)
    for a, b in ABB: m = m.replace(a, b)
    return TT.get(plain(m))
def mem_title(n):
    """the heading of a Memoria with the name of the feast in it, as in the 1954 Office: (Latin, English), or None"""
    n = re.sub(r'\s*\(translatum\)$', '', n.strip()).rstrip(':')
    m = re.match(r'^(?:Ad Memoriam|Memoria|Deinde fiat Memoria) (de .*?)(?: in (?:Laudibus|Vesperis)| \(i?j\. Vesperis\))?$', n)
    if m:
        if plain(m.group(1)) in ('de dominica',): return 'Memoria Dominicæ', 'Commemoration of the Sunday'
        e = title_en(m.group(1)); return ('Memoria ' + m.group(1), 'Commemoration of ' + e) if e else None
    if re.match(r'^(Feria|Sabbato) ', n): return 'Memoria Feriæ', 'Commemoration of the Weekday'
    if re.match(r'^Dominica ([IVX]+|in )', n): return 'Memoria Dominicæ', 'Commemoration of the Sunday'
    m = re.match(r'^(Dies infra Octavam|[Ii]nfra Octavam|Octava) (.*)$', n)
    if m:
        e = title_en(m.group(2)); a = ('diei Octavæ ', 'the Octave Day of ') if m.group(1) == 'Octava' else ('de Octava ', 'the Octave of ')
        return 'Memoria ' + a[0] + m.group(2), 'Commemoration of ' + a[1] + (e or m.group(2))
    e = title_en(n)
    for a, b in ((r'^(Decoll|Dedic|Ordin|Commemor|Transl)átio\b', r'\1atiónis'), (r'^(Inv|Conv|Impr)(énti|érsi|éssi)o\b', None), (r'^Cáthedra (Romána|Antiochéna)', None), (r'^Festivitas', 'Festivitátis')):
        if b: n = re.sub(a, b, n)
    # the feasts named in the nominative, in the genitive after "Memoria" (chk09, 22 Dec 2026: "Memoria Oratio D. N. J. C.")
    n = re.sub(r'^(Decoll|Dedic|Ordin|Commemor|Transl)atio\b', r'\1atiónis', n); n = re.sub(r'^Or[aá]tio\b(?= D\. N\.)', 'Oratiónis', n); n = re.sub(r'^(Appar|Despons)[ií]?[aá]?[tT]io\b', lambda m: {'Appar': 'Apparitiónis', 'Despons': 'Desponsatiónis'}[m.group(1)], n); n = re.sub(r'^Compássio\b|^Compassio\b', 'Compassiónis', n)
    n = re.sub(r'^Invéntio\b', 'Inventiónis', n); n = re.sub(r'^Convérsio\b', 'Conversiónis', n); n = re.sub(r'^Impréssio\b', 'Impressiónis', n)
    n = re.sub(r'^Cáthedra Romána\b', 'Cáthedræ Romanæ', n); n = re.sub(r'^Cáthedra Antiochéna\b', 'Cáthedræ Antiochénæ', n)
    return ('Memoria ' + n, 'Commemoration of ' + e) if e else None
NOT = collections.Counter()
US9 = r'in unitáte (ejúsdem )?Spíritus [Ss]ancti,? Deus:?,? per ómnia sæcula sæculórum\.$'
def reopen(t):
    """a prayer that comes to this step with its long ending already written out: the ending as the book begins it ('Per.', 'Per eúmdem.', 'Qui tecum vivit.', 'Qui vivis.'),
    so that a prayer between others takes the short one ('Si vero particulam Per. post Orationem intermediam legeris, Oratio hac breviore clausula terminanda est: Per
    Christum Dóminum nostrum. ... Si vero Oratio intermedia fuerit, eam ... breviore formula conclude', Modus terminandi Orationes, vol. 1 p. lxv, pdf 71)"""
    for a, b in ((r'(Per) (eúmdem )?Dóminum nostrum Jesum Christum Fílium tuum,? qui tecum vivit et regnat ', None), (r'[Qq]ui tecum vivit et regnat ', 'Qui tecum vivit'), (r'[Qq]ui vivis et regnas(?: cum Deo Patre)? ', 'Qui vivis')):
        m = re.search(r'(?<=[.:;,!?] )' + a + US9, t)
        if m: return t[:m.start()] + (b or ('Per eúmdem' if m.group(2) else 'Per Dóminum')) + (' in unitáte ejúsdem' if m.group(m.lastindex or 0) == 'ejúsdem ' else '') + '.'
    return t
# the heading of a Memoria that stands bare as 'Memoria' says of whom it is, by the first words of its antiphon (second reader, 22 Dec. 2026)
MEMHD9 = [('Vidéntes stellam Magi|Fontes aquárum', 'de Octava Epiphaniæ', 'of the Octave of the Epiphany'), ('Regína cæli lætáre|Beáta Dei Génitrix María', 'B. Maríæ Vírginis', 'of the Blessed Virgin Mary'),
          ('Cum vénerit Paráclitus, quem|Hæc locútus sum vobis', 'Domínicæ infra Octavam Ascensiónis', 'of the Sunday within the Octave of the Ascension'),
          ('Benedícta sit creátrix|Te Deum Patrem ingénitum', 'de Octava SS. Trinitátis', 'of the Octave of the Most Holy Trinity'), ('Homo quidam fecit|Exi cito in platéas', 'Domínicæ', 'of the Sunday'),
          ('Petre amas me', 'S. Petri Apóstoli', 'of Saint Peter the Apostle'), ('Tu principátum tenes', 'S. Stéphani Protomártyris', 'of Saint Stephen the first Martyr'),
          ('Nésciens Mater Virgo|Gaudeámus omnes fidéles', 'de Nativitáte Dómini', 'of the Nativity of the Lord'), ('Hic est vere Martyr', 'S. Thomæ Epíscopi et Mártyris', 'of Saint Thomas, Bishop and Martyr'),
          ('Erant Joseph et María', 'Domínicæ infra Octavam Nativitátis', 'of the Sunday within the Octave of the Nativity')]
MEMHD9 += [('Qui exáltat húmiles Pium', 'S. Pii Quinti Papæ et Conf. O.P.', 'of Saint Pius V, Pope and Confessor, O.P.')]
def parts(L):
    """a piece that holds several (lesson and responsory; chapter, responsory and versicle) in its parts, as in the 1954 Office"""
    L = [x if not re.match(r'^<h>(?:Lectio|Responsorium) [ivx]+</h>$', x[0]) else (re.sub(r'i</h>$', 'j</h>', x[0]), x[1]) for x in L]
    if L and L[0][0] == '<h>Commemoratio</h>': L[0] = ('<h>Memoria</h>', '<h>Commemoration</h>')
    m = re.match(r'^(?:⟦\w*⟧)?<n>(.*)</n>$', L[1][0]) if len(L) > 1 and L[0][0] in ('<h>Memoria</h>',) else None
    if m:
        q = mem_title(m.group(1))
        if q: L[:2] = [('<h>%s</h>' % q[0], '<h>%s</h>' % q[1])]
        else: NOT[m.group(1)] += 1
    if L and L[0][0] == '<h>Memoria</h>':
        an = next((re.sub(r'</?c>', '', x[0])[len('<r>Ant.</r> '):] for x in L if x[0].startswith('<r>Ant.</r> ')), ''); x = next((x for x in MEMHD9 if re.match(x[0], an)), None)
        if x:
            if m and re.match(r'Dominica infra|Ad Memoriam|S\. |Memoria de', m.group(1)): L = [L[0]] + L[2:]      # the old heading, said whole in the new one
            L[0] = ('<h>Memoria %s</h>' % x[1], '<h>Commemoration %s</h>' % x[2])
    out = [[]]; h = plain(L[0][0]) if L else ''
    if h in ('capitulum responsorium versus', 'capitulum hymnus versus', 'responsorium versus'):
        L[0] = ('<h>Capitulum</h>', '<h>Chapter</h>') if h.startswith('cap') else L[0]
        for k, (a, e) in enumerate(L):
            if a.startswith('<r>℟.br.') and (not out[-1] or not out[-1][-1][0].startswith('<r>℟.br.')) and not any(x[0] == '<h>Responsorium breve</h>' for x in out[-1]): out.append([('<h>Responsorium breve</h>', '<h>Short Responsory</h>')])
            elif re.match(r'^<r>Hymnus\.?</r>$', a): out.append([('<h>Hymnus</h>', '<h>Hymn</h>')]); continue
            elif not a.strip() and k + 1 < len(L) and L[k + 1][0].startswith('<r>℣') and len(out[-1]) > 1 and re.search('breve|Hymnus', out[-1][0][0]): out.append([]); continue
            out[-1].append((a, e))
    else:
        for a, e in L:
            if a.startswith('<h>') and out[-1]: out.append([])
            out[-1].append((a, e))
    for x in out:
        while x and not x[0][0].strip(): x.pop(0)
        while x and not x[-1][0].strip(): x.pop()
    return [x for x in out if x]
import lit09
class Own(list): pass
def main():
    check = '--check' in sys.argv; verb = '-v' in sys.argv; base = os.environ.get('F9_BASE') or R + '/data/office1909'
    C = json.load(open(base + '/common.json', encoding='utf-8')); W = collections.Counter()
    if C.get('_fin'): print('finish09: done already'); return
    # English of the same Latin in the 1954 Office
    EN = {}
    for f in sorted(glob.glob(R + '/data/office/20*/*.json')):
        D = json.load(open(f, encoding='utf-8'))
        if D.get('src') != 'b24a': continue
        for h, rows in D['h'].items():
            for r in rows:
                A, E = D['b'][r[0]].split('\n'), D['b'][r[1]].split('\n')
                if len(A) == len(E):
                    for k, (a, e) in enumerate(zip(A, E)):
                        if ALL.match(plain(a)) or (A[0].startswith('<h>Responsori') and k > 1 and a.startswith('<r>℟')): continue     # (the parts repeated take their English from their own responsory)
                        if e.strip() and PREP not in e and not a.startswith('§') and plain(a) != plain(e): EN.setdefault((F_kind(a), plain(a) + DG(a)), re.sub(r'^⟦\w*⟧', '', e))
    N = {'_fin': 1}; st = collections.Counter(); seen = {}; done = {}
    for f in sorted(glob.glob(base + '/20*/*.json')):
        D = json.load(open(f, encoding='utf-8')); B = D.get('b') or {}
        for h, rows in D['h'].items():
            cells = []
            for r in rows:
                ky = (r[0], r[1], h == 'Completorium')
                if ky not in seen:
                    a = B.get(r[0], C.get(r[0], '')); b = B.get(r[1], C.get(r[1], '')) if len(r) > 1 and r[1] else ''
                    A, E = a.split('\n'), b.split('\n')
                    if len(A) != len(E): st['pieces whose English had other lines'] += 1; E = E + [''] * (len(A) - len(E)) if len(E) < len(A) and False else ['' if not x.startswith('§') else x for x in A]
                    E = [y if y.startswith('§') or not x.startswith('§') else x for x, y in zip(A, E)]
                    if h == 'Defunctorum' or A[0] in lit09.HEADS or A[0].startswith('<h>Psalmus 129. De prof') or (h == 'Prima' and A[0].endswith('A porta ínferi.')): seen[ky] = [Own(zip(A, E))]      # whole texts with their own English and endings: left as they are
                    else: seen[ky] = parts(cell([(x, y) for x, y in zip(A, E)], h, lambda *w: W.update([w])))
                cells += seen[ky]
            # the prayers: first, between, last, up to each Conclusio
            P = [(c, k) for c, L in enumerate(cells) for k in range(1, len(L)) if not isinstance(L, Own) and plain(L[k - 1][0]) == 'oremus' and not L[k][0].startswith('⟦') and plain(L[0][0]) != 'salve regina']
            sets = []
            for c, k in P:
                if sets and not any(plain(cells[z][0][0]).startswith(('conclusio', 'ad pretiosa', 'commemoratio def')) for z in range(sets[-1][-1][0] + 1, c + 1)): sets[-1].append((c, k))
                else: sets.append([(c, k)])
            LONG = {ck: n == 0 or n == len(S) - 1 for S in sets for n, ck in enumerate(S)}
            rows2 = []
            for c, L in enumerate(cells):
                sig = tuple((k, LONG[(c, k)]) for k in range(len(L)) if (c, k) in LONG); ky = (id(L), sig)
                if ky not in done and isinstance(L, Own):
                    la, en = '\n'.join(a for a, _ in L), '\n'.join(e for _, e in L); i, j = hid(la), hid('en' + en); N[i], N[j] = la, en; done[ky] = [i, j]
                if ky not in done:
                    M = []
                    for k, (a, e) in enumerate(L):
                        lg = LONG.get((c, k), False); body = re.sub(r'^⟦\w*⟧', '', a); fl = a[:len(a) - len(body)]
                        if (c, k) in LONG or (plain(L[0][0]) == 'salve regina' and len(body) > 60 and not body.startswith('<')):
                            b0 = body if lg else reopen(body); e0 = re.sub(r'^⟦\w*⟧', '', e) or PREP
                            if b0 != body: e0 = re.sub(r'(?<=[.:;,!?] )([Tt])hrough (?:the same )?(?:our Lord )?Jesus Christ,? (?:our Lord, )?(?:thy|[Yy]our) Son,?(?: our Lord,)? who liv.*$', r'\1hrough our Lord.', e0)
                            if b0 != body: e0 = re.sub(r'(?<=[.:;,!?] )([Ww])ho (liv\w+ (?:and reign\w*)) .*$', r'\1ho \2.', e0)
                            x = F.ended(b0, e0, lg)
                            if x: a, e = fl + x[0], fl + x[1]; st['endings'] += 1
                            if not (k + 1 < len(L) and plain(L[k + 1][0]) == 'amen') and F.FULL.search(body if not x else x[0]): M.append((a, e)); a, e = fl + F.AM[0], fl + F.AM[1]
                        M.append((a, e))
                    Q = []
                    for a, e in M:
                        fl = re.match(r'^(⟦\w*⟧)?', a).group(0); b = a[len(fl):]; g = re.sub(r'^⟦\w*⟧', '', e)
                        if b.strip() and not b.startswith('§') and (not g.strip() or PREP in g or (F_kind(b), plain(b) + DG(b)) in EN):
                            x = EN.get((F_kind(b), plain(b) + DG(b)))
                            m = re.match(r'^<([rh])>([^<]*)</\1>$', b)
                            if not x and m and not re.match(r'^[℣℟]', m.group(2)):
                                t = F.ref_en(m.group(2).rstrip('.').replace('1. ', '1 ').replace('2. ', '2 ')); x = t and '<%s>%s</%s>' % (m.group(1), t, m.group(1))
                            if re.match(r'^(?:<r>℟\.</r> )?Amen\.$', b): g = b
                            elif ALL.match(plain(b)) and '*' not in b and not b.startswith('<r>Ant'): g = re.sub(r'(?<!\w)[Aa]llelúia', lambda m: m.group(0).replace('ú', 'u'), b)
                            elif x: g = x; st['English taken from the same Latin of 1954'] += 1
                            elif b.startswith('<n>') and any(k in b for k in T09['rubrics']): g = re.sub(r'^⟦\w*⟧', '', next(v for k, v in T09['rubrics'].items() if k in b))
                            elif 'f' in fl or 'præparatione' in b or b.startswith('<n>'): g = b                       # a note in English already, or one that waits
                            else: g = (re.match(r'^(?:<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> )?', b).group(0) + PREP) if not m else '<%s>%s</%s>' % (m.group(1), PREP, m.group(1)); st['English still missing'] += 1
                            if b.startswith('<r>℟.br.') and g.startswith('<r>℟.</r>'): g = g.replace('℟.', '℟.br.', 1)
                        z = re.match(r'^<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> ', b)
                        if z and g.strip(): g = z.group(0) + re.sub(r'^<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> ?', '', g)
                        elif g.startswith(('<r>℣', '<r>℟', '<r>Ant')) and not b.startswith('<r>'): g = re.sub(r'^<r>[^<]*</r> ?', '', g)
                        if '✠' not in b and not b.startswith('§'): g = re.sub(r'(?<!\w)[✠✙+] ?', '', g)
                        if re.match(r'^<r>(?:Ant\.|[℣℟])', b) and ' * ' not in b: g = g.replace(' * ', ' ')
                        g = re.sub(r'\b([Aa])llel[uú][ij]{1,2}a\b', r'\1lleluia', g)
                        b = re.sub(r'^(VIDI|POTEST|SIGNA|FILI|DOMINUS|IN)(?= [a-zæ])', lambda m: {'DOMINUS': 'Dóminus'}.get(m.group(1), m.group(1).capitalize()), b)      # the first word after a drop capital, printed in capitals (S. Francis Xavier, S. Zedislava, vol. 1)
                        if b.startswith('In illo témpore :'): b = b.replace(' :', ':').replace('discipulis', 'discípulis')
                        Q.append((fl + b, fl + g if g.strip() else g))
                    Q = F.en_resp(Q)
                    while Q and not Q[0][0].strip(): Q.pop(0)
                    while Q and not Q[-1][0].strip(): Q.pop()
                    if h == 'Matutinum' and Q and Q[0][0].startswith('<h>Lectio') and Q[-1][0].endswith('Convertímini ad me, et salvi éritis.'): Q.append(('<r>℟.</r> Deo grátias.', '<r>℟.</r> Thanks be to God.'))      # the answer after the close of the Prophets, vol. 1 p. 295 (S. Charles and six other feasts of November 2027 lacked it)
                    la, en = '\n'.join(a for a, _ in Q), '\n'.join(e for _, e in Q); i, j = hid(la), hid('en' + en)
                    if la == en: j = i
                    N[i], N[j] = la, en; done[ky] = [i, j]
                rows2.append(done[ky])
            if h == 'Completorium':      # Saturday: the Litany of Our Lady after the Salve Regína with its ℣. and prayer, 'Postea dicatur Antiphona ... de S. P. Dominico' (vol. 1 pp. 154, 156, pdf 240, 242)
                i = next((i for i, r in enumerate(rows2) if N.get(r[0], '').startswith('<h>Litaniæ beatæ Mariæ Virginis</h>')), None)
                if i:
                    la, en = N[rows2[i - 1][0]], N[rows2[i - 1][1]]; a, b = '<n>De S. P. N. Dominico:</n>', '<n>Of our holy Father Dominic:</n>'
                    assert la.startswith('<h>Salve Regina</h>') and la.count(a) == 1 and en.count(b) == 1, f
                    P = []
                    for l_, e_ in ((la.split(a)[0].rstrip(), en.split(b)[0].rstrip()), ('<h>De S. P. N. Dominico</h>' + la.split(a)[1], '<h>Of our holy Father Dominic</h>' + en.split(b)[1])):
                        P.append([hid(l_), hid('en' + e_)]); N[P[-1][0]], N[P[-1][1]] = l_, e_
                    rows2[i - 1:i + 1] = [P[0], rows2[i], P[1]]
            D['h'][h] = rows2
        D['b'] = {}
        if not check: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if not check: json.dump(N, open(base + '/common.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if NOT: print('Memoriae without an English name:', len(NOT), list(NOT)[:70])
    print('finish09: %d pieces (before: %d); %s; %d notes' % (len(N) - 1, len(C), dict(st), len(W)))
    if verb:
        for w, n in W.most_common(80): print('  ', n, *w)
DG = lambda s: "".join(" " + x for x in re.findall(r"\d+", s))       # the numbers are part of the key: "Psalmus 4" is not "Psalmus 61" (17 Dec 2026)
ALL = re.compile(r'^(?:alleluia ?)+$')
def F_kind(l):
    l = re.sub(r'^⟦\w*⟧', '', l)
    return 'h' if l.startswith('<h>') else 'n' if l.startswith('<n>') else 'r' if re.match(r'^<r>[^<]*</r>$', l) else 'a' if l.startswith('<r>Ant') else 't'
# then the rubrics of bearing and the Pater noster before the lessons: python3 tools/office/posture.py 1909
if __name__ == '__main__': main()
