# The finishing pass of the Office (Joseph, 17 Dec 2026: "Instead of abbreviations, things should be written out in full … the
# antiphon should be repeated, things should be formatted nicely, there shouldn't be just a bunch of random rubrics everywhere …
# things should have options to them … consistency with the priest, no priest … both in the English and in the Latin").
#
#   python3 tools/office/b24/finish24.py [--check] [--en] FILE.json|DIR …     (day files with src "b24a"; the rest is left alone)
#
# It runs after the builders, on the finished day file, and once more changes nothing. It never adds a word that the book does
# not print: what it writes in full comes from the place where the Breviarium S.O.P. 1924 prints it in full:
#   endings of the prayers   pp. [53]-[54] (pdf 73-74) "Modus terminandi Orationes", and p. 386 (pdf 464): the first, the last or
#                            the only prayer has the long ending, a prayer between them the short one; after the Salve Regina and
#                            in the Pretiosa always the short one
#   Dóminus vobíscum         p. 386: "Si is, qui loquitur, non fuerit Sacerdos, vel Diaconus, loco ℣. Dóminus vobíscum, debet
#                            dicere ℣. Dómine exáudi oratiónem meam, et ℟. Et clamor meus ad te véniat."
#   Jube domne               p. 390 (pdf 468): "Jube domne benedícere omnibus semper præmittitur Benedictionibus."; alone "Jube
#                            Dómine" (Joseph's ruling of 10 Dec 2026, for both Offices)
#   Confíteor                pp. 48-49 and 387 (pdf 126-127, 465), for the choir and for a friar alone
#   the responsories         the words of the responsory itself, from the cue the book gives ("— Quóniam.", "— Glória.")
#   the hymns                the verses and strophes by capitals and metre (hymn24.py)
# A line may begin with role flags, as in the 1909 Ordinarium: ⟦c⟧ in choir, ⟦a⟧ alone, ⟦s⟧ a priest or deacon presides, ⟦l⟧ not
# in sacred orders, ⟦f⟧ only with Full rubrics, ⟦n⟧ when no other Hour follows at once (js/office.js roleOk).
import datetime, hashlib, json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hymn24
PREP = 'English in preparation'
Y54 = False          # True in main(), the 1954 run: what is settled by the Breviary of 1924 alone; tools/b09/finish09.py, which borrows functions from here, keeps its own output
V, R = '<r>℣.</r> ', '<r>℟.</r> '
def n_(s): return '<n>%s</n>' % s
def plain(s):
    s = re.sub(r'⟦\w*⟧', '', s); s = re.sub(r'<br> ?', ' ', s); s = re.sub(r'<[^>]+>', '', s).lower()
    s = s.replace('æ', 'e').replace('ǽ', 'e').replace('œ', 'e').replace('j', 'i')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', s)).strip()
def hid(s, n=10): return hashlib.sha1(s.encode('utf-8')).hexdigest()[:n]

# ------------------------------------------------------------------ fixed pieces (Latin of 1924, English of the site)
AM = (R + 'Amen.', R + 'Amen.')
AMEN = AM
DV = [('⟦s⟧' + V + 'Dóminus vobíscum.', '⟦s⟧' + V + 'The Lord be with you.'),
      ('⟦s⟧' + R + 'Et cum spíritu tuo.', '⟦s⟧' + R + 'And with thy spirit.'),
      ('⟦l⟧' + V + 'Dómine exáudi oratiónem meam.', '⟦l⟧' + V + 'O Lord, hear my prayer.'),
      ('⟦l⟧' + R + 'Et clamor meus ad te véniat.', '⟦l⟧' + R + 'And let my cry come unto thee.')]
DVR = ('⟦f⟧' + n_('Si is, qui lóquitur, non fúerit Sacérdos, vel Diáconus, loco ℣. Dóminus vobíscum, debet dícere ℣. Dómine exáudi oratiónem meam, et ℟. Et clamor meus ad te véniat.').replace('lóquitur', 'loquitur').replace('fúerit', 'fuerit').replace('Sacérdos', 'Sacerdos').replace('Diáconus', 'Diaconus').replace('dícere', 'dicere'),
       '⟦f⟧' + n_('If he who speaks is not a Priest or a Deacon, instead of ℣. The Lord be with you, he must say ℣. O Lord, hear my prayer, and ℟. And let my cry come unto thee.'))
JUBE = [('⟦c⟧' + V + 'Jube domne benedícere.', '⟦c⟧' + V + 'Pray, sir, a blessing.'),
        ('⟦a⟧' + V + 'Jube Dómine benedícere.', '⟦a⟧' + V + 'Grant, Lord, a blessing.')]
# the blessing before the lesson of the Rule at the Pretiosa: "Postea dicto Jube Domne benedícere, si de Evangelio ... ¶ Si vero de Regula seu de Constitutionibus, detur Benedictio:
# Reguláribus disciplínis ínstruat nos Magíster cæléstis. ℟. Amen." (p. 21, pdf 99); "¶ Jube domne benedícere omnibus semper præmittitur Benedictionibus." (p. 390, pdf 468);
# Cæremoniale, n. 295: "the Blessing is asked with Jube Domne". The builders gave it as a rubric or as bare words, and without the Jube
RULE_BL = 'Reguláribus disciplínis ínstruat nos Magíster cæléstis.'
RULE_CITE = 'the blessing before it: "Postea dicto Jube Domne benedícere ... ¶ Si vero de Regula seu de Constitutionibus, detur Benedictio: Reguláribus disciplínis ínstruat nos Magíster cæléstis. ℟. Amen." (p. 21, pdf 99, read on the page image); "Jube domne benedícere" before every blessing (p. 390, pdf 468)'
def rule_blessing(L):
    """the rubrics, the Jube domne, the blessing and Amen, or None"""
    T = [re.sub(r'^⟦\w*⟧', '', a) for a, _ in L]; k = next((i for i, t in enumerate(T) if t.startswith('<n>¶ Si vero de Regula seu de Constitutionibus, detur Benedictio:')), None)
    if k is None or RULE_BL not in ' '.join(T[k:]) or not all(t.startswith('<n>') for t in T[:k]): return None
    rub = [x if x[0].startswith('⟦') else fl('f', x) for x in L[:k]] + [fl('f', (n_('¶ Si vero de Regula seu de Constitutionibus, detur Benedictio:'), n_('¶ But if the reading is from the Rule or from the Constitutions, the Blessing is given:')))]
    return rub + JUBE + [('<r>Benedictio.</r> ' + RULE_BL, '<r>Blessing.</r> May the heavenly Master instruct us in the disciplines of the Rule.'), AM]
def no_gloria(L):
    """the canticle Benedícite has no Glória Patri: "¶ Hic non dicitur Glória Patri, neque Amen." (p. 12, pdf 88, under Dan. 3, 57-88 et 56); its last verses are "Benedicámus Patrem et
    Fílium cum Sancto Spíritu" and "Benedíctus es". The canticle Dan. 3, 52-57 (pp. 16-17, pdf 94-95) keeps it"""
    N = []; dan = False
    for a, e in L:
        if a == '<r>Dan. 3, 57-88 et 56</r>': dan = True
        elif dan and re.match(r'^(?:gloria patri et filio et spiritui sancto|sicut erat in principio)\b', plain(a)): continue
        elif a.startswith('<r>Psalmus'): dan = False
        N.append((a, e))
    return N
FIG1 = re.compile(r'(?<![A-Za-z])((?:Lib|Hom|Homil|Homilia|Homilía|Serm|Tract|Epist|cap|Cap|c|C|Thren)\.?|\(|anno \d{4}\.) (II|I)(?![A-Za-z])|(?<=^<r>\()(I)(?= in Evang)')
def figures(C):
    """the book's figure 1 has the form of a small capital I ("Lib. ı Comm. in Matth.", "Homil. ıı in Evang."), read by the machine as the Roman I and II: 1 and 11, in the sources of
    the Homilies and the chapters (seen on the page images of 27 places 22 Dec 2026, as pdf 568, 1866, 2007, 2023, 1018, 1322; the English had "Homily 2" and "chapter 2" for the eleventh; gate54)"""
    f = lambda m: '1' if m.group(3) else m.group(1) + ' ' + {'I': '1', 'II': '11'}[m.group(2)]
    for L, cite in C:
        for k, (a, e) in enumerate(L):
            if not re.match(r'^(?:⟦\w*⟧)?<r>[^<]*</r>$', a): continue
            x = re.sub(r'(?<=<r>Canticum Zachariæ\. Luc\. |>Canticum B\. Mariæ V\. Lucæ )I(?=</r>)', '1', FIG1.sub(f, a))          # "Canticum Zachariæ. Luc. 1", "Canticum B. Mariæ V. Lucæ 1" (pp. 72, 44, pdf 150, 122, page images 22 Dec 2026)
            if x == a: continue
            if '11' in x and '11' not in a: e = re.sub(r'\b([Hh]omily|[Cc]hapter) (?:2|II)\b', r'\1 11', e)
            L[k] = (x, e)
def one_reprise(C):
    """the last responsory is begun again once, not twice. Outside Passiontide the cue after the last half ("— Glória. — Ecce vox. R. Ubi est Abel.", p. 435, pdf 513) is
    that repetition: "¶ Non dicatur Te Deum, usque ad Pascha, exceptis festis Duplicibus, et supra: sed ix. Responsorium repetatur usque ad V. exclusive" (ibid.); "¶ Non
    dicitur Te Deum, per totum Adventum ...; sed nonum R. usque ad V. exclusive in omnibus Dominicis repetatur" (p. 213, pdf 291): it stands under that rubric, so the
    responsory itself ends with the half after the Glória Patri. And as the third of a feria, or of the I Nocturn of a feast, it is not begun again: "Cum de Feria, vel
    Vigilia communi aut festo trium Lectionum agitur, nunquam dicitur Te Deum, nec ultimum R. resumitur" (p. 399, pdf 477). All read on the page images
    22 Dec 2026. In Passiontide the whole responsory is said in place of the Glória Patri (p. 510, pdf 588): left as printed"""
    w = lambda x: re.sub(r'\s*\*\s*', ' ', re.sub(r'^⟦\w*⟧', '', x)).strip()
    for i, (L, cite) in enumerate(C):
        m = re.match(r'^<h>Responsorium (\w+)</h>', L[0][0]) if L else None
        if not m: continue
        r = [k for k, x in enumerate(L) if x[0].startswith(R)]
        if len(r) < 2 or r[-1] != len(L) - 1 or w(L[r[-1]][0]) != w(L[r[0]][0]) or not any(x[0].startswith(V + 'Glória Patri') for x in L): continue
        nx = C[i + 1][0] if i + 1 < len(C) else []
        if m.group(1) in ('iij', 'vj') or any(x[0].startswith(R) and w(x[0]) == w(L[r[0]][0]) for x in nx): C[i][0] = L[:-1]
    return C
LENTV = ('Hac die et deinceps usque ad Sabbatum sanctum inclusive dicantur Vesperæ ante prandium, exceptis Dominicis diebus.', 'On this day, and from now on until Holy Saturday inclusive, Vespers are said before the midday meal, except on Sundays.')
def lent_vespers(C, date):
    """the rubric printed before the Vespers of Ash Wednesday (p. 459, pdf 537, read on the page image 22 Dec 2026), shown with Full rubrics at the beginning of the Vespers of every weekday to
    Holy Saturday; after the first day without its opening words "Hac die et deinceps" """
    d = datetime.date.fromisoformat(date); f = (d - easter(d.year)).days
    if not -46 <= f <= -1 or d.weekday() == 6 or not C or not C[0][0]: return
    la, en = LENTV if f == -46 else ('Usque ad Sabbatum sanctum inclusive dicantur Vesperæ ante prandium, exceptis Dominicis diebus.', 'Until Holy Saturday inclusive, Vespers are said before the midday meal, except on Sundays.')
    C[0][0].insert(1 if C[0][0][0][0].startswith('<h>') else 0, fl('f', (n_(la), n_(en))))
