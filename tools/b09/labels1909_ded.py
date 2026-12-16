"""The Common of the Dedication (In Anniversario Dedicationis Ecclesiæ), from the labels of both printings (vol. 1 pdf 1318-1332,
vol. 2 pdf 1126-1140). Each piece is found by its printed signpost (Super Psalmos Aña., Capitulum., R., Hymnus., V., Ad Magnificat
Aña., Invitatorium., Aña. after each psalm, Lectio vij., R. vij., Ante Laudes V., the numbered Lauds antiphons, AD TERTIAM ...) in
each printing's reading, and is kept only when the two readings agree word for word, accents and punctuation included. The text is
as machine-read; 'T. P. Allelúia.' (the printed sign for Paschal time) is left off: the Dedications of the calendar fall outside
Paschal time, and the Common is used only there. Hymns are left out (the line breaks are not in the reading)."""
import re
TP = r'\s*T\.\s*P\.\s*Allel[úu]ia(?:,\s*allel[úu]ia)?\.?'
PIECES = [   # key, regex (group 1.. = the text), anchor that must come before
    ('v1.ants', r'AD I\. VESPERAS\. Super Psalmos A[ñn]a\. (.+?)' + TP + r' Psalmus Laud[áa]te p[úu]eri'),
    ('v1.cap', r'AD I\. VESPERAS\..*?Capitulum\. (Apoc\. 21\.) (.+?) R\. '),
    ('v1.resp', r'AD I\. VESPERAS\..*?Capitulum\. Apoc\. 21\. .+? R\. (.+?) \* (.+?)' + TP + r' V\. (.+?) — (.+?\.) Gl[óo]ria\. (.+?)' + TP + r' Hymnus\.'),
    ('v1.vr', r'Per [æa]t[ée]rna s[æa]cula\. Amen\. V\. (.+?)' + TP + r' R\. (.+?)' + TP + r' Ad Magnificat'),
    ('v1.magn', r'Ad Magnificat A[ñn]a\. (.+?)' + TP + r' Oratio\.'),
    ('mat.invit', r'AD MATUTINUM\. Invitatorium\. (.+?)' + TP + r' Hymnus'),
    ('nant.1', r'IN I\. NOCTURNO\. Psalmus 23\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 45\.'),
    ('nant.2', r'Psalmus 45\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 47\.'),
    ('nant.3', r'Psalmus 47\. .+? A[ñn]a\. (.+?)' + TP + r' V\. '),
    ('nvr.1', r'Psalmus 47\. .+? A[ñn]a\. .+?' + TP + r' V\. (.+?)' + TP + r' R\. (.+?)' + TP + r' De libro'),
    ('nant.4', r'IN II\. NOCTURNO\. Psalmus 83\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 84\.'),
    ('nant.5', r'Psalmus 84\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 86\.'),
    ('nant.6', r'Psalmus 86\. .+? A[ñn]a\. (.+?)' + TP + r' [VYX]\. '),
    ('nvr.2', r'Psalmus 86\. .+? A[ñn]a\. .+?' + TP + r' [VYX]\. (.+?)' + TP + r' R\. (.+?)' + TP + r' Sermo'),
    ('nant.7', r'IN III\. NOCTURNO\. Psalmus 90\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 95\.'),
    ('nant.8', r'Psalmus 95\. .+? A[ñn]a\. (.+?)' + TP + r' Psalmus 96\.'),
    ('nant.9', r'Psalmus 96\. .+? A[ñn]a\. (.+?)' + TP + r' V\. '),
    ('nvr.3', r'Psalmus 96\. .+? A[ñn]a\. .+?' + TP + r' V\. (.+?)' + TP + r' R\. (.+?)' + TP + r' L[ée]ctio sancti Evang'),
    ('gospel7', r'L[ée]ctio sancti Evang[ée]lii sec[úu]ndum Lucam\. L[ée]ctio vij\. Cap\. 19\. (.+?) Homil[íi]a sancti Ambr'),
    ('homily7', r'(Homil[íi]a sancti Ambr[óo]sii Ep[íi]scopi\. \(Lib\. 8\. in Lucam\.\)) '),
    ('lesson.7', r'\(Lib\. 8\. in Lucam\.\) (.+?) R\. vij\. '),
    ('resp.7', r' R\. vij\. (.+?) \* (.+?)' + TP + r' V\. (.+?) — (.+?\.) L[ée]ctio viij\.'),
    ('lesson.8', r'L[ée]ctio viij\. (.+?) R\. viij\. '),
    ('resp.8', r' R\. viij\. (.+?) \* (.+?)' + TP + r' V\. (.+?) — (.+?\.) Lectio ix\.'),
    ('lesson.9', r'Lectio ix\. (.+?) R\. ix\. '),
    ('resp.9', r' R\. ix\. (.+?) \* (.+?)' + TP + r' V\. (.+?) — (.+?\.) Gl[óo]ria\. (.+?)' + TP + r' Ante Laudes'),
    ('al', r'Ante Laudes V\. (.+?)' + TP + r' R\. (.+?)' + TP + r' AD LAUDES'),
    ('laud.ants', r'PER HORAS ANTIPHON[ÆA]\. 1\. (.+?)' + TP + r' Psalmus D[óo]minus regn.+? 2\. (.+?)' + TP + r' 3\. (.+?)' + TP + r' 4\. (.+?)' + TP + r' 5\. (.+?)' + TP + r' Capitulum'),
    ('laud.cap', r' 5\. .+?' + TP + r' Capitulum\.? (Apoc\. 21\.) (.+?) Hymnus\.'),
    ('laud.vr', r'Hymnus\. ANGULARIS .+? s[æa]cula\. Amen\. V\. (.+?)' + TP + r' R\. (.+?)' + TP + r' Ad Benedictus'),
    ('laud.bened', r'Ad Benedictus A[ñn]a\. (.+?)' + TP + r' AD TERTIAM'),
    ('v2.ants', r'AD II\. VESPERAS\..*? A[ñn]a\. (.+?)' + TP + r' Capitulum, Hymnus et V\. ut in j\. Vesperis\.'),
    ('v2.magn', r'AD II\. VESPERAS\..*?Ad Magnificat A[ñn]a\. (.+?)' + TP + r' PER OCTAVAM'),
]
def _sp(t): return re.sub(r'\s+([:;!?])', r'\1', t)
def build(U, clean, join, rub, eye_texts=()):
    """eye_texts: texts of the same book read by eye (fix/*.json); where the two readings differ, the one that a line read by eye
    elsewhere in the book confirms word for word (spacing before : ; ! ? aside) is taken"""
    full = {v: join(t) for v, (j, t) in U.items()}
    EYE = [_sp(x) for x in eye_texts]
    import unicodedata
    def base(w): return ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn').replace('ǽ', 'æ')
    FORMS = {}
    for e in eye_texts:
        for w in re.findall(r"[^\W\d_]+", e): FORMS.setdefault(base(w), set()).add(w.lower())
    def odd_words(parts):
        """words whose accented form here is never found in the texts read by eye, while another form of the same word is
        (the machine reading most often drops or misplaces an accent: fírmiter / firmiter)"""
        out = []
        for p_ in parts:
            for w in re.findall(r"[^\W\d_]+", p_):
                f_ = FORMS.get(base(w))
                if f_ and w.lower() not in f_ and not w.isupper(): out.append(w)
        return out
    def confirmed(parts):
        return all(len(p_.split()) < 3 or any(_sp(p_).rstrip(' .:;,') in e for e in EYE) for p_ in parts)
    got, refused, conf = {}, {}, {}
    for k, rx in PIECES:
        r = {}
        for v in (1, 2):
            m = re.search(rx, full[v], re.S)
            r[v] = [g.strip() for g in m.groups()] if m else None
        if r[1] and r[1] == r[2] and odd_words(r[1]): refused[k] = {'both readings': r[1], 'accent never seen so in the texts read by eye': odd_words(r[1])}
        elif r[1] and r[1] == r[2]: got[k] = r[1]
        elif r[1] and r[2] and len(r[1]) == len(r[2]) and [c for c in (1, 2) if confirmed(r[c])]:
            c = [c for c in (1, 2) if confirmed(r[c])][0]; got[k] = r[c]; conf[k] = 'vol. %d reading, confirmed by a line read by eye' % c
        else: refused[k] = {'vol. 1': r[1], 'vol. 2': r[2]}
    C = {'pages': 'Brev. S.O.P. 1909 vol. 1, pdf p. 1318-1332 and vol. 2, pdf p. 1126-1140 (In Anniversario Dedicationis Ecclesiæ, book p. 12*-26*)',
         'v1': {}, 'mat': {'resp': {}, 'lessons': {}, 'lesson_heads': {}}, 'laud': {}, 'v2': {}}
    g = got.get
    if g('v1.ants'): C['v1']['ants'] = g('v1.ants')
    if g('v1.cap'): C['v1']['cap'] = g('v1.cap')
    if g('v1.resp'): a, b, v, r1, r2 = g('v1.resp'); C['v1']['resp'] = [a, b, v, r1, r2]
    if g('v1.vr'): C['v1']['vr'] = g('v1.vr')
    if g('v1.magn'): C['v1']['magn'] = g('v1.magn')[0]
    if g('mat.invit'): C['mat']['invit'] = g('mat.invit')[0]
    na = [[(g('nant.%d' % (3 * i + k + 1)) or [None])[0] for k in range(3)] for i in range(3)]
    if any(x for n in na for x in n): C['mat']['nants'] = na
    nv = [g('nvr.%d' % (i + 1)) for i in range(3)]
    if any(nv): C['mat']['nvr'] = nv
    if g('gospel7') and g('homily7') and g('lesson.7'): C['mat']['gospel7'] = g('gospel7')[0]; C['mat']['homily7'] = g('homily7')[0]   # the Gospel only with its homily
    for n in (7, 8, 9):
        if g('lesson.%d' % n): C['mat']['lessons'][str(n)] = g('lesson.%d' % n)[0]
        r = g('resp.%d' % n)
        if r:     # [first part, after *, [verse], [repeat after the verse, repeat after Glória (or False)]]
            C['mat']['resp'][str(n)] = [r[0], r[1], [r[2]], [r[3], r[4] if len(r) > 4 else False]]
    if g('al'): C['al'] = g('al')
    if g('laud.ants'): C['laud']['ants'] = g('laud.ants')
    if g('laud.cap'): C['laud']['cap'] = g('laud.cap')
    if g('laud.vr'): C['laud']['vr'] = g('laud.vr')
    if g('laud.bened'): C['laud']['bened'] = g('laud.bened')[0]
    if g('v2.ants'): C['v2']['ants'] = g('v2.ants')
    if g('v2.magn'): C['v2']['magn'] = g('v2.magn')[0]
    C['v2']['cap'] = 'Capitulum, Hymnus et V. ut in j. Vesperis.'     # printed reference (both printings)
    C['_agree'] = sorted(k for k in got if k not in conf); C['_confirmed'] = conf; C['_disagree'] = refused
    return {'ded': C}
