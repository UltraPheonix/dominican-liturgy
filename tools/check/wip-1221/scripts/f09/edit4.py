exec(open('/tmp/f09/edit1.py').read().split('# --- finish24')[0])
B='tools/b09/build.py'
s=open(R+B,encoding='utf-8').read(); i=s.index("LAUDMISSA9 = '"); j=s.index('def vesp2_9('); 
new='''LAUDMISSA9 = '\\n'.join(['<h>Quando Missa fuerit celebranda</h>',      # the rubric's own words, vol. 1 p. 213 (pdf 299)
    '<n>Prædicto modo dicantur Laudes, quando Missa non celebratur inter Matutinum et Laudes. Quando vero Missa fuerit celebranda, statim post Te Deum. inchoetur; et dicta Communione In splendóribus., absque Versiculo et absque Deus in adjutórium. immediate inchoetur Antiphona j. Laudum.</n>',
    '<n>Non dicatur Capitulum, neque Hymnus, neque ℣., sed immediate post quintam Antiphonam dicatur ad Benedictus Aña. Glória in excélsis Deo.</n>',
    '<n>Repetita post Canticum Antiphona prædicta, dicat Sacerdos, qui cantavit Missam:</n>',
    '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', 'Orémus.',
    'Da nobis, quæsumus Dómine Deus noster: ut qui Nativitátem Dómini nostri Jesu Christi mystériis nos frequentáre gaudémus, dignis conversatiónibus ad ejus mereámur perveníre consórtium: Qui tecum vivit.',
    '<r>℟.</r> Amen.', '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', '<n>Subjungat Diaconus:</n>', '<r>℣.</r> Ite missa est.', '<r>℟.</r> Deo grátias.',
    '<n>Et sic terminentur simul Missa et Laudes.</n>'])
LAUDMISSA9_EN = '\\n'.join(['<h>When Mass is to be celebrated</h>',
    '<n>Lauds are said in the aforesaid manner when Mass is not celebrated between Matins and Lauds. But when Mass is to be celebrated, it is begun at once after the Te Deum; and when the Communion In splendóribus has been said, the first antiphon of Lauds is begun at once, without the versicle and without Deus in adjutórium.</n>',
    '<n>Neither chapter, nor hymn, nor versicle is said, but directly after the fifth antiphon there is said at the Benedictus the antiphon Glory to God in the highest.</n>',
    '<n>When this antiphon has been repeated after the canticle, the priest who sang the Mass says:</n>',
    '<r>℣.</r> The Lord be with you.', '<r>℟.</r> And with thy spirit.', 'Let us pray.',
    'Grant us, we beseech thee, O Lord our God: that we who rejoice to keep in these mysteries the Nativity of our Lord Jesus Christ, may by worthy living deserve to come to his fellowship: who liveth and reigneth with thee.',
    '<r>℟.</r> Amen.', '<r>℣.</r> The Lord be with you.', '<r>℟.</r> And with thy spirit.', '<n>The deacon adds:</n>', '<r>℣.</r> Go, the Mass is ended.', '<r>℟.</r> Thanks be to God.',
    '<n>And so the Mass and Lauds end together.</n>'])
'''
s=s[:i]+new+s[j:]
open(R+B,'w',encoding='utf-8').write(s)
sub(B,[("""'<h>Incipit</h>\\n⟦c⟧<n>Finito Te Deum.""","""'<h>Incipit</h>\\n<n>Finito Te Deum."""),
("rows.append(P9(LAUDMISSA9))","rows.append(put(LAUDMISSA9, LAUDMISSA9_EN))"),
("""rows[-3] = P9(COMMON[rows[-3][0]].replace('<h>Lectio j</h>\\n', '<h>Lectio j</h>\\n<n>Tres Lectiones sequentes legantur sine titulo.</n>\\n', 1))""",
 """rows[-3] = P9(re.sub(r'^(<h>Lectio \\w+</h>\\n)', r'\\1<n>Tres Lectiones sequentes legantur sine titulo.</n>\\n', COMMON[rows[-3][0]]))"""),
# the psalms of 1 and 5 January: no 1924
("# vol. 1 pp. 230-234: pp. 232-233 (Pss. 44 and 86) are missing from the scan; the two psalms as the Breviarium S.O.P. 1924 prints the same day (note on 1 Jan.)",
 "# vol. 1 p. 230 (2, 18, 23), p. 234 (47, 86), pp. 235-236 (95-97); p. 233, with the first psalm of the II Nocturn, is missing from the scan: Ps. 44 as the Antiphonarium O.P. 1862, t. 1 (pdf 225), prints it beside the same two others (Ant. iv. ... Ps. Eructávit.; Ant. v. Suscépimus, cum Ps. Magnus Dóminus; Ant. vj. Homo, cum Ps. Fundaménta)"),
])
# --- Compline: the Alleluia of the Responsoria Horarum
s=open(R+B,encoding='utf-8').read(); i=s.index("def complof9(d):"); j=s.index("def complresp9(d, H):")
new='''def complof9(d):
    """the Office whose Vespers are said on d, and so its Compline: (the entry of off9, its day), or (None, None) when it is of the season
    (the Sunday, the feria). By vpair9; where that leaves the day to the Proper of Time, by its own entry"""
    dn = d + datetime.timedelta(days=1); r = vpair9(d); A, B = off9(d), off9(dn)
    if r in ('v1', 'split'): return B, dn
    if r in ('v2', 'oct'): return A, d
    if r: return None, None                      # 'splitsun': a Capitulo de Dominica; 'v2s': the Sunday's II Vespers
    TD = {'kind': 'tempus', 'cls': 4}
    ev = eve9(d)
    if ev and ev[0] in TOTUM9: return TD, dn     # I Vespers of a Totum Duplex of the Proper of Time
    if key9(d) in TOTUM9 and proper9_ok(d): return TD, d
    if animarum9(d) and B['kind'] == 'feast': return B, dn       # vol. 2 p. 943: the Vespers after All Souls are of the following Office
    if A['kind'] == 'feast' and A['cls'] > 1: return A, d        # a feast of three lessons ends at None (§ XIII n. 1)
    return None, None
def proper9_ok(d):
    """the day's Proper of Time is what is said (a Friday after the octave of Corpus Christi kept by a Duplex is not)"""
    return not (key9(d) == 'pt0-5' and any(RV.get(c['rank'] or '', 0) >= 3 for c in ECAL.get(d, [])))
def compr9(d):
    """which short responsory Compline has. 'R. In manus tuas. per totum annum dicantur ad Completorium, nisi aliter signetur' (vol. 1 p. 293, pdf 379).
    Otherwise signed:
    (1) p. 152 (pdf 238), under the heading 'A SABBATO POST CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE': 'Sequens R. In pace. dicatur tantum in
    Sabbatis et Dominicis diebus, in festis Duplicibus et Totis Duplicibus ad utrumque Completorium, et infra Octavas Solemnes. (Ceteris autem
    diebus, dicatur R. In manus., pag. 150.)' (Ordo 1913, 8 Feb., the Saturday after Ash Wednesday: 'In Compl. dic. R. In pace usque ad Sab. ante
    Dom. in Pass. exclus.');
    (2) p. 153 (pdf 239), 'A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM DOMINI EXCLUSIVE': 'omisso Glória Patri., reincipitur R. In manus. (In
    Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)';
    (3) p. 153, 'A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN': with the double Allelúia;
    (4) Christmas: 'Ab hac die usque in crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria Horarum cum Allelúia' (p. 214, pdf 300);
    from the first Compline: 'In Nativitate Domini. Ad I. Completorium. R. In manus tuas. cum Allelúia. quotidie dicatur usque ad Octavam diem
    Epiphaniæ inclusive, etiam in Festo et in Octava Sanctorum Innocentium Martyrum' (Completorium S.O.P. 1911, p. 40); the Innocents (p. 771, pdf 857);
    13 Jan. (p. 287, pdf 373);
    (5) Compline's is one of the Responsoria Horarum ('a Fratre qui scriptus est ad Responsoria Horarum ... addito vel omisso Allelúia., juxta
    Rubricas', Completorium 1911, pp. 7-8). A Totum Duplex: 'Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici ALLELUIA,
    præterquam a Septuagesima usque ad Pascha' (§ XVI, pdf 51). Solemn Octaves: 'dicuntur quotidie (extra Septuagesimam tamen) cum ALLELUIA; quod
    etiam servetur in festis Duplicibus, et in Octavis aut festis Simplicibus, infra Octavas Solemnes occurrentibus' (§ XXII n. 2, pdf 55); on their
    Sundays the Office is of the Octave (§ XXII n. 6), but in Advent it is of the Sunday, from the Chapter of the Saturday's Vespers, and the
    Octave counts there as a Simplex one (§ XXII n. 5), 'absque ALLELUIA' (§ XXI n. 3; Ordo 1913, 14 Dec.: 'RR. hor. sine Allel.')"""
    n = (easter(d.year) - d).days; md = d.strftime('%m%d')
    if md >= '1224' or md <= '0113' or -54 <= n <= -6: return 'al'
    o, od = complof9(d)
    if 16 <= n <= 43: return 'pace' if d.weekday() in (5, 6) or (o and o['cls'] >= 3) or (o and in_solemn_oct9(od)) else 'manus'
    if 4 <= n <= 15: return 'manus' if o else 'manus0'
    if n <= 0 or n > 64:      # outside Septuagesima (its Saturday, n = 64, is after the last Allelúia) to Easter
        if o and (o['cls'] >= 4 or o['cls'] == 3.5 or in_solemn_oct9(od)): return 'al'
    return 'manus'
'''
s=s[:i]+new+s[j:]
open(R+B,'w',encoding='utf-8').write(s)
sub('tools/b09/finish09.py',[("|^Finito Te Deum|^Prædicto","|^Prædicto"),("# the last eight:","# the last seven:")])