CONF_P = ('Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et vobis Fratres: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor vos oráre pro me.',
          'I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to you, brethren, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech you to pray for me.')
MIS_T = ('Misereátur tui omnípotens Deus, et dimíttat tibi ómnia peccáta tua: líberet te ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat te ad vitam ætérnam.',
         'May almighty God have mercy upon thee, forgive thee all thy sins, deliver thee from all evil, save and confirm thee in every good work, and bring thee to life everlasting.')
CONF_C = ('Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et tibi Pater: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor te oráre pro me.',
          'I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to thee, Father, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech thee to pray for me.')
MIS_V = ('Misereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam.',
         'May almighty God have mercy upon you, forgive you all your sins, deliver you from all evil, save and confirm you in every good work, and bring you to life everlasting.')
CONF_S = ('Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro et ómnibus Sanctis: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor beátam Maríam semper Vírginem, et beátum Domínicum Patrem nostrum, et omnes Sanctos oráre pro me.',
          'I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, and to all the Saints, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech blessed Mary ever Virgin, and blessed Dominic our Father, and all the Saints to pray for me.')
MIS_M = ('Misereátur mei omnípotens Deus, et dimíttat mihi ómnia peccáta mea: líberet me ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat me ad vitam ætérnam. Amen.',
         'May almighty God have mercy upon me, forgive me all my sins, deliver me from all evil, save and confirm me in every good work, and bring me to life everlasting. Amen.')
def fl(f, p): return ('⟦%s⟧%s' % (f, p[0]), '⟦%s⟧%s' % (f, p[1]))
BEN_COMPL = ('<r>Benedictio.</r> Noctem quiétam et finem perféctum tríbuat nobis omnípotens et miséricors Dóminus.', '<r>Blessing.</r> May the almighty and merciful Lord grant us a quiet night and a perfect end.')
LES_COMPL = ('Fratres: Sóbrii estóte, et vigiláte: quia adversárius vester diábolus tamquam leo rúgiens círcuit, quærens quem dévoret: cui resístite fortes in fide. Tu autem Dómine miserére nostri.', PREP)
def confiteor():
    """the Confíteor of Prime and Compline: in choir (Prelate and Choir), or alone"""
    c = [(n_('Prælatus:'), n_('The Prelate:')), CONF_P, (n_('Chorus:'), n_('The Choir:')), MIS_T, (n_('Prælatus:'), n_('The Prelate:')), ('Amen.', 'Amen.'),
         (n_('Chorus:'), n_('The Choir:')), CONF_C, (n_('Prælatus:'), n_('The Prelate:')), MIS_V, AM]
    return [fl('c', x) for x in c] + [fl('a', CONF_S), fl('a', MIS_M)]
GLORIA = ('Glória Patri, et Fílio, et Spirítui Sancto.', 'Glory be to the Father, and to the Son, and to the Holy Ghost.')
SICUT = ('Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.', 'As it was in the beginning, is now, and ever shall be, world without end. Amen.')
PN = (n_('Pater noster, secreto.'), n_('Our Father, silently.'))
PNC = (n_('Pater noster, et Credo in Deum, secreto.'), n_('Our Father and I believe in God, silently.'))
KYRIE = ('Kyrie eléison. Christe eléison. Kyrie eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.')
NENOS = [(V + 'Et ne nos indúcas in tentatiónem.', V + 'And lead us not into temptation.'), (R + 'Sed líbera nos a malo.', R + 'But deliver us from evil.')]
CREDO = [(n_('Credo in Deum, secreto; deinde alte:'), n_('I believe in God, silently; then aloud:')), (V + 'Carnis resurrectiónem.', V + 'The resurrection of the body.'), (R + 'Vitam ætérnam. Amen.', R + 'And life everlasting. Amen.')]
OREMUS = ('Orémus.', 'Let us pray.')
ADJ = [(V + 'Adjutórium nostrum in nómine Dómini.', V + 'Our help is ✠ in the name of the Lord.'), (R + 'Qui fecit cælum et terram.', R + 'Who made heaven and earth.')]
BEN_DOM = [(V + 'Benedicámus Dómino.', V + 'Let us bless the Lord.'), (R + 'Deo grátias.', R + 'Thanks be to God.')]
FIDEL = [(V + 'Fidélium ánimæ per misericórdiam Dei requiéscant in pace.', V + 'May the souls of the faithful, through the mercy of God, rest in peace.'), AM]
DEUS = [(V + 'Deus in adjutórium meum inténde.', V + 'O God, ✠ come to my assistance.'), (R + 'Dómine ad adjuvándum me festína.', R + 'O Lord, make haste to help me.')]

# ------------------------------------------------------------------ the endings of the prayers, pp. [53]-[54], 386
def ending(kind, long_, ejusdem):
    e = 'ejúsdem ' if ejusdem else ''; ee = 'the same Holy Ghost' if ejusdem else 'the Holy Ghost'; ey = 'the same Holy Spirit' if ejusdem else 'the Holy Spirit'
    U = 'in unitáte %sSpíritus Sancti Deus, per ómnia sæcula sæculórum.' % e
    T = 'in the unity of %s, God, world without end.' % ee; Y = 'in the unity of %s, God, forever and ever.' % ey
    if kind == 'per':
        return (('Per Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat ' + U, 'Through our Lord Jesus Christ thy Son, who liveth and reigneth with thee ' + T, 'Through our Lord Jesus Christ, Your Son, who lives and reigns with You ' + Y)
                if long_ else ('Per Christum Dóminum nostrum.', 'Through Christ our Lord.', 'Through Christ our Lord.'))
    if kind == 'eum':
        return (('Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat ' + U, 'Through the same our Lord Jesus Christ thy Son, who liveth and reigneth with thee ' + T, 'Through the same our Lord Jesus Christ, Your Son, who lives and reigns with You ' + Y)
                if long_ else ('Per eúmdem Christum Dóminum nostrum.', 'Through the same Christ our Lord.', 'Through the same Christ our Lord.'))
    if kind == 'tecum':
        return (('Qui tecum vivit et regnat ' + U, 'Who liveth and reigneth with thee ' + T, 'Who lives and reigns with You ' + Y)
                if long_ else ('Qui tecum vivit et regnat per ómnia sæcula sæculórum.', 'Who liveth and reigneth with thee for ever and ever.', 'Who lives and reigns with You forever and ever.'))
    if kind == 'vivis':
        return (('Qui vivis et regnas cum Deo Patre ' + U, 'Who livest and reignest with God the Father ' + T, 'Who live and reign with God the Father ' + Y)
                if long_ else ('Qui vivis et regnas per ómnia sæcula sæculórum.', 'Who livest and reignest for ever and ever.', 'Who live and reign forever and ever.'))
EJ = r'(?: ?(?:\.{2,}|…|,)? ?in unitáte e[ij]úsdem(?: Spíritus [Ss]ancti)?(?: Deus)?(?:\.{2,}|…)?)?'
END = [('eum', re.compile(r'(?<=[.:;,!?] )[Pp]er e[úu][mn]dem(?: Christum)?(?: Dóminum)?(?: nostrum)?(?: Jesum Christum)?(%s)[.… ]*$' % EJ)),
       ('per', re.compile(r'(?<=[.:;,!?] )[Pp]er(?: Christum)?(?: D[óo]minum)?(?: nostrum)?(?: Jesum Christum Fílium tuum,? qui tecum(?: vivit(?: et regnat)?)?)?(%s)[.… ]*$' % EJ)),
       ('per', re.compile(r'(?<=[.:;,!?] )[Pp]er Christum[.… ]*()$')),
       ('tecum', re.compile(r'(?<=[.:;,!?] )[Qq]ui tecum(?: vivit)?(?: et regnat)?(%s)[.… ]*$' % EJ)),
       ('vivis', re.compile(r'(?<=[.:;,!?] )[Qq]ui vivis(?: et regnas)?(?: cum (?:eódem )?(?:Deo )?Patre)?(%s)[.… ]*$' % EJ))]
EN_END = re.compile(r'(?:(?<=[.:;,!?] )|^)(?:[Tt]hrough (?:the same )?(?:Jesus )?(?:Christ)?(?:(?:the same )?(?:our )?Lord)?(?:our Lord)?(?: Jesus Christ)?(?:,? (?:[Tt]hy|Your) Son)?(?:,? who .{0,70})?|[Ww]ho (?:liv|li)e?(?:e|s|eth|est)? ?(?:and reign\w*)?(?: with (?:You|[Tt]hee|God the Father|the same.{0,20}))?.{0,60})[.… ]*$')
FULL = re.compile(r'per ómnia sæcula sæculórum[.,]?$|Christum Dóminum nostrum\.$|Christus Dóminus noster\.$')
def lower_after(body, end):
    """after a colon or a comma the ending begins with a small letter, as the book prints in the line (: Per / , qui)"""
    return body + ' ' + end
def ended(la, en, long_):
    """a prayer with its ending in full; None when the line has no ending the book only begins"""
    m = re.search(r'(Dóminum nostrum Jesum Christum Fílium tuum,|Dóminus noster Jesus Christus Fílius tuus,|J[eé]sum Christum Fílium tuum Dóminum nostrum,) qui tecum vivit(?: et regnat)?(%s)[.… ]*$' % EJ, la)
    if m:
        ej = 'úsdem' in (m.group(2) or '')
        if long_: L = la[:m.start()] + m.group(1) + ' ' + ending('tecum', True, ej)[0].replace('Qui', 'qui', 1)
        else: L = la[:m.start()] + {'Dóminus noster Jesus Christus Fílius tuus,': 'Christus Dóminus noster.'}.get(m.group(1), 'Christum Dóminum nostrum.')
        if PREP in en: E = en
        else:
            you = not re.search(r'\b(?:thy|thee|thou)\b', en, re.I)
            mm = re.search(r'(our Lord Jesus Christ,? (?:[Tt]hy|Your) Son,?|(?:the same )?Lord Jesus Christ,? (?:[Tt]hy|Your) Son,?) who .*$', en)
            x = ending('tecum', True, ej)[2 if you else 1].replace('Who', 'who', 1)
            E = (en[:mm.start()] + mm.group(1).rstrip(',') + ', ' + x if long_ else en[:mm.start()] + 'Christ our Lord.') if mm else PREP
        return L, E
    m = re.search(r'Dóminum nostrum\.$', la)
    if m and not re.search(r'Christum Dóminum nostrum\.$', la): return ended(la[:m.start()] + 'Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit.', re.sub(r'our Lord\.$', 'our Lord Jesus Christ, Your Son, who lives with You.', en), long_)
    for kind, rx in END:
        m = rx.search(la)
        if not m: continue
        if kind == 'per' and re.search(r'Per Christum D[óo]minum nostrum\.$', la): long_ = False           # printed in full, the short form
        x = ending(kind, long_, 'úsdem' in (m.group(1) or ''))
        L = la[:m.start()] + x[0]
        if PREP in en: return L, en
        you = not re.search(r'\b(?:thy|thee|thou|thine)\b', en, re.I)
        mm = EN_END.search(en)
        body = en[:mm.start()] if mm else en.rstrip() + ' '
        e = x[2 if you else 1]
        if re.search(r'[,;:] ?$', body): e = e[0].lower() + e[1:]
        return L, body + e
    return None

