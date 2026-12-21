exec(open('/tmp/f09/edit1.py').read().split('# --- finish24')[0])
B='tools/b09/build.py'
sub(B,[
# A1 the short responsory of Compline, one rule for the whole year
("""def compline(d, s, w, raw=False):
""","""COMPR9 = {     # the forms of the short responsory of Compline as the Psalter prints them
    # p. 152 (pdf 238): 'R. In pace in idípsum * Dórmiam et requiéscam. Non repetatur, sed immediate dicatur V. Si dédero ... Dórmiam. Glória. R. In pace.'
    'pace': ('<r>℟.br.</r> In pace in idípsum * Dórmiam et requiéscam.\\n<r>℣.</r> Si dédero somnum óculis meis, et pálpebris meis dormitatiónem. Dórmiam.\\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In pace.',
             '<r>℟.br.</r> In peace, in the selfsame, * I will sleep and I will rest.\\n<r>℣.</r> If I shall give sleep to my eyes, or slumber to my eyelids. I will sleep.\\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. In peace.'),
    # p. 150 (pdf 236): 'R. In manus tuas Dómine * Comméndo spíritum meum. In manus. V. Redemísti me Dómine Deus veritátis. Comméndo. Glória. In manus.'
    'manus': ('<r>℟.br.</r> In manus tuas, Dómine, * Comméndo spíritum meum.\\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. Comméndo.\\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.',
              '<r>℟.br.</r> Into thy hands, O Lord, * I commend my spirit.\\n<r>℣.</r> Thou hast redeemed me, O Lord, God of truth. I commend.\\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.'),
    # p. 153 (pdf 239), Paschal time: 'R. In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia. In manus. V. Redemísti me Dómine, Deus
    # veritátis. Allelúia, allelúia. Glória. In manus.'
    'al': ('<r>℟.br.</r> In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia.\\n<r>℣.</r> Redemísti me Dómine, Deus veritátis. Allelúia, allelúia.\\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.',
           '<r>℟.br.</r> Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.\\n<r>℣.</r> Thou hast redeemed me, O Lord, God of truth. Alleluia, alleluia.\\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.')}
# Passiontide, p. 153: 'Et omisso Glória Patri., reincipitur R. In manus. (In Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)'
COMPR9['manus0'] = tuple('\\n'.join(x.split('\\n')[:2]) for x in COMPR9['manus'])
def complof9(d):
    \"\"\"the Office whose Vespers are said on d, and so its Compline (vpair9): the entry of off9, or None when it is of the season\"\"\"
    r = vpair9(d); A, B = off9(d), off9(d + datetime.timedelta(days=1))
    if r in ('v1', 'split'): return B
    if r in ('v2', 'oct'): return A
    return A if r is None and A['kind'] == 'feast' and A['cls'] > 1 else None      # a feast of three lessons ends at None (§ XIII n. 1)
def compr9(d):
    \"\"\"which short responsory Compline has. 'R. In manus tuas. per totum annum dicantur ad Completorium, nisi aliter signetur' (vol. 1 p. 293, pdf 379).
    Otherwise signed: (1) p. 152 (pdf 238), under the heading 'A SABBATO POST CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE': 'Sequens R. In pace.
    dicatur tantum in Sabbatis et Dominicis diebus, in festis Duplicibus et Totis Duplicibus ad utrumque Completorium, et infra Octavas Solemnes.
    (Ceteris autem diebus, dicatur R. In manus., pag. 150.)' (Ordo 1913, 8 Feb., the Saturday after Ash Wednesday: 'In Compl. dic. R. In pace usque ad Sab. ante
    Dom. in Pass. exclus.'); (2) p. 153, 'A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM DOMINI EXCLUSIVE': In manus tuas without Glória Patri, but
    with it on feasts; (3) p. 153, 'A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN' with the double Allelúia; (4) from Christmas: 'Ab hac die
    usque in crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria Horarum cum Allelúia' (p. 214, pdf 300); the Innocents: 'IN COMPLETORIO.
    R. In manus tuas. dicatur cum duplici Allelúia., etiamsi Dominica non fuerit' (p. 771, pdf 857); 13 Jan.: 'R. In manus. cum duplici Allelúia' (p. 287, pdf 373).
    24 Dec.: no page signs the Allelúia for the evening before 'hac die' (open: Joseph).\"\"\"
    n = (easter(d.year) - d).days; md = d.strftime('%m%d')
    if md >= '1225' or md <= '0113' or -54 <= n <= -6: return 'al'
    if 16 <= n <= 43:
        o = complof9(d); return 'pace' if d.weekday() in (5, 6) or (o and o.get('cls', 0) >= 3) else 'manus'
    if 4 <= n <= 15: return 'manus' if (complof9(d) or {}).get('kind') == 'feast' else 'manus0'
    return 'manus'
def complresp9(d, H):
    \"\"\"the responsory of a Compline built in the ordinary way (In pace or In manus) in the form of its day\"\"\"
    for i, r in enumerate(H.get('Completorium') or []):
        la, en_ = COMMON.get(r[0], ''), COMMON.get(r[1], '')
        m = re.search(r'<r>℟\\.br\\.</r> In (?:pace in idípsum|manus tuas)', la); e = re.search(r'<r>℟\\.br\\.</r> In(?:to thy hands| peace)', en_)
        if not la.startswith('<h>Capitulum</h>') or not m: continue
        if not e: e = re.search(r'<r>℟\\.br\\.</r>', en_)
        x = COMPR9[compr9(d)]; H['Completorium'][i] = put(la[:m.start()] + x[0], en_[:e.start()] + x[1]); return
def compline(d, s, w, raw=False):
"""),
("""        if H.get('Prima'):
            H['Prima'] = [mart9(d) if r[0] == MPH9 else r for r in H['Prima']]""","""        complresp9(d, H)
        if H.get('Prima'):
            H['Prima'] = [mart9(d) if r[0] == MPH9 else r for r in H['Prima']]"""),
# B2 the Genealogies sung after the ninth responsory
("""        if gen: rows.append(P9('<h>Genealogia</h>\\n<n>%s</n>\\n%s' % (gen.get('rubric', ''), cf9(gen.get('text', '')))))
""","""        # 'Postea sequitur: Dóminus vobíscum. R. Et cum spíritu tuo. Inítium sancti Evangélii secúndum Matthæum. R. Glória tibi Dómine. Cap. 1.' (vol. 1
        # p. 211, pdf 297; the Epiphany, 'Sequéntia sancti Evangélii secúndum Lucam', p. 255, pdf 341): said, so shown as said
        mg = re.match(r'(Postea sequitur:) Dóminus vobíscum\\. ℟\\. Et cum spíritu tuo\\. (.+?)\\. ℟\\. Glória tibi Dómine\\. (Cap\\. \\d+\\.)$', (gen or {}).get('rubric', ''))
        if gen and mg: rows.append(P9('<h>Genealogia</h>\\n<n>%s</n>\\n%s<r>%s. %s</r>\\n<r>℟.</r> Glória tibi Dómine.\\n%s' % (mg.group(1), DV9L, mg.group(2), mg.group(3), cf9(gen.get('text', '')))))
        elif gen: rows.append(P9('<h>Genealogia</h>\\n<n>%s</n>\\n%s' % (gen.get('rubric', ''), cf9(gen.get('text', '')))))
"""),
("""            rows += mat_lessons9(d, M_, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], bset=ni, close='haec' if kk in ('nat-1225', 'nat-1228') and ni == 0 else None)
""","""            rows += mat_lessons9(d, M_, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], bset=ni, close='haec' if kk in ('nat-1225', 'nat-1228') and ni == 0 else None)
            if kk == 'nat-1225' and ni == 0:      # vol. 1 p. 203 (pdf 289)
                rows[-3] = P9(COMMON[rows[-3][0]].replace('<h>Lectio j</h>\\n', '<h>Lectio j</h>\\n<n>Tres Lectiones sequentes legantur sine titulo.</n>\\n', 1))
"""),
# B2 Lauds of Christmas and the Mass of the night
("""    for c in list(La.get('commem') or []) + list(comms):
        rows.append(comm9(c))
    rows.append(conclusio9(alle))
    return rows
def vesp2_9(""","""    for c in list(La.get('commem') or []) + list(comms):
        rows.append(comm9(c))
    rows.append(conclusio9(alle))
    if kk == 'nat-1225':
        # vol. 1 p. 212 (pdf 298): 'Finito Te Deum., si Missa immediate non sequatur, dicatur: V. Puer natus est nobis.'; p. 213 (pdf 299), after Lauds
        t0 = COMMON[rows[0][0]]; rows[0] = P9(t0.replace('<h>Incipit</h>\\n', '<h>Incipit</h>\\n⟦c⟧<n>Finito Te Deum., si Missa immediate non sequatur, dicatur:</n>\\n', 1))
        rows.append(P9(LAUDMISSA9))
    return rows
LAUDMISSA9 = '\\n'.join(['<h>Laudes cum Missa</h>',
    '⟦c⟧<n>Prædicto modo dicantur Laudes, quando Missa non celebratur inter Matutinum et Laudes. Quando vero Missa fuerit celebranda, statim post Te Deum. inchoetur; et dicta Communione In splendóribus., absque Versiculo et absque Deus in adjutórium. immediate inchoetur Antiphona j. Laudum.</n>',
    '⟦c⟧<n>Non dicatur Capitulum, neque Hymnus, neque ℣., sed immediate post quintam Antiphonam dicatur ad Benedictus Aña. Glória in excélsis Deo.</n>',
    '⟦c⟧<n>Repetita post Canticum Antiphona prædicta, dicat Sacerdos, qui cantavit Missam:</n>',
    '⟦c⟧<r>℣.</r> Dóminus vobíscum.', '⟦c⟧<r>℟.</r> Et cum spíritu tuo.', '⟦c⟧Orémus.',
    '⟦c⟧Da nobis, quæsumus Dómine Deus noster: ut qui Nativitátem Dómini nostri Jesu Christi mystériis nos frequentáre gaudémus, dignis conversatiónibus ad ejus mereámur perveníre consórtium: Qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.',
    '⟦c⟧<r>℟.</r> Amen.', '⟦c⟧<r>℣.</r> Dóminus vobíscum.', '⟦c⟧<r>℟.</r> Et cum spíritu tuo.', '⟦c⟧<n>Subjungat Diaconus:</n>', '⟦c⟧Ite missa est.', '⟦c⟧<r>℟.</r> Deo grátias.',
    '⟦c⟧<n>Et sic terminentur simul Missa et Laudes.</n>'])
def vesp2_9("""),
# Christmas Eve's Martyrology: the choir's own rubrics
("""def _rub9(t): return re.sub(r'\\s*⟪r⟫(.*?)⟪/r⟫\\s*', lambda m: '\\n<n>%s</n>\\n' % m.group(1).strip(), t)
""","""def _rub9(t):      # what the choir does at the Nativity of the Lord (Martyrologium O.P. 1890, 25 Dec., pdf 159: 'Prosternant se fratres, et facto signo a Prælato, surgant') stands for the choir also without the full rubrics
    return re.sub(r'\\s*⟪r⟫(.*?)⟪/r⟫\\s*', lambda m: '\\n%s<n>%s</n>\\n' % ('⟦c⟧' if re.match(r'hic altiori voce|Prosternant se fratres|here it is said in a louder|The brethren prostrate', m.group(1).strip()) else '', m.group(1).strip()), t)
"""),
])
sub('tools/b09/finish09.py',[("|^Dies infra|^Preces feriales|^Commemorátio|^Officium')","|^Dies infra|^Preces feriales|^Commemorátio|^Officium|^Finito Te Deum|^Prædicto modo dicantur Laudes|^Non dicatur Capitulum, neque|^Repetita post Canticum|^Subjungat Diaconus|^Et sic terminentur simul|^hic altiori voce|^Prosternant se fratres')     # the last eight: what the choir does on Christmas Eve and in Christmas night, shown to the choir also without the full rubrics")])