# ------------------------------------------------------------------ lines
REGULA = {}
RUB_KEEP = re.compile(r'^(?:Hic genuflect|Hic n(?:on|unquam) dicitur Glória|Ad duos priores versus|Pater noster,? (?:et Credo in Deum, )?secreto|Orémus|Non fiant Prostr|Non dicantur Preces\.|Non fiat aliqua Memoria\.)')
# the days whose rubrics are themselves the Office (the Triduum, Easter and its week, All Souls): shown, without the page numbers
RUB_DAYS = re.compile(r'^Feria V in C[eæ]na|Parasceve|Sabbat\w+ Sanct|Dominica Resurrectionis|infra (?:Hebdomadam|Octavam) Pasch|Commemoratio\w* Omnium Fidelium', re.I)
BOOKS = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Ex': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Jos': 'Josue', 'Judic': 'Judges', 'Jud': 'Jude', 'Reg': 'Kings', 'Par': 'Paralipomenon', 'Tob': 'Tobias', 'Job': 'Job', 'Ps': 'Psalm', 'Prov': 'Proverbs', 'Eccle': 'Ecclesiastes', 'Cant': 'Canticle of Canticles', 'Sap': 'Wisdom', 'Eccli': 'Ecclesiasticus', 'Is': 'Isaias', 'Isa': 'Isaias', 'Jer': 'Jeremias', 'Thren': 'Lamentations', 'Bar': 'Baruch', 'Ezech': 'Ezechiel', 'Dan': 'Daniel', 'Osee': 'Osee', 'Joel': 'Joel', 'Amos': 'Amos', 'Jon': 'Jonas', 'Mich': 'Micheas', 'Hab': 'Habacuc', 'Habac': 'Habacuc', 'Soph': 'Sophonias', 'Zach': 'Zacharias', 'Mal': 'Malachias', 'Malach': 'Malachias', 'Mach': 'Machabees', 'Matth': 'Matthew', 'Marc': 'Mark', 'Luc': 'Luke', 'Joan': 'John', 'Act': 'Acts', 'Rom': 'Romans', 'Cor': 'Corinthians', 'Gal': 'Galatians', 'Ephes': 'Ephesians', 'Eph': 'Ephesians', 'Philipp': 'Philippians', 'Phil': 'Philippians', 'Colos': 'Colossians', 'Coloss': 'Colossians', 'Col': 'Colossians', 'Thess': 'Thessalonians', 'Tim': 'Timothy', 'Tit': 'Titus', 'Hebr': 'Hebrews', 'Heb': 'Hebrews', 'Jac': 'James', 'Petr': 'Peter', 'Petri': 'Peter', 'Apoc': 'Apocalypse', 'Judith': 'Judith', 'Esth': 'Esther', 'Agg': 'Aggeus', 'Abd': 'Abdias', 'Esdr': 'Esdras', 'Ruth': 'Ruth', 'Nah': 'Nahum'}
REF = re.compile(r'^((?:I{1,3}|[1-4]) )?([A-Z][a-z]+)\.? ((?:\d+|[IVXLivxl]+)(?:[^A-Za-z]*(?:et [^A-Za-z]*)?)?)\.?$')
LABEL = {'Canticum Zachariæ. Luc. I': 'Canticle of Zachary. Luke 1', 'Canticum B. Mariæ V. Lucæ I': 'Canticle of the Blessed Virgin Mary. Luke 1', 'Canticum Simeonis. Luc. 2': 'Canticle of Simeon. Luke 2', 'Canticum trium Puerorum': 'Canticle of the three Children', 'Canticum Habacuc': 'Canticle of Habacuc', 'Canticum Moysis. Deut. 32, 1-43': 'Canticle of Moses. Deuteronomy 32, 1-43', 'Canticum Moysis': 'Canticle of Moses', 'Canticum Isaiæ': 'Canticle of Isaias', 'Canticum Ezechiæ': 'Canticle of Ezechias', 'Canticum Judith. Judith 16, 15-21': 'Canticle of Judith. Judith 16, 15-21', 'Canticum Annæ': 'Canticle of Anna', 'Canticum Tobiæ': 'Canticle of Tobias', 'Canticum David': 'Canticle of David', 'Canticum: Nunc dimittis': 'Canticle: Nunc dimittis', 'Canticum: Benedictus': 'Canticle: Benedictus', 'Canticum: Magnificat': 'Canticle: Magnificat',
         'Exodi 23': 'Exodus 23', 'Ezechiel. 44': 'Ezechiel 44', 'Osee 2': 'Osee 2', 'Joel 2': 'Joel 2', 'Baruch 5': 'Baruch 5', 'Symbolum Athanasianum': 'The Athanasian Creed', 'Incipit Lamentátio Jeremíæ Prophétæ': 'Here beginneth the Lamentation of Jeremias the Prophet', 'De Lamentatióne Jeremíæ Prophétæ': 'From the Lamentation of Jeremias the Prophet', 'Orátio Jeremíæ Prophétæ': 'The Prayer of Jeremias the Prophet', 'Ex Tractátu sancti Augustíni Epíscopi super Psalmos': 'From the Treatise of Saint Augustine, Bishop, on the Psalms', 'Sermo sancti Leónis Papæ (Serm. 8 et 10 de Pass.)': 'Sermon of Saint Leo, Pope (Sermons 8 and 10 on the Passion)', 'Secúndum Matthæum Cap. 28': 'According to Matthew, Chapter 28', '1 Petri 5': '1 Peter 5'}
LABEL.update(json.load(open(os.path.join(HERE, 'fix', 'titles_en.json'), encoding='utf-8')))          # the headings of the Memoriae and the sources of the lessons
def ref_en(t):
    """a Scripture reference in English, from its own book and numbers (never from another reference's English)"""
    if t in LABEL: return LABEL[t]
    m = re.match(r'^[Cc]ap\.? ?(\d+) et (?:cap\. )?(\d+)\.?$', t)
    if m: return 'Chapters %s and %s' % m.groups()
    m = re.match(r'^[Cc]ap\.? ?(\d+|[IVXL]+)\.?$', t)
    if m: return 'Chapter ' + m.group(1)
    m = re.match(r'^(Psalmus|Canticum) (\d+.*)$', t)
    if m and m.group(1) == 'Psalmus': return 'Psalm ' + re.sub(r'\bi*j\b|\bvi*j\b', lambda x: x.group(0).replace('j', 'i'), m.group(2))
    m = REF.match(t)
    if m and m.group(2) in BOOKS: return (m.group(1) or '') + BOOKS[m.group(2)] + ' ' + m.group(3).replace('et', 'and').strip()
    return None

VRSPLIT = re.compile(r'(?:(?<=[.:!?])|(?<=tuas)) (?=[VR]\. ?[A-ZÆŒÁÉÍÓÚa-z])')
def split_vr(la, en):
    """a line "V. … R. …" of the book in two, each with its sign"""
    if la.startswith('<') and not re.match(r'^<r>[℣℟]', la): return [(la, en)]
    A = VRSPLIT.split(la)
    if len(A) == 1 and not re.match(r'^[VR]\. ', la): return [(la, en)]
    B = re.split(r'(?<=[.:!?,]) (?=[VR]\. ?[A-Z])', en)
    sg = lambda s: re.sub(r'^([VR])\. ?', lambda m: {'V': V, 'R': R}[m.group(1)], s)
    if PREP in en and len(B) != len(A): B = [re.sub(r'^<r>[℣℟]\.</r> ', '', en)] * len(A); return [(sg(a), (re.match(r'^(<r>[℣℟]\.</r> )?', sg(a)).group(1) or '') + PREP) for a in A]
    if len(A) != len(B): return [(sg(a), (re.match(r'^(<r>[℣℟]\.</r> )?', sg(a)).group(1) or '') + (B[0] if i == 0 else PREP)) for i, a in enumerate(A)]
    return [(sg(a), sg(b)) for a, b in zip(A, B)]

# words of the next piece that the reader joined to a line; they stand in their own place already, or are the book's own note
CUT = [(re.compile(r'^(<r>℟\.</r> Allelúia\.) Dicitur Canticum Te Deum\.$'), ''),
       (re.compile(r'^(<r>℟\.</r> Allelúia, allelúia\.) Ante I\. laudes V\. Emítte Spíritum tuum, et creabúntur, allelúia\.$'), 'next'),
       (re.compile(r'^(<r>℟\.</r> Accípite, et comédite\.) Ex Epístola sancti Cypriáni Epíscopi et Mártyris ad Cæcílium\.$'), ''),
       (re.compile(r'^(.* Per eúmdem Dóminum\.) Aliæ Memoriæ non fiant\.$'), '<n>Aliæ Memoriæ non fiant.</n>'),
       (re.compile(r'^(<r>℟\.</r> Quando cæli), usque ad Dum véneris,? exclusive\.$'), 'libera')]
def cut(L):
    out = []; skip = False
    for a, e in L:
        if skip: skip = False; continue
        for rx, what in CUT:
            m = rx.match(a)
            if not m: continue
            a = m.group(1); e = re.sub(r' (?:No other Commemorations are made|Before).*$', '', e)
            if what == 'next': skip = True
            if what == 'libera': a = R + 'Quando cæli movéndi sunt, et terra.'
            if what.startswith('<n>'): out.append((a, e)); a, e = what, '<n>No other Commemorations are made.</n>'
        out.append((a, e))
    return out

# ------------------------------------------------------------------ responsories
def words(s): return plain(s).split()
def from_cue(resp, cue):
    """the words of the responsory from the cue on: the cue stands at its beginning, at the star or at a capital after it.
    Returns (text, 'all' | 'star' | 'part')"""
    c = words(cue.replace('...', ''))
    if not c: return None
    toks = [m for m in re.finditer(r'[^\s]+', resp)]
    W = [(words(t.group(0)), t.start()) for t in toks if words(t.group(0))]
    flat = [(w, p) for ws, p in W for w in ws]
    star = resp.find(' * ')
    hits = [i for i in range(len(flat) - len(c) + 1) if [w for w, _ in flat[i:i + len(c)]] == c]
    if not hits and len(c) > 1 and len(c[-1]) > 2:      # the cue's last word may be cut short
        hits = [i for i in range(len(flat) - len(c) + 1) if [w for w, _ in flat[i:i + len(c) - 1]] == c[:-1] and flat[i + len(c) - 1][0].startswith(c[-1])]
    if not hits and len(c) > 1:                        # a letter apart ("inextinguíbile", "inexstinguíbile")
        import difflib
        for i in range(len(flat) - len(c) + 1):
            if flat[i][0] == c[0] and difflib.SequenceMatcher(None, ' '.join(w for w, _ in flat[i:i + len(c)]), ' '.join(c)).ratio() > .9: hits = [i]; break
    if not hits: return None
    def rank(i):
        p = flat[i][1]
        if star >= 0 and p == star + 3: return 0
        if i == 0: return 1
        if p > star and resp[p:p + 1].isupper(): return 2
        return 3 if p > star else 4
    hits.sort(key=lambda i: (rank(i), -i)); i = hits[0]; p = flat[i][1]
    if i == 0: return resp, 'all'
    return resp[p:], 'star' if star >= 0 and p == star + 3 else 'part'
def cap(s): return s[:1].upper() + s[1:]
NOTE = []
VR_RUB = re.compile(r'(?<!M\. )(?<!Mariæ )(?<!Mary )\b([VR])\. (?=[A-ZÆÓÁ])')
GPC = r'^Gl[oó]ria(?: Patri)?(?:,? et Fílio,? et Sp[ií]r[ií]tui [Ss]ancto)?\.?$'
CUES = re.compile(r'(?<=[.!?:;,]) (?=[A-ZÆŒÁÉÍÓÚ])')
def responsory(L):
    """L: the pairs of one responsory, from its ℟. to its end (the repetitions as cues). Gives the pairs with every repetition in
    full, or None when a cue is not found in the responsory"""
    strip = lambda s: re.sub(r'^<r>[℣℟]\.(?:br\.)?</r> ?', '', s).strip()
    la0, en0 = L[0]; la0 = strip(la0); en0 = strip(en0)
    items = []                                                     # (sign, la, en)
    # the line of the ℟.: the responsory, then perhaps its first words again ("Amávit eum."), ℣., "Glória." on the same line
    m = re.match(r'^(.*? \* .*?[.!?])(?: ([A-ZÆŒÁÉÍÓÚ].*))?$', la0)
    if ' * ' not in la0: return None
    body, rest = la0, ''
    # the repetition printed on the line of the ℟. is the one that repeats its first words
    first = words(la0)[:2]
    for x in re.finditer(r'(?<=[.!?]) (?=[A-ZÆŒÁÉÍÓÚ])', la0):
        tail = la0[x.end():]
        if x.start() > la0.find(' * ') + 3 and words(tail)[:len(first[:1])] == first[:1] and from_cue(la0[:x.start()], re.split(r'(?<=[.!?]) ', tail)[0]):
            body, rest = la0[:x.start()], tail; break
    ebody, erest = en0, ''
    if rest:
        # the English line: the responsory ends where its own first words come back
        k = len(re.split(r'(?<=[.!?]) (?=[A-ZÆŒÁÉÍÓÚ])', rest))
        P = re.split(r'(?<=[.!?]) (?=[A-Z])', en0)
        if PREP not in en0 and len(P) > k: ebody, erest = ' '.join(P[:-k]), ' '.join(P[-k:])
        elif PREP not in en0: ebody, erest = en0, ''
    seq = []
    def cues(s, e):
        P = [p for p in re.split(r'(?<=[.!?:]) (?=[A-ZÆŒÁÉÍÓÚ])', s) if p.strip()]
        Q = [p for p in re.split(r'(?<=[.!?:]) (?=[A-Z])', e) if p.strip()]
        return P, (Q if len(Q) == len(P) else [''] * len(P))
    if rest:
        P, Q = cues(rest, erest)
        for p, q in zip(P, Q): seq.append(('cue', p, q))
    for la, en in L[1:]:
        s = re.match(r'^<r>([℣℟])', la)
        if not s:
            if la.startswith('<n>') or la.startswith('⟦'): seq.append(('rub', la, en)); continue
            return None
        a, e = strip(la), strip(en)
        if re.match(GPC, a): seq.append(('gp', a, e)); continue
        a = re.sub(r'(^|(?<=[.!?]) )— ', r'\1', a); e = re.sub(r'(^|(?<=[.!?]) )— ', r'\1', e)
        if s.group(1) == '℟' and from_cue(body, a): seq.append(('cue', a, e)); continue
        if s.group(1) == '℟':                                       # more than one cue on the line ("Dum paris. Glória. Cantant cæli.")
            P, Q = cues(a, e)
            if all(re.match(GPC, p) or from_cue(body, p) for p in P):
                seq += [('gp' if re.match(r'^Gl[oó]ria', p) else 'cue', p, q) for p, q in zip(P, Q)]; continue
        if Y54 and s.group(1) == '℟' and seq and seq[-1][0] == 'v' and any(t == 'cue' for t, _, _ in seq): seq.append(('ans', a, e)); continue          # the ℟. of a versicle after the responsory: "V. Dícite in natiónibus, allelúia. R. Quia Dóminus regnávit a ligno, allelúia." (p. 598, pdf 676; 28-30 March 2027; rub54 no. 27)
        if s.group(1) == '℟':
            NOTE.append(('R-V', a[:120]))
            if len(words(a)) < 5 or 'usque ad' in a: return None
        # a ℣.: its verse, and the cues printed after it on the same line. A comma before the Allelúia repeated ("V. Mémores erunt nóminis tui Dómine,
        # Allelúia. Glória. Constítues eos.", St John at Sext, p. 284, pdf 362) for the stop it has everywhere else ("verba eórum. Allelúia. Glória.", p. 283)
        if Y54 and ' * Allelúia, allelúia' in body: a = re.sub(r', Allelúia\. (?=Glória\b)', '. Allelúia. ', a); e = re.sub(r', Alleluia\. (?=Glory\b)', '. Alleluia. ', e)
        P, Q = cues(a, e); k = len(P); tail = []
        while k > 1:
            p = P[k - 1]
            if re.match(GPC, p): tail.insert(0, ('gp', p, Q[k - 1])); k -= 1; continue
            # words after a colon belong to the verse unless they are the very words of the responsory: "Sub throno Dei Sancti clamant: Víndica Dómine
            # sánguinem nostrum. — Qui effúsus est." (28 Dec., R. vij, p. 293, pdf 371) is no cue of "Víndica Dómine sánguinem Sanctórum tuórum"
            if Y54 and P[k - 2].endswith(':') and ' %s ' % ' '.join(words(p)) not in ' %s ' % ' '.join(words(body)): break
            if len(words(p)) <= 12 and from_cue(body, p): tail.insert(0, ('cue', p, Q[k - 1])); k -= 1; continue
            break
        if tail:
            ev = ' '.join(Q[:k]) if Q[0] else ''
            if not ev and PREP not in e:
                g = re.search(r' Glory be\.?(?: |$)', e)
                if g:
                    e = e[:g.start()]; z = re.split(r'(?<=[.!?,:]) (?=[A-Z])', e)
                    if len(z) > 1 and any(t[0] == 'cue' for t in tail) and len(words(z[-1])) <= 8: e = ' '.join(z[:-1])
                    ev = e.rstrip(',') if not e.endswith(',') else e[:-1] + '.'
                E = re.split(r'(?<=[.!?:]) (?=[A-Z])', e); ev = ev or ' '.join(E[:-len(tail)]) if len(E) > len(tail) else e
            seq.append(('v', ' '.join(P[:k]), ev or PREP)); seq += tail
        else: seq.append(('v', a, e))
    star = body.find(' * ')
    # the English star: where the English has it, else where its cue for the Latin star begins
    if PREP not in ebody and ' * ' not in ebody:
        for t, p, q in seq:
            if t == 'cue' and q and PREP not in q:
                f = from_cue(body, p)
                g = f and f[1] == 'star' and from_cue(ebody, q)
                if g and g[1] != 'all': ebody = ebody[:len(ebody) - len(g[0])].rstrip() + ' * ' + g[0]; break
    if PREP not in ebody and ' * ' not in ebody:                    # else at the stop nearest to the Latin star, before a capital if there is one
        C = [(m.end(), bool(re.match('[A-Z]', ebody[m.end():]))) for m in re.finditer(r'[,;:.] ', ebody)]
        if C:
            want = star / len(body) * len(ebody); k = min(C, key=lambda x: (0 if x[1] else 25) + abs(x[0] - want))[0]
            ebody = ebody[:k].rstrip() + ' * ' + ebody[k:]
    out = [(R + body, R + ebody)]
    for t, p, q in seq:
        if t == 'rub': out.append((p, q)); continue
        if t == 'gp': out.append((V + GLORIA[0], V + GLORIA[1])); continue
        if t == 'v': out.append((V + p, V + (q or PREP))); continue
        if t == 'ans': out.append((R + p, R + (q or PREP))); continue
        f = from_cue(body, p)
        if not f: return None
        if PREP in ebody: e = PREP
        elif f[1] == 'all': e = ebody
        elif f[1] == 'star': e = ebody[ebody.find(' * ') + 3:] if ' * ' in ebody else PREP
        else:
            g = q and from_cue(ebody, q); e = g[0] if g else (q if q and PREP not in q and not q.endswith('...') else PREP)
        out.append((R + cap(f[0]), R + (e if e == PREP else cap(e))))
    return out

# ------------------------------------------------------------------ hymns
EN_HY = {}
def en_split(en, parts):
    """the English of a run of verses divided among its strophes, at the stops, by the length of the Latin"""
    if len(parts) == 1: return [en]
    if PREP in en and len(plain(en)) < 30: return [PREP] * len(parts)
    cuts = [m.end() for m in re.finditer(r'[.!?;:,]["”]? ', en)]
    tot = sum(len(p) for p in parts); acc = 0; out = []; last = 0
    for p in parts[:-1]:
        acc += len(p); want = acc / tot * len(en)
        c = [x for x in cuts if x > last]
        if not c: return None
        k = min(c, key=lambda x: abs(x - want) + (0 if en[x - 2] in '.!?' else 12 if en[x - 2] in ';:' else 40))
        out.append(en[last:k].strip()); last = k
    out.append(en[last:].strip())
    return [cap(x) for x in out]
def hymn(L, warn):
    """the hymn's pairs (runs of verses), one pair a strophe, its verses parted by <br>, an empty line between the strophes"""
    L = [x for x in L if x[0].strip()]
    rub = [x for x in L if re.match(r'^(?:⟦\w*⟧)?<n>', x[0])]
    T = [x for x in L if x not in rub]
    if not T: return L
    full = ' '.join(re.sub(r'<br> ?', ' ', a) for a, _ in T)
    s = hymn24.split(full, stops=Y54)
    if not s or s[2] > 5: warn('HYMN', full[:60]); return L
    S = s[0]; amen = None
    if S[-1] in (['Amen.'], ['Amen']): amen = S.pop()
    # where each run ends, in letters
    N = lambda x: len(re.sub(r'[^a-z]', '', plain(x)))
    ends = []; c = 0
    for a, e in T: c += N(a); ends.append(c)
    sc = []; c = 0
    for st in S: c += N(' '.join(st)); sc.append(c)
    out = []; i = j = 0; NT, NS = len(T), len(S); start_t = start_s = 0; sameEn = lambda e: re.sub(r'\s*\bAmen\.?$', '', re.sub(r'<br> ?', ' ', e))
    nam = N('Amen') if amen else 0
    marks = {}                                                      # rubrics: before which run they stood
    k = 0
    for x in L:
        if x in rub: marks.setdefault(k, []).append(x)
        else: k += 1
    pos = 0; groups = []
    while start_s < NS:
        # the smallest group of runs that ends with a strophe
        a = start_t; b = start_s; hit = None
        for q in range(start_t, NT):
            for w in range(start_s, NS):
                if ends[q] == sc[w] or (w == NS - 1 and ends[q] == sc[w] + nam): hit = (q, w); break
            if hit: break
        if not hit: hit = (NT - 1, NS - 1)
        groups.append((start_t, hit[0] + 1, start_s, hit[1] + 1)); start_t, start_s = hit[0] + 1, hit[1] + 1
    for ta, tb, sa, sb in groups:
        for q in range(ta, tb):
            z = marks.pop(q, [])
            if z and out and out[-1][0]: out.append(('', ''))
            out += z
        ES = [sameEn(e) for _, e in T[ta:tb] if plain(e) != 'amen']
        miss = any(PREP in e for e in ES)
        en = PREP if miss else ' '.join(ES)
        parts = [' '.join(st) for st in S[sa:sb]]
        es = None
        if len(ES) == sum(len(st) for st in S[sa:sb]) and not miss:      # the English verse by verse
            es = []; z = 0
            for st in S[sa:sb]: es.append('<br> '.join(ES[z:z + len(st)])); z += len(st)
        if es is None: es = [EN_HY.get(plain(p)) or x for p, x in zip(parts, (en_split(en, parts) or [PREP] * len(parts)))]
        for st, e in zip(S[sa:sb], es):
            if out and not re.match(r'^(?:⟦\w*⟧)?<n>', out[-1][0]): out.append(('', ''))
            out.append(('<br> '.join(st), e))
    for v in marks.values(): out += v
    if amen: out.append(('Amen.', 'Amen.'))
    return out

# ------------------------------------------------------------------ the day
E24 = None
def en24(la, renum=True):
    global E24
    if E24 is None:
        p = os.path.join(HERE, 'en24.json'); E24 = json.load(open(p, encoding='utf-8'))['lines'] if os.path.exists(p) else {}
    kind, x = _e24body(la)
    k = re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
    e = E24.get(kind + '|' + k)
    return (renumber(e['en'], _e24body(e.get('la', ''))[1], x) if renum else e['en']) if e else None
def _e24body(la):
    """the kind of an en24 line and its text, the marks and the label taken off"""
    b = re.sub(r'⟦\w*⟧', '', la); kind = 'h' if b.startswith('<h>') else 'n' if b.startswith('<n>') else 'r' if re.match(r'^<r>[^<]*</r>$', b) else 't'
    if kind == 't': b = re.sub(r'^<r>[^<]*</r> ?', '', b)
    return kind, re.sub(r'<br> ?', ' ', re.sub(r'</?[nhrc]>', '', b))
# SHARED (numbers, 17 Dec 2026): the en24 key leaves out the digits, so "Cap. 11." and "Cap. 13." find the same English, filed with the
# numbers of the Latin it was written for. renumber() gives it the numbers of the Latin line in hand: the filed Latin's numbers, in order,
# must be the English's numbers. Else no English (None): the line stays "English in preparation", goes on the work list (en_todo.json) to
# be given its own, and is kept in RENUM_LEFT (en_in.py prints how many). Before, "Psalmus 118(105-112)" showed "Psalm 94".
RENUM_LEFT = {}
def renumber(en, src, la):
    a = re.findall(r'\d+', re.sub(r'<[^>]+>', '', src)); b = re.findall(r'\d+', re.sub(r'<[^>]+>', '', la))
    if a == b: return en
    t = re.split(r'(\d+)', en)
    if len(a) != len(b) or t[1::2] != a: RENUM_LEFT[la] = en; return None
    t[1::2] = b; return ''.join(t)

def put_star(la, en):
    """the star in the English where the Latin has it: at the stop nearest to its place, before a capital if there is one"""
    if ' * ' in en or PREP in en or ' * ' not in la: return en
    i = re.match(r'^(?:⟦\w*⟧)?(?:<r>[^<]*</r> )?', en).end(); b = en[i:]; l = re.sub(r'^(?:<r>[^<]*</r> )?', '', la)
    if 'llelúia' in l[l.find(' * '):]:
        m = re.search(r'[,;:.!] (?=[Aa]lleluia[^A-Za-z]*(?:[Aa]lleluia[.!]?)?$)', b)
        if m: return en[:i] + b[:m.end()].rstrip() + ' * ' + b[m.end():]
    C = [(m.end(), 0 if re.match('[A-Z]', b[m.end():]) else 25) for m in re.finditer(r'[,;:.!?] ', b)] or [(m.end(), 0) for m in re.finditer(r' (?=(?:and|who|which|that|for|[A-Z])\b)', b)] or [(m.end(), 0) for m in re.finditer(' ', b)]
    if not C: return en
    want = l.find(' * ') / len(l) * len(b); k = min(C, key=lambda x: x[1] + abs(x[0] - want))[0]
    return en[:i] + b[:k].rstrip() + ' * ' + b[k:]
def en_resp(M):
    """the stars, and the English of the parts repeated, once the responsory itself has its English"""
    M = [(a, put_star(a, e)) if re.match(r'^(?:⟦\w*⟧)?<r>(?:Ant\.|℟\.)</r>', a) else (a, e) for a, e in M]
    whole = {}
    for a, e in M:
        m = re.match(r'^<r>℟\.</r> (.*? \* )(.*)$', a)
        if m and PREP not in e and not re.match(r'^(?:alleluia ?)+$', plain(m.group(2))): whole[plain(m.group(2))] = cap(e.split(' * ', 1)[1]) if ' * ' in e else None; whole[plain(a)] = re.sub(r'^<r>[^<]*</r> ', '', e)
    M = [(a, R + re.sub(r'[Aa]llelúia', lambda m: m.group(0).replace('ú', 'u'), a[len(R):])) if a.startswith(R) and re.match(r'^(?:alleluia ?)+$', plain(a)) else (a, e) for a, e in M]
    return [(a, R + whole[plain(re.sub(r'^<r>[^<]*</r> ', '', a))]) if a.startswith(R) and PREP in e and whole.get(plain(re.sub(r'^<r>[^<]*</r> ', '', a))) else (a, e) for a, e in M]
PSEN = None
def litany_alone(res):
    """S. Mark's day and the Rogations: the Litany stands in the Office only for "qui non intersunt Choro" (p. 1242, pdf 1320; p. 651, pdf 729); "Litaniæ in Choro dicendæ sunt ante Missam conventualem"
    (p. 1242): so its rubric always shows, the Litany itself with the Office said alone (⟦a⟧); the verses of its psalm are written out, since a reference cannot carry a flag. 22 Dec 2026, rev54b no. 2"""
    on = False
    for c in res:
        if c[0] and c[0][0][0] == '<h>Litaniæ Sanctorum</h>': on = True
        if not on: continue
        N = []
        for a, e in c[0]:
            if a.startswith('§'):
                P = lambda k: json.load(open(os.path.join(HERE, '..', '..', '..', 'data', 'office', 'psalter', k[1:3] + '.json'), encoding='utf-8'))[k[1:]].split('\n')
                x, y = P(a), P(e); assert len(x) == len(y); N += [fl('a', z) for z in zip(x, y)]
            elif a.startswith('<h>'): N.append((a, e))
            elif a.startswith('⟦f⟧<n>') and not a.startswith('⟦f⟧<n>Si Litaniæ occurrant'): N.append((re.sub(r'^⟦f⟧', '', a), re.sub(r'^⟦f⟧', '', e)))
            elif a.startswith('⟦f⟧'): N.append((a, e))
            else:
                m = re.match(r'^⟦(\w+)⟧', a); k = m.end() if m else 0; N.append(fl('a' + (m.group(1) if m else ''), (a[k:], e[k:])))
        c[0] = N
def ps_en(la):
    """the English of a part of the Psalter (psalms24.json)"""
    global PSEN
    if PSEN is None: PSEN = {r['la']: r['en_id'] for r in json.load(open(os.path.join(HERE, 'psalms24.json'), encoding='utf-8')).values() if r.get('la')}
    return PSEN.get(la)
def finish(D, date, warnings=None, en_lines=None):
    """the finished day: D is the day file (h, b, k); a new D is returned"""
    if D.get('src') != 'b24a' or D.get('fin'): return D
    warn = lambda *a: warnings.append((date,) + a) if warnings is not None else None
    B = D['b']; title = ' '.join(D.get('t') or []); special = bool(RUB_DAYS.search(title)) or date[5:] == '11-02'
    out = {k: v for k, v in D.items() if k not in ('h', 'b', 'k')}
    out['h'], out['b'], out['k'], out['fin'] = {}, {}, {}, 1
    for hour, rows in D['h'].items():
        cells = []
        for r in rows:
            a = B.get(r[0], ''); b = B.get(r[1], '') if len(r) > 1 and r[1] else ''
            A, E = a.split('\n'), b.split('\n')
            if len(A) != len(E):                                    # only the rubrics have no line in the English
                z = [x for x in A if not x.startswith('<n>')]
                if len(z) == len(E): q = iter(E); E = ['<n>%s</n>' % PREP if x.startswith('<n>') else next(q) for x in A]
            if len(A) != len(E):
                E = [E[0] if E[0].startswith('<h>') else '<h>%s</h>' % PREP if A[0].startswith('<h>') else PREP] + [x if x.startswith('§') else '' if not x.strip() else '<n>%s</n>' % PREP if x.startswith('<n>') else PREP for x in A[1:]]
                warn('LINES', hour, A[0][:50], len(A))
            E = ['§' + (ps_en(x[1:]) or y[1:]) if x.startswith('§') and y.startswith('§') else y for x, y in zip(A, E)]
            E = [(re.match(r'^(?:<r>(?:[℣℟]|Ant)\.</r> )?', x).group(0) + en24(x)) if PREP in y and not x.startswith(('<n>', '<h>', '§', '⟦')) and not re.match(r'^<r>[^<]*</r>$', x) and en24(x) else y for x, y in zip(A, E)]
            cells.append([[(x, y) for x, y in zip(A, E)], (D.get('k') or {}).get(r[0])])
        cells = hour_(cells, hour, date, special or hour == 'Defunctorum', warn)          # (the Office of the Dead on an Anniversary: its rubrics are shown, as on 2 November)
        R_ = []
        for L, cite in cells:
            L = [(x, y) for x, y in L]
            while L and not L[0][0].strip(): L.pop(0)
            while L and not L[-1][0].strip(): L.pop()
            if not L: continue
            M = []
            for x, y in L:
                y = re.sub(r'\b([Aa])llel[uú][ij]{1,2}a\b', r'\1lleluia', y)
                if PREP in y or (not y.strip() and x.strip()) or (x == y and x.startswith('<h>')):          # a heading left in Latin in the English column (22 Dec 2026)
                    e = en24(x)
                    if e:
                        y = (re.match(r'^(?:⟦\w*⟧)?(?:<r>[℣℟]\.</r> |<r>Ant\.</r> )?', x).group(0) + e) if not re.match(r'^(?:⟦\w*⟧)?<[nh]>', x) else re.match(r'^(?:⟦\w*⟧)?', x).group(0) + '<%s>%s</%s>' % (x[x.index('<') + 1], e, x[x.index('<') + 1])
                M.append((x, y))
            M = inv_star(en_resp(M))
            # a cross in the English only, and a stop that is not the Latin's
            M = [(a, re.sub(r'(?<!\w)[✠✙+] ?', '', e) if not re.search('[✠✙]| \\+ ', a) else e) for a, e in M]
            M = [(a, re.sub(r'[;,:]$', '.', e) if a.startswith('<r>') and a.endswith('.') else e) for a, e in M]
            la, en = '\n'.join(x for x, _ in M), '\n'.join(y for _, y in M)
            i, j = hid(la), hid('en' + en)
            out['b'][i], out['b'][j] = la, en
            R_.append([i, j])
            if cite: out['k'][i] = cite
        out['h'][hour] = R_
    return out

INV2 = re.compile(r',? (?=(?:Veníte,? adorémus|Tibi trádidit Deus|In quo pressúram|Qui in conspéctu|In Conversióne|Salve sancta Crux|Qui victórem|Christum ejus Fílium)\b)')
def inv_star(M):
    """an invitatory whose star was not read (or not printed): the star where the Breviary of 1909 has it in the same invitatory, before the
    capital that begins its second half; then that half alone is repeated after the second, fourth and sixth verses, as on the other days"""
    A = [k for k, (a, e) in enumerate(M) if a.startswith('<r>Ant.</r>')]
    if not M[0][0].startswith('<h>Invitatorium') or len(A) != 8 or len({M[k][0] for k in A}) != 1 or '*' in M[A[0]][0]: return M
    a, e = M[A[0]]; m = [x for x in INV2.finditer(a)]
    if not m: return M
    i = m[-1].start(); half = a[m[-1].end():]; z = list(re.finditer(r'[,:;] (?=(?:O )?[Cc]ome|[Ww]ho\b|[Ww]hose\b|[Ii]n \w|[Tt]o thee|[Cc]hrist|[Hh]ail)', e)); h2 = e[z[-1].end():] if z else e
    M = list(M)
    M[A[0]] = (a[:m[-1].end()].rstrip() + ' * ' + half, e[:z[-1].end()].rstrip() + ' * ' + h2 if z else e)
    for n in (2, 4, 6): M[A[n]] = ('<r>Ant.</r> ' + half, '<r>Ant.</r> ' + re.sub(r'^<r>Ant\.</r> ', '', h2)[:1].upper() + re.sub(r'^<r>Ant\.</r> ', '', h2)[1:])
    return M

def is_pray(i, L):
    """line i of a cell is the text of a prayer (after Orémus, or in a cell headed Oratio)"""
    return i > 0 and plain(L[i - 1][0]) == 'oremus'

def easter(y):
    a = y % 19; b, c = divmod(y, 100); d_, e = divmod(b, 4); g = (8 * b + 13) // 25; h = (19 * a + b - d_ - g + 15) % 30
    i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; mm = (a + 11 * h + 19 * l) // 433; mo = (h + l - 7 * mm + 90) // 25; da = (h + l - 7 * mm + 33 * mo + 19) % 32
    return datetime.date(y, mo, da)
def paschal(date, hour):
    """Paschaltide: from the Vespers of Holy Saturday to the I Vespers of Trinity exclusive (p. [18])"""
    d = datetime.date.fromisoformat(date); n = (d - easter(d.year)).days; ev = hour in ('Vespera', 'Completorium')
    return (n == -1 and ev) or 0 <= n < 55 or (n == 55 and not ev)
EN_FIX = {'venite exsultemus domino iubilemus deo salutari nostro': 'Come let us praise the Lord with joy: let us joyfully sing to God our Saviour.'}
def hour_(cells, hour, date, special, warn):
    C = []; tp = paschal(date, hour)
    # 1. lines: ℣/℟ on lines of their own; "T. P. Allelúia." (Paschaltide has its own text in the builders); references in English
    cells = [[cut(L), cite] for L, cite in cells]
    cells2 = []
    for n_c, (L, cite) in enumerate(cells):                         # a Blessing printed on the line of the cue before it
        x = re.search(r' Benedictio (?=[A-Z])(.*)$', L[-1][0]) if L and L[-1][0].startswith('<r>℟.') else None
        if x and L[0][0].startswith('<h>Responsori'):
            y = re.search(r' Blessing:? (?=[A-Z])(.*)$', L[-1][1])
            b = re.sub(r' ?R\. Amen\.$', '', x.group(1)); be = re.sub(r' ?R\. Amen\.$', '', y.group(1)) if y else PREP
            cells2.append([L[:-1] + [(L[-1][0][:x.start()], L[-1][1][:y.start()] if y else L[-1][1])], cite])
            # (it stands in its own place too, or else it is put there)
            if not (n_c + 1 < len(cells) and 'iube domne' in ' '.join(plain(x[0]) for x in cells[n_c + 1][0])): cells2.append([[('<h>Benedictio</h>', '<h>Blessing</h>'), (b, be), AM], None]); warn('BEN', hour, b)
        else: cells2.append([L, cite])
    cells = cells2
    for L, cite in cells:
        N = []
        for a, e in L:
            if a == '<n>Orémus Oratio</n>': a, e = OREMUS          # the Triduum: the book's heading and its Orémus read as one line
            a = re.sub(r' Per Dóminum\. Dóminus vobíscum\. R\. Et cum spíritu tuo\.$', ' Per Dóminum.', a); e = re.sub(r'(through our Lord\.) The Lord be with you\. R\. And with thy spirit\.$', r'\1', e)
            if '<n>' not in a:
                a = re.sub(r' T\. ?P\. Allelúia\.', ' Allelúia.' if tp else '', a); e = re.sub(r' In Paschaltide, [Aa]llelu[ij]a\.', ' Alleluia.' if tp else '', e)
                if re.match(r'^<r>℟\.</r> Ut digni\.\.\.', a): a = a.replace('Ut digni...', 'Ut digni efficiámur promissiónibus Christi' + (',' if tp else '.')).replace('Christi, Allelúia', 'Christi. Allelúia'); e = re.sub(r'worthy\.\.\.', 'worthy of the promises of Christ.', e)
                if re.match(r'^Glória Patri\.\.\.,? Sicut erat\.\.\.$', a): a, e = GLORIA[0] + ' ' + SICUT[0], GLORIA[1] + ' ' + SICUT[1]
                if a == 'Sancte Deus...': a, e = 'Sancte Deus, sancte fortis, sancte et miséricors Salvátor, amáræ morti ne tradas nos.', 'Holy God, holy and mighty, holy and merciful Saviour, deliver us not to bitter death.'
                e = EN_FIX.get(plain(a), e)
                e = re.sub(r'^(<r>Ant\.</r> )([a-z])', lambda m: m.group(1) + m.group(2).upper(), e)
                e = re.sub(r' (?:No Commemoration is made|The Prayers are not said)\..*$', '', e)
                if a.startswith('<r>℣.') and re.search(r'\. R\.? [A-Z]', a): a = re.sub(r'\. R\.? (?=[A-Z])', '. ', a); e = re.sub(r'\. R\.? (?=[A-Z])', '. ', e)
                a = re.sub(r'^(<r>Canticum (?:Judith|Moysis)) (?=Judith|Deut)', r'\1. ', a)
                a = a.replace(' Tu autem Dómine..... Tu autem', ' Tu autem').replace('<r>Orémus Postcommunio</r>', 'Orémus.'); e = e.replace('<r>Let us pray. Postcommunion</r>', 'Let us pray.')
                a = a.replace('* Ideonihil', '* Ideo nihil')
                if re.match(r'^<r>[℣℟]', a): a = re.sub(r'\bGlória (?=[A-Z])(?!Patri)', 'Glória. ', a)
                e = re.sub(r'^<h>([A-Z])</h>(?=[a-z ])', r'\1', e)
                m = re.match(r'^(<r>Ant\.</r> .*[.!?]) ([^.!?]+)\.\.\.$', a)          # the invitatory, its first words again: it is said again whole below
                if m and plain(m.group(1))[4:].startswith(plain(m.group(2))): a = m.group(1); e = re.sub(r'(?<=[.!?]) [^.!?]+\.\.\.$', '', e)
            N += split_vr(a, e) if not a.startswith('<n>') else [(a, e)]
        M = []
        for a, e in N:
            m = re.match(r'^<h>(?:Nocturnus (I{1,3})|[Ii]n (I{1,3}) [Nn]octurno)</h>$', a)      # "IN I NOCTURNO", as the book prints it
            if m: x = m.group(1) or m.group(2); a, e = '<h>In %s Nocturno</h>' % x, '<h>%s Nocturn</h>' % ['First', 'Second', 'Third'][len(x) - 1]
            m = re.match(r'^<r>([^<]*)</r>$', a)
            if m and not re.match(r'^[℣℟]|^Ant\.$', m.group(1)):
                x = ref_en(m.group(1).strip())
                if x: e = '<r>%s</r>' % x
            m = re.match(r'^<h>([^<]*)</h>$', a)
            if m and m.group(1) in LABEL: e = '<h>%s</h>' % LABEL[m.group(1)]
            if not a.startswith('<n>'): e = re.sub(r'^<n>\d+[a-z]?</n> ', '', e)             # the number of a Bible verse, in the English only
            M.append((a, e))
        C.append([M, cite])
    C = [[[(a, 'Let us pray.' if a == 'Orémus.' else e) for a, e in L_], c_] for L_, c_ in C]
    for c in C:                                                     # the same rubric twice in one cell: once, where it last stands (not the parts of the Tenebræ Lauds sung twice: "Deinde duo Fratres in medio Chori stantes dicant: Dómine miserére. ...", pp. 552, 574, pdf 630, 652, page images 22 Dec 2026)
        c[0] = [x for k, x in enumerate(c[0]) if not (len(x[0]) > 60 and x[0].startswith('<n>') and 'Chorus respondeat' not in x[0] and x in c[0][k + 1:])]
        c[0] = [y for x in c[0] for y in ([('Glória Patri, et Fílio, * et Spirítui Sancto.', 'Glory be to the Father, and to the Son, * and to the Holy Ghost.'), ('Sicut erat in princípio, et nunc, et semper, * et in sæcula sæculórum. Amen.', 'As it was in the beginning, is now, * and ever shall be, world without end. Amen.')] if x[0] == 'Glória Patri.' else [x])]
    # 2. the cells of the Ordinary, known by their first lines
    out = []; i = 0
    def key(L): return plain(L[0][0]) if L else ''
    while i < len(C):
        L, cite = C[i]; t = [plain(a) for a, _ in L]; j = ' | '.join(t)
        head = t[0] if L[0][0].startswith('<h>') else ''
        nx = C[i + 1][0] if i + 1 < len(C) else []
        # the beginning of the Hours
        if head == 'incipit' and 'deus in adiutorium meum intende' in j:
            K = [x for x in L if not x[0].startswith('<n>')]; rub = [fl('f', x) for x in L if x[0].startswith('<n>') and not plain(x[0]).startswith('a septuagesima')]
            first = [PNC] if hour in ('Matutinum', 'Prima') else [] if hour == 'Laudes' else [PN]
            out.append([[K[0]] + first + rub + K[1:], cite]); i += 1; continue
        # Compline: lesson, Confíteor
        if head == 'incipit' and hour == 'Completorium' and 'fratres sobrii estote' in j and 'confiteor deo' in j:
            les = next(x for x in L if plain(x[0]).startswith('fratres sobrii'))
            out.append([[L[0]] + JUBE + [BEN_COMPL, AM], cite])
            out.append([[('<h>Lectio</h>', '<h>Lesson</h>'), ('<r>1 Petri 5</r>', '<r>1 Peter 5</r>'), les, (R + 'Deo grátias.', R + 'Thanks be to God.')], None])
            out.append([[('<h>Confiteor</h>', '<h>I Confess</h>')] + ADJ + [PN] + confiteor(), None])
            i += 1; continue
        if hour == 'Completorium' and len(L) == 1 and t[0].startswith('iube domne') and 'noctem quietam' in t[0] and 'sobrii' in t[0]:
            out.append([[('<h>Incipit</h>', '<h>Beginning</h>')] + JUBE + [BEN_COMPL, AM, fl('f', L[0])], cite])
            out.append([[('<h>Lectio</h>', '<h>Lesson</h>'), ('<r>1 Petri 5</r>', '<r>1 Peter 5</r>'), LES_COMPL, (R + 'Deo grátias.', R + 'Thanks be to God.')], None])
            out.append([[('<h>Confiteor</h>', '<h>I Confess</h>')] + ADJ + [PN] + confiteor(), None])
            out.append([[(V + 'Convérte nos Deus salutáris noster.', V + 'Convert us, O God our Saviour.'), (R + 'Et avérte iram tuam a nobis.', R + 'And turn away thy anger from us.')] + DEUS + [(GLORIA[0] + ' ' + SICUT[0], GLORIA[1] + ' ' + SICUT[1]), ('Allelúia.', 'Alleluia.')], None])
            # (the Monday prints it and gives the same Beginning in full after it)
            while i + 1 < len(C) and ('fratres sobrii' in ' '.join(plain(x[0]) for x in C[i + 1][0]) or plain(C[i + 1][0][0][0]).startswith('converte nos')): i += 1
            i += 1; continue
        if head == 'confiteor' and hour == 'Prima':
            rub = [fl('f', x) for x in L if 'preces dicendæ' in x[0]]
            out.append([[L[0]] + rub + confiteor(), cite]); i += 1; continue
        # the Preces
        if head == 'preces' and hour in ('Prima', 'Completorium') and 'kyrie' in j:
            rub = [fl('f', (x[0] if '<n>' in x[0] else n_(x[0]), x[1] if '<n>' in x[1] else n_(x[1]))) for x in L[1:2]]
            P = [L[0]] + rub + [KYRIE, PN] + NENOS
            if hour == 'Prima':
                P += [(V + 'Vivet ánima mea, et laudábit te.', V + 'My soul shall live and shall praise thee.'), (R + 'Et judícia tua adjuvábunt me.', R + 'And thy judgments shall help me.'),
                      (V + 'Errávi sicut ovis, quæ périit.', V + 'I have gone astray like a sheep that is lost.'), (R + 'Quære servum tuum Dómine, quia mandáta tua non sum oblítus.', R + 'Seek thy servant, O Lord, because I have not forgotten thy commandments.')] + CREDO + confiteor() + \
                     [(V + 'Dignáre Dómine die isto.', V + 'Vouchsafe, O Lord, this day.'), (R + 'Sine peccáto nos custodíre.', R + 'To keep us without sin.')]
            else:
                P += [(V + 'In pace in idípsum.', V + 'In peace in the selfsame.'), (R + 'Dórmiam et requiéscam.', R + 'I will sleep and I will rest.')] + CREDO + \
                     [(V + 'Dignáre Dómine nocte ista.', V + 'Vouchsafe, O Lord, this night.'), (R + 'Sine peccáto nos custodíre.', R + 'To keep us without sin.')]
            out.append([P, cite]); i += 1; continue
        # the Little Hours: "Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. Et ne nos. Dóminus vobíscum. Orémus." (p. 77, pdf 155) is a cue of what Lauds print in full (p. 71, pdf 149); the
        # Dóminus vobíscum stands with the prayer that follows (posture report, no. 15, 22 Dec 2026)
        if Y54 and head == 'preces' and hour in ('Tertia', 'Sexta', 'Nona') and re.match(r'^Kyrie eléison\. Christe eléison\. Kyrie eléison\.? Pater noster\. Et ne nos\.', L[1][0]):
            out.append([[L[0], KYRIE, PN] + NENOS, cite]); i += 1; continue
        if head == 'preces' and hour in ('Laudes', 'Vespera') and 'kyrie' in j:
            rub = []
            for x in L:          # one rubric over two columns: "... in Feriis secundis, tertiis, quartis, | quintis et sextis de Feria agitur Officium ..." (p. 90, pdf 168, page image 22 Dec 2026)
                if not x[0].startswith('<n>'): continue
                if rub and re.match(r'^<n>[a-z]', x[0]) and rub[-1][0].endswith(',</n>'): rub[-1] = tuple(y[:-4] + ' ' + z[3:] if y.endswith('</n>') and z.startswith('<n>') else y for y, z in zip(rub[-1], x))
                else: rub.append(x)
            rub = [fl('f', x) for x in rub]
            out.append([[L[0]] + rub[:1] + [KYRIE, PN] + NENOS + rub[1:], cite]); i += 1; continue
        # the Pretiosa
        if head == 'ad pretiosa' and 'dirigere et sanctificare' in j and 'hic v deus' in j:
            f = lambda p: next(x for x in L if plain(x[0]).startswith(p))
            dirig = f('dirigere')
            P = [L[0]] + [fl('f', L[1])] if L[1][0].startswith('<n>') else [L[0]]
            P += [(V + 'Pretiósa est in conspéctu Dómini.', V + 'Precious in the sight of the Lord.'), (R + 'Mors Sanctórum ejus.', R + 'Is the death of his Saints.'),
                  (n_('Oratio absque Orémus.'), n_('Prayer without Let us pray.')),
                  ('Sancta María et omnes Sancti intercédant pro nobis ad Dóminum: ut mereámur adjuvári ab eo, qui vivit et regnat per ómnia sæcula sæculórum.', 'Holy Mary and all the Saints intercede for us with the Lord: that we may deserve to be helped by him, who liveth and reigneth for ever and ever.'), AM]
            P += [fl('f', x) for x in L if plain(x[0]).startswith('hic v deus')]
            P += DEUS * 3 + [(GLORIA[0] + ' ' + SICUT[0], GLORIA[1] + ' ' + SICUT[1]), KYRIE, PN] + NENOS
            P += [(V + 'Réspice Dómine in servos tuos, et in ópera tua, et dírige fílios eórum.', V + 'Look upon thy servants, O Lord, and upon thy works: and direct their children.'),
                  (R + 'Et sit splendor Dómini Dei nostri super nos, et ópera mánuum nostrárum dírige super nos: et opus mánuum nostrárum dírige.', R + 'And let the brightness of the Lord our God be upon us: and direct thou the works of our hands over us; yea, the work of our hands do thou direct.'),
                  (n_('Oratio absque Orémus.'), n_('Prayer without Let us pray.')), dirig, AM]
            k = L.index(dirig); tail = [x for x in L[k + 1:] if plain(x[0]) != 'amen']
            out.append([P + tail, cite]); i += 1; continue
        # a Blessing and its lesson
        isb = [k for k, x in enumerate(L) if plain(x[0]).startswith('iube domne') and not x[0].startswith('<n>')]
        ben = None
        if head == 'benedictio' and hour != 'Completorium' and len(L) <= 4:
            ben = [x for x in L[1:] if not plain(x[0]).startswith('iube') and plain(x[0]) != 'amen']
        elif hour == 'Prima' and isb and len(L) <= 5: ben = [x for x in L if not plain(x[0]).startswith('iube') and plain(x[0]) != 'amen' and '<n>' not in x[0]]
        elif hour == 'Prima' and len(L) <= 3 and t[-1] == 'amen' and t[0].startswith('postea dicto iube'): ben = [x for x in L if plain(x[0]) != 'amen' and '<n>' not in x[0]]
        rb = rule_blessing(L) if hour == 'Prima' and nx and nx[0][0] == '<h>Lectio de Regula</h>' else None
        if rb:
            C[i + 1] = [[nx[0]] + rb + nx[1:], '; '.join(x for x in (C[i + 1][1], cite, RULE_CITE) if isinstance(x, str))]
            i += 1; continue
        if ben is not None and len(ben) == 1 and nx and nx[0][0].startswith('<h>') and not nx[0][0].startswith('<h>Resp'):
            rub = [fl('f', x) for x in L if x[0].startswith('<n>')]
            bl = (re.sub(r'^(?:<r>Benedictio\.?</r> |Benedictio (?=[A-Z]))?', '<r>Benedictio.</r> ', ben[0][0]), re.sub(r'^(?:<r>Blessing\.?</r> |Blessing[.:]? (?=[A-Z]))?', '<r>Blessing.</r> ', ben[0][1]))
            C[i + 1] = [[nx[0]] + rub + JUBE + [bl, AM] + nx[1:], C[i + 1][1]]
            i += 1; continue
        # before the lessons: Pater noster
        if t[0].startswith('post v dicto pater noster secreto'):
            out.append([[PN, fl('f', L[0])] + [x for x in L[1:] if not plain(x[0]).startswith('iube')], cite]); i += 1; continue
        # the end of the Hours: the Conclusio, and what follows it when no other Hour does
        if head == 'modus terminandi horas':
            nn = lambda p: fl('n', p) if not p[0].startswith('⟦') else (p[0].replace('⟦', '⟦n', 1), p[1].replace('⟦', '⟦n', 1))
            T = [fl('f', L[1])] + [nn(x) for x in FIDEL] + [nn(PN)]
            for x in L[2:]:
                p = plain(x[0])
                if p.startswith(('fidelium anime', 'amen', 'pater noster', 'dominus vobiscum', 'et cum spiritu')): continue
                T.append(nn(x))
            T += [nn(x) for x in DV]
            if nx and plain(nx[0][0]) == 'oremus':
                T.append(nn(OREMUS)); pr = [x for x in nx[1:] if not x[0].startswith('<n>') and plain(x[0]) not in ('amen', 'per christum dominum nostrum')]
                for k, x in enumerate(pr):
                    x = (re.sub(r'</?c>', '', x[0]), re.sub(r'</?c>', '', x[1]))
                    if k == len(pr) - 1: x = (x[0] + ' Per Christum Dóminum nostrum.', x[1] + ' Through Christ our Lord.')
                    T.append(nn(x))
                T.append(nn(AM)); T.append(nn(PN)); T += [fl('f', x) for x in nx if plain(x[0]).startswith('dicatur etiam')]
                i += 1
            if out and out[-1][0][0][0] == '<h>Conclusio</h>': out[-1][0] += T
            else: out.append([[L[0]] + T, cite])
            i += 1; continue
        # Compline: the blessing, the Salve Regina and after
        if head == 'benedictio' and hour == 'Completorium' and 'benedictio dei omnipotentis' in j:
            rub = [x for x in L if x[0].startswith('<n>')]
            b = next(x for x in L if plain(x[0]).startswith('benedictio dei'))
            while out and len(out) > 1:          # Easter Eve prints the V. Dóminus vobíscum, Benedicámus and the rubric of the Blessing before it: one Conclusio
                z = ' '.join(plain(re.sub('⟦[a-z]+⟧', '', x[0])) for x in out[-1][0] if x[0].strip())
                if z.startswith('detur benedictio'): rub = [x for x in out[-1][0]][:0] + rub; out.pop()
                elif z in ('benedicamus domino deo gratias', 'v benedicamus domino r deo gratias') or re.match(r'^(v )?dominus vobiscum (r )?et cum spiritu tuo( (v )?domine exaudi orationem meam (r )?et clamor meus ad te veniat)?$', z) and nx and rub: out.pop()
                else: break
            P = [('<h>Conclusio</h>', '<h>Conclusion</h>')] + DV + [DVR] + BEN_DOM
            # (in choir: "Si sit alius, omisso super vos, dicat: super nos"; alone the blessing is left out, Joseph 10 Dec 2026)
            P += [fl('cf', x) for x in rub] + [fl('cs', ('<r>Benedictio.</r> ' + b[0], '<r>Blessing.</r> ' + b[1])), fl('cl', ('<r>Benedictio.</r> ' + b[0].replace('super vos', 'super nos'), '<r>Blessing.</r> ' + b[1].replace('upon you', 'upon us'))), fl('c', AM)]
            out.append([P, cite]); i += 1; continue
        if len(L) == 1 and t[0].startswith('data benedictione ut supra'): i += 1; continue
        if head == 'salve regina' and hour == 'Completorium' and nx and 'dignare me laudare' in ' '.join(plain(x[0]) for x in nx[:2]):
            P = list(L)
            for x in nx:
                p = plain(x[0])
                if p.startswith('poterit deinde addi'): P += [('', ''), (n_('De S. P. N. Dominico:'), n_('Of our holy Father Dominic:')), fl('f', x)]; continue
                if p.startswith('ut digni'): x = (R + 'Ut digni efficiámur promissiónibus Christi.' + (' Allelúia.' if 'alleluia' in p else ''), R + 'That we may be made worthy of the promises of Christ.' + (' Alleluia.' if 'alleluia' in p else ''))
                if p.startswith('deinde dicto fidelium'): P += [('', '')] + FIDEL + [PNC]; continue
                P.append(x)
            # after the Salve Regina and of St Dominic the prayers have the short ending, p. [54]
            Q = []
            for k, x in enumerate(P):
                e = ended(x[0], x[1], False) if is_pray(k, P) else None
                if e: Q += [e, AM]
                else: Q.append(x)
            out.append([Q, cite]); i += 2; continue
        if t[0].startswith('finita lectione dicatur') and hour == 'Prima':
            out.append([[('<h>Commemoratio Defunctorum</h>', '<h>Commemoration of the Dead</h>')] + [fl('f', L[0])] + L[1:], cite]); i += 1; continue
        out.append([L, cite]); i += 1
    for L, cite in out:
        if L and L[0][0] == '<h>Oratio</h>' and not special and 'oremus' not in [plain(x[0]) for x in L] and len(L) > 1:
            z = next((k for k, x in enumerate(L) if k and '<n>' not in x[0]), None)
            if z and not re.match(r'^(?:⟦\w*⟧)?<r>', L[z][0]): L[z:z] = ([] if any(plain(x[0]) == 'dominus vobiscum' for x in L) else DV) + [OREMUS]
    # 3. every cell: Dóminus vobíscum or Dómine exáudi, the responsories and the hymns, the rubrics
    res = []
    for L, cite in out:
        N = []; k = 0; head_ = plain(L[0][0]) if L else ''
        while k < len(L):
            a, e = L[k]; p = plain(a)
            if a.startswith('⟦') : N.append((a, e)); k += 1; continue
            if head_ == 'quando missa celebratur': N.append((a, e)); k += 1; continue      # (the priest who sings the Mass)
            if p == 'dominus vobiscum' and k + 1 < len(L) and plain(L[k + 1][0]) == 'et cum spiritu tuo':
                N += DV; k += 2; continue
            if p == 'dominus vobiscum' and hour != 'Matutinum': N += DV; k += 1; continue
            N.append((a, e)); k += 1
        res.append([N, cite])
    out = res; res = []
    # the prayers of the Hour, in order: which is first, between, last
    idx = []
    for c, (L, cite) in enumerate(out):
        if L and L[0][0] == '<h>Salve Regina</h>': continue
        for k in range(len(L)):
            if is_pray(k, L) and not L[k][0].startswith('⟦'): idx.append((c, k))
    sets = []                                                       # the prayers up to each Conclusio
    for c, k in idx:
        same = sets and not any(plain(out[z][0][0][0]).startswith(('conclusio', 'ad pretiosa', 'commemoratio def')) for z in range(sets[-1][-1][0] + 1, c + 1))
        if same: sets[-1].append((c, k))
        else: sets.append([(c, k)])
    LONG = {}
    for S in sets:
        for n, ck in enumerate(S): LONG[ck] = n == 0 or n == len(S) - 1
    for c, (L, cite) in enumerate(out):
        N = []; head = plain(L[0][0]) if L else ''; k = 0
        while k < len(L):
            a, e = L[k]
            if (c, k) in LONG:
                x = ended(a, e, LONG[(c, k)])
                # the prayer of the octave of the Assumption, whose ending the book prints in full, as a Memoria before another: "Quando vero dicitur ad Memoriam, et eam sequitur alia
                # Memoria, sic terminetur: génuit incarnátum: Qui tecum vivit et regnat per ómnia sæcula sæculórum. R. Amen." (p. 1517, pdf 1593, seen on the page image 22 Dec 2026)
                if not x and not LONG[(c, k)] and re.search(r'génuit incarnátum: Qui tecum vivit et regnat in unitáte Spíritus Sancti Deus,? per ómnia sæcula sæculórum\.$', a):
                    m = re.search(r'\b([Ww]ho (?:liv\w+ and reign\w+) with .*?)[, ]+in the unity .*$', e); y_ = bool(m) and ' You' in m.group(1)
                    if not m: warn('ENDEN', hour, e[-80:])
                    x = (re.sub(r'in unitáte Spíritus Sancti Deus,? (?=per ómnia)', '', a), (e[:m.start()] + m.group(1) + (' forever and ever.' if y_ else ' for ever and ever.')) if m else e)
                if x: N.append(x)
                else: N.append((a, e))
                last = N[-1][0]
                if FULL.search(last) and not (k + 1 < len(L) and plain(L[k + 1][0]) == 'amen'): N.append(AM)
                elif not x and not FULL.search(last) and not re.search(r'sæculórum', last) and not special: warn('END', hour, a[-60:])
                k += 1; continue
            # the Glória Patri … Sicut erat of the Hours, and a psalm's: one spelling
            if re.match(r'^Glória Patri,? et Fílio', a): a = a.replace('Spíritui Sancto', 'Spirítui Sancto').replace('Spíritui sancto', 'Spirítui sancto')
            # a prayer said without Orémus before it (in the Mass of Christmas night, of Holy Thursday, of Easter eve)
            if hour != 'Matutinum' and len(a) > 60 and a[0] not in '<⟦§' and re.search(r'[.:;,] (?:Per|Per D[óo]minum|Per eú[mn]dem|Qui vivis|Qui tecum(?: vivit)?)\.$', a):
                x = ended(a, e, True)
                if x: N += [x, AM]; k += 1; continue
            # the Allelúia after the Glória Patri of the Hour, on a line of its own
            m = re.match(r'^(Glória Patri.* Amen\.) (Allelúia\.)$', a); y = re.match(r'^(.* Amen\.) ([Aa]llel\w+\.)$', e)
            if m: N += [(m.group(1), y.group(1) if y else e), ('Allelúia.', 'Alleluia.')]; k += 1; continue
            N.append((a, e)); k += 1
        L = N
        # responsories
        if re.match(r'^<h>Responsori', L[0][0]) or any(re.match(r'^<r>℟\.(?:br\.)?</r>.* \* ', a) for a, _ in L):
            N = []; k = 0
            while k < len(L):
                if re.match(r'^<r>℟\.(?:br\.)?</r>(?! \*).* \* ', L[k][0]):
                    z = k + 1
                    while z < len(L) and L[z][0].strip() and not re.match(r'^<h>|^<r>(?![℣℟])|^<c>|^[A-Z]', L[z][0]): z += 1
                    S = L[k:z]
                    # a versicle after the short responsory is no part of it
                    x = responsory(S)
                    while NOTE: warn(*NOTE.pop())
                    if x is None: warn('RESP', hour, ' || '.join(re.sub('<[^>]+>', '', a) for a, _ in S)[:260]); N += S
                    else: N += x
                    k = z
                else: N.append(L[k]); k += 1
            L = N
        # the hymn
        m = next((z for z, x in enumerate(L) if re.match(r'^<[hr]>(?:[^<]* )?Hymnus</[hr]>$', x[0])), None)
        if m is not None:
            z = m + 1
            while z < len(L) and not re.match(r'^<r>[℣℟]|^<h>', L[z][0]): z += 1
            L = L[:m + 1] + hymn(L[m + 1:z], warn) + L[z:]
        # the rubrics: what applies to the words beside it stays; the rest with Full rubrics
        N = []
        L = no_gloria(L)
        for a, e in L:
            if '<n>' in a: a = VR_RUB.sub(lambda m: {'V': '℣. ', 'R': '℟. '}[m.group(1)], a); e = VR_RUB.sub(lambda m: {'V': '℣. ', 'R': '℟. '}[m.group(1)], e)
            m = re.match(r'^<n>(Deinde, omisso Glória Patri, subjungatur:) Kyrie eléison', a)
            if m: N += [(n_(m.group(1)), n_('Then, the Glory be to the Father being left out, there is added:')), KYRIE, PN] + NENOS; continue
            if a == '<r>Dan. 3, 57-88 et 56</r>' and not any('non dicitur Glória' in x for x, _ in L): N.append((a, e)); continue
            N.append((a, e))
            if a.startswith('§') and len(N) > 1 and N[-2][0] == '<r>Dan. 3, 57-88 et 56</r>' and not any('non dicitur Glória' in x for x, _ in L): N.append((n_('Hic non dicitur Glória Patri, neque Amen.'), n_('Here the Glory be to the Father is not said, nor Amen.')))
        L = N; N = []
        for a, e in L:
            if a.startswith('<n>'):
                t = re.sub(r'</?n>', '', a)
                if special or head == 'quando missa celebratur':
                    if not a.startswith('<n>¶') or 'extra' not in t:
                        a = re.sub(r',? (?:ut supra,? )?pag\. ?\d+\*?(?:-\d+)?,?', '', a); e = re.sub(r',? (?:as above,? )?(?:on )?p(?:age|\.) ?\d+\*?(?:-\d+)?,?', '', e); a, e = a.replace('etc..', 'etc.'), e.replace('etc..', 'etc.')        # ("Psalmos Deus in nómine tuo, etc. pag. 27. Post síngulos autem", p. 1749, pdf 1825: two stops were left)
                elif not RUB_KEEP.match(t) and t not in ('Oratio absque Orémus.', 'De S. P. N. Dominico:', 'Credo in Deum, secreto; deinde alte:'): a, e = '⟦f⟧' + a, '⟦f⟧' + e
            N.append((a, e))
        L = N
        # an antiphon's star stands in the English only where the Latin has it
        L = [(a, re.sub(r' \* ', ' ', e) if re.match(r'^<r>(?:Ant\.|[℣℟]\.)</r>', a) and ' * ' not in a and not a.startswith('<r>℟.</r> *') else e) for a, e in L]
        # the Te Deum's first two verses, printed on one line
        if L and plain(L[0][0]) == 'te deum':
            N = []
            for a, e in L:
                x = re.match(r'^(Te Deum laudámus.*?confitémur[.:]) (Te ætérnum Patrem.*)$', a); y = re.match(r'^(We praise thee.*?Lord\.) (All the earth.*)$', e)
                if x and y: N += [(x.group(1), y.group(1)), (x.group(2), y.group(2))]
                else: N.append((a, e))
            L = N
        res.append([L, cite])
    if Y54 and hour == 'Matutinum': res = one_reprise(res)
    if Y54 and hour in ('Matutinum', 'Defunctorum'):          # R. Líbera me Dómine, after V. j and V. iij: "— Quando cæli, usque ad Dum véneris, exclusive" (pdf 1824 and 2058, seen on the page images 22 Dec 2026)
        for L, cite in res:          # Dominica I Adventus: "Finita resumptione post Glória Patri, R. Aspíciens reincipiatur usque ad V. j Quique terrígenæ exclusive" (p. 210, pdf 288, page image 22 Dec 2026)
            if L and L[0][0] == '<h>Responsorium j</h>' and any(x[0].startswith(V + 'Quique terrígenæ') for x in L) and any(x[0].startswith(V + 'Glória Patri') for x in L):
                r0 = next(x for x in L if x[0].startswith(R + 'Aspíciens a longe'))
                if L[-1] != r0:
                    L += [fl('f', (n_('Finita resumptione post Glória Patri, ℟. Aspíciens reincipiatur usque ad ℣. j Quique terrígenæ exclusive.'), n_('When the part after the Glory be to the Father has been repeated, the responsory Looking from afar is begun again, as far as the first verse exclusively.'))), r0]
        for c in res:
            if any('Líbera me Dómine de morte ætérna, in die illa treménda: * Quando' in a for a, _ in c[0]):
                c[0] = [((R + 'Quando cæli movéndi sunt, et terra.'), re.sub(r',?(?: \*)? and [Tt]hou shalt come.*$|,? \* .*$', '.', e)) if re.match(re.escape(R + 'Quando cæli movéndi sunt, et terra:') + r'(?: \*)? Dum', a) else (a, e) for a, e in c[0]]
    if Y54 and hour == 'Vespera': lent_vespers(res, date)
    if Y54 and hour == 'Prima': litany_alone(res)
    if Y54 and hour != 'Prima': figures(res)          # (the Gospel of the Pretiosa has a pass of its own)
    # the rule of p. 386 stands once, at the end of the Hour
    for L, cite in res:
        if L and L[0][0] == '<h>Conclusio</h>' and DVR not in L:
            z = [k for k, x in enumerate(L) if x == DV[3]]
            if z: L.insert(z[0] + 1, DVR)
    return res

def main():
    global Y54; Y54 = True
    a = sys.argv[1:]; W = []; check = '--check' in a; n = 0
    files = []
    for p in [x for x in a if not x.startswith('--')]:
        if os.path.isdir(p):
            for d, _, F in sorted(os.walk(p)): files += [os.path.join(d, f) for f in sorted(F) if re.match(r'\d\d-\d\d\.json$', f)]
        else: files.append(p)
    for f in files:
        D = json.load(open(f, encoding='utf-8')); m = re.search(r'(\d{4})/(\d\d-\d\d)\.json$', f); date = '%s-%s' % m.groups() if m else os.path.basename(f)[:-5]
        N = finish(D, date, W)
        if N is D: continue
        n += 1
        if not check: json.dump(N, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('finished %d of %d day files; %d notes' % (n, len(files), len(W)))
    if '-v' in a or check:
        import collections
        for k, c in collections.Counter(x[1] for x in W).items(): print('  ', k, c)
        seen = set()
        for x in W:
            if x[1:] in seen: continue
            seen.add(x[1:]); print('  ', *x)
# then the rubrics of bearing (to stand, sit, kneel, bow): python3 tools/office/posture.py 1954
if __name__ == '__main__': main()
