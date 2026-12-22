#!/usr/bin/env python3
"""1954: the misprints and the reader's slips settled on the page images (17 Dec 2026), on the finished days (after finish24.py, before
posture.py; a second run changes nothing). Each: the text as it stood, the text now, why, with the page that shows the right form.
Kept as printed, though they looked wrong (the same in the other books): "Simus perénnes cælibes" (1909 p. 2, 1962); "canéntes te duc laude" (1909
vol. 1, pdf 1147; 1962); "ut sole luna" (1909); "in illórum víncula súffici" (p. 1061: to be put in their place); "In te vite datur vitæ" (p. 1679: Christ the
vine); "Homilía sancti Robérti Bellarmíno Epíscopi" (1962 II p. 709)."""
import glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
FIX = [
 ('Dómino Jesu Christo. Tu autem Dómine miserére nostri. Tu autem Dómine miserére nostri.', 'Dómino Jesu Christo. Tu autem Dómine miserére nostri.', 'the ending had been added twice (p. 390, pdf 468: once at the end of each lesson; 22 Dec 2026)'),
 ('quod décidéit:', 'quod décidit:', 'a slip of the reader corrected on the page image (pdf 822; 22 Dec 2026)'),
 ('nomen ejus Sáuel:', 'nomen ejus Sámuel:', 'a slip of the reader corrected on the page image (pdf 830; 22 Dec 2026)'),
 ('Idícrco jurávi', 'Idcírco jurávi', 'a slip of the reader corrected on the page image (pdf 832; 22 Dec 2026)'),
 ('et egrésus est Israël', 'et egréssus est Israël', 'a slip of the reader corrected on the page image (pdf 833; 22 Dec 2026)'),
 ('et ir cubículum', 'et in cubículum', 'misprint of the book corrected (pdf 1515): the page prints "ir"; 1909 (vol. 1 pdf 1030, seen) and the Vulgate (Cant. 3:4): "in"'),
 ('semper com monére', 'semper commonére', 'a slip of the reader corrected on the page image (pdf 1557, 1560; 22 Dec 2026)'),
 ('quem subvelámine', 'quem sub velámine', 'a slip of the reader corrected on the page image (pdf 1557, 1560; 22 Dec 2026)'),
 ('codícibus áditum est', 'codícibus ádditum est', 'a slip of the reader corrected on the page image (pdf 1569; 22 Dec 2026)'),
 ('dies factus eset', 'dies factus esset', 'a slip of the reader corrected on the page image (pdf 1615; 22 Dec 2026)'),
 ('cétero córporo', 'cétero córpore', 'a slip of the reader corrected on the page image (pdf 1642; 22 Dec 2026)'),
 ('et in et triumphávit', 'et in te triumphávit', 'misprint of the book corrected (pdf 1673): 1909 (vol. 2 pdf 866, seen): "in te"'),
 ('Ad præséntem esse dúbitas', 'An præséntem esse dúbitas', 'misprint of the book corrected (pdf 1739): 1909 (vol. 2 pdf 929, seen): "An"'),
 ('erémovivens', 'erémo vivens', 'a slip of the reader corrected on the page image (pdf 1758; 22 Dec 2026)'),
 ('sæculi princi pibus', 'sæculi princípibus', 'a slip of the reader corrected on the page image (pdf 1778; 22 Dec 2026)'),
 ('quas jam ut inhærérent', 'quasi jam ut inhærérent', 'a slip of the reader corrected on the page image (pdf 1036; 22 Dec 2026)'),
 ('descéndere dignántur, quia scílicet non coram occidénte se obmútuit', 'descéndere dignátur, qua scílicet non coram tondénte, sed coram occidénte se obmútuit',
  'misprint of 1924 (p. 374: "dignántur, quia scílicet non coram occidénte", a line left out) corrected from the Breviary of 1962, I, the same lesson (pdf 119)'),
 ('quo templum dedicátum est. Judæi solémniter', 'quo templum dedicátum est, Judæi solémniter', 'misprint of 1924 (p. 519: "est. Judæi") corrected from the Breviary of 1909 (vol. 1, pdf 495)'),
 ('ramos palmárum. et processérunt', 'ramos palmárum, et processérunt', 'misprint of 1924 (p. 522: "palmárum. et") corrected from the Breviary of 1909 (vol. 1, pdf 498)'),
 ('numquid auferebátis. Dómino potestátem', 'numquid auferebátis Dómino potestátem', 'a speck read as a full stop (p. 522); so the Breviary of 1909 (vol. 1, pdf 498)'),
 ('erant omnes pári ter sedéntes', 'erant omnes páriter sedéntes', 'the word divided at the line end without a hyphen (pdf 778)'),
 ('<r>Ant.</r> Grátia super grátiam múlier$', '<r>Ant.</r> Grátia super grátiam múlier sancta et pudoráta: omnis autem ponderátio non est digna continéntis ánimæ.',
  'the antiphon runs on into the second column of p. 125* (pdf 2025)'),
 ('Et réliqua. Homilía sancti Gregórii Papæ', 'Et réliqua.\n<r>Homilía sancti Gregórii Papæ</r>', 'the title of the homily had run on to the Gospel (p. 892)'),
 ('Suavíssimâ fragrántiâ. O\n\nMargaríta, pátriæ', 'Suavíssimâ fragrántiâ.\n\nO Margaríta, pátriæ', 'the O of the strophe stood at the end of the one before (1962, I p. 873)'),
 ('(Sérmo 47 de diversis)', '(Sermo 47 de diversis)', 'a speck read as an accent (p. 1402)'),
 ('In tribus Nocturnis Psalli, Antiphonæ', 'In tribus Nocturnis Psalmi, Antiphonæ', "the reader's slip corrected: Psal-mi divided at the line end (pdf 1820)"),
 ('Et laudamus nomen tuum in sæculum', 'Et laudámus nomen tuum in sæculum', "the reader's slip corrected: the accent of the Te Deum (p. 10, pdf 86, read on the page image 22 Dec 2026)"),          # the days built before 17 Dec. 2026; the others by b24/slips24.py
 ('quæ in fine Hora rum dici', 'quæ in fine Horarum dici', "the reader's slip corrected: a word divided at the line end (p. 1749)"),
 ('Assúmpit Jesus Petrum', 'Assúmpsit Jesus Petrum', 'misprint of 1924 (p. 1490, pdf 1566, at Lauds: "Assúmpit", a letter lost) corrected from the same antiphon at Vespers, p. 1478 (pdf 1554): "Assúmpsit"'),
 ('et in psálmis jubilémus ei', 'et in psalmis jubilémus ei', 'misprint of 1924 (p. 1, pdf 77: "psálmis", an accent on a word of two syllables) corrected from the same psalm on p. 56 (pdf 134)'),
 ('Semper hi errant corde ipsi vero', 'Semper hi errant corde: ipsi vero', 'the sign after "corde" has not taken ink on p. 2 (pdf 78), its place is empty: the colon as the same psalm has it on pdf 509, 554 and 589 (p. 56, pdf 134, prints a semicolon)'),
]
# the stop at the end of the line, left out on the page of 1924 or set as a comma (Joseph, 17 Dec 2026); the Breviary of 1909 has the stop in every one
ENDS = {
 '℣. Ex Sion spécies decóris ejus,': '82',
 'Ant. Diffúsa est grátia in lábiis tuis: proptérea benedíxit te Deus in ætérnum': '333',
 'Ant. Deus judex justus, júdica nos secúndum innocéntiam nostram': '364',
 'Novum genus poténtiæ; Aquæ rubéscunt hydriæ, Vinúmque jussa fúndere, Mutávit unda oríginem,': '438',
 '℣. Vídimus stellam ejus in Oriénte': '439',
 'Pœnas cucúrrit fórtiter Et sústulit viríliter: Pro te profúndens sánguinem Ætérna dona póssidet': '1942',
 '℣. Neque irrídeant me inimíci mei: étenim univérsi, qui sústinent te, non confundéntur,': '471',
 '℟. In loco páscuæ ibi me collocávit': '158',
 'Ant. O Virgo máxima glória præstans, cujus sacra stata orbis univérsus hodiérna die célebrat, quam Angeli cum láudibus éfferunt, ac céteri supérni cives admirántur: age apud Deum, quo mentes nostræ semper divínis præcéptis obtémperent, nosque virtútibus aliísque bonis áugeat': '1279',
 'Da tempus acceptábile, Et pœnitens cor tribue: Convértat ut benígnitas Quos longa suffert píetas': '545',
 'Da tempus acceptábile, Et pœnitens cor tríbue: Convértat ut benígnitas Quos longa suffert píetas': '548',
 'Ant. Dómine lábia mea apéries: et os meum annuntiábit laudem tuam': '557',
 'Ant. Si in dígito Dei ejício dæmónia, profécto pervénit in vos regnum Dei,': '103',
 '℟. Tota die contristátus ingrediébar, Dómine, quóniam ánima mea impléta est illusiónibus: * Et vim faciébant qui quærébant ánimam meam,': '591',
 '℟. Et vim faciébant qui quærébant ánimam meam,': '591',
 '℟. Et a córnibus unicórnium humilitátem meam': '595',
 '℟. Dicit Mater Jesu ad illum: Fili quid fecísti nobis sic? * Ecce Pater tuus et ego doléntes quærebámus te': '1237',
 '℟. Ecce Pater tuus et ego doléntes quærebámus te': '1237',
 'Quadragínta annis próximus fui generatióni huic, et dixi: Semper hi errant corde': '134',
 'Ant. Qui sunt hi sermónes, quos confértis ad ínvicem ambulántes, et estis tristes? Allelúia, allelúia': '680',
 '℟. Tuum gloriósum recólimus triúmphum, allelúia': '1315',
 'Auróra cæli púrpura Aspérge rorem flóribus: Pii triúmphos éxplica Circúmdatos fulgóribus': '1341',
 '℟. Captívam duxit captivitátem, allelúia': '746',
 'Ant. Adorémus Sacerdótem magnum Christum, * In solemnitáte sancti Præsulis Antoníni, allelúia': '1355',
 'Ant. Adorémus Sacerdótem magnum Christum, In solemnitáte sancti Præsulis Antoníni, allelúia': '1355',
 'Ant. In solemnitáte sancti Præsulis Antoníni, allelúia': '1355',
 '℣. Flos in florum virens aréola bina gaudet sortis auréola': '1383',
 'Gaude mater Ecclésia, Lætam agens memóriam, Quæ novæ prolis gáudia Mittis ad cæli cúriam': '1552',
 'Ant. Sancte Paule Apóstole, prædicátor veritátis et Doctor Géntium, intercéde pro nobis ad Deum, qui te elégit': '1451',
 'Ant. Non abiérunt in consílio impiórum: sed in lege Dómini fuit volúntas eórum': '1960',
 '℟. Et gloriámini omnes recti corde': '1486',
 'Ant. Satagébat ígitur Martha soror Maríæ Magdalénæ circa ministéria: quæ sedens secus pedes Dómini audiébat verba oris ejus': '2005',
 '℟. Isti sunt viri sancti, quos elégit Dóminus in caritáte non ficta, et dedit illis glóriam sempitérnam: * Quorum doctrína fulget Ecclésia, ut sole luna,': '1615',
 '℟. Quorum doctrína fulget Ecclésia, ut sole luna,': '1615',
 'Ant. Iste Sanctus digne in memóriam vértitur hóminum, qui ad gáudium tránsiit Angelórum': '123',
 '℣. Prótege Dómine pópulum tuum, et Apostolórum tuórum patrocínio confidéntem': '1785',
}
# lines of ENDS whose stop stands in the Breviary of 1924 itself (read on the page images, 21 Dec 2026)
OWN24 = {('438',): 'the stop at the end of the strophe, a comma on the page (p. 361, pdf 439), as the same strophe is printed p. 347 (pdf 425): "Mutávit unda oríginem."'}
# a space before a stop: the reader gave the wide setting of a justified line ("tenére : ut" at the end of a full line, beside "florébit: sicut" and "ádditur: Et", p. 95*, pdf 1995); the book has none
SPACE = re.compile(r'(?<=[a-zà-ÿæœǽ]) (?=[:;,!?](?:[ \n<]|$))')
pl = lambda x: re.sub(r'<[^>]+>|⟦\w*⟧', '', x).strip()
def ends(w):
    out = [re.sub(r',?$', '.', l, count=1) if pl(l) in ENDS else l for l in w.split('\n')]          # (count: a comma at the end gave two stops)
    return '\n'.join(out), sorted({ENDS[pl(l)] for l in w.split('\n') if pl(l) in ENDS})
# whole lines: (the Latin line or its beginning, what to do): 'drop', or the words before which it is divided, in Latin and in English
LINES = [('<r>℟.</r> Et cum spíritu tuo. Orémus.', 'drop', 'said already, with its two forms, in the lines before'),
         ('<r>℣.</r> Creátor ómnium rerum Deus', (' Líbera me Dómine de morte ætérna', re.compile(r' (?=Deliver me, O Lord)')), 'the responsory begun again stands in a line of its own')]
def lines(a, e):
    A, E = a.split('\n'), e.split('\n'); why = []
    if len(A) != len(E): return a, e, why
    X = []
    for x, y in zip(A, E):
        f = next((q for q in LINES if x.startswith(q[0])), None)
        if f and f[1] == 'drop' and x == f[0]: why.append(f[2]); continue
        if f and f[1] != 'drop' and f[1][0] in x:
            i = x.index(f[1][0]); m = f[1][1].search(y); y1, y2 = (y[:m.start()], y[m.end():]) if m else (y, 'English in preparation')
            X += [(x[:i], y1), ('<r>℟.</r>' + x[i:], '<r>℟.</r> ' + re.sub(r'^<r>[^<]*</r> ', '', y2))]; why.append(f[2]); continue
        X.append((x, y))
    return '\n'.join(x for x, _ in X), '\n'.join(y for _, y in X), why
def main():
    n = {}
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if not d.get('fin'): continue
        B, K, ch = d['b'], d.get('k') or {}, False
        for rows in d['h'].values():
            for r in rows:
                a = B.get(r[0], '')
                a2, e2, w2 = lines(a, B.get(r[1], '') if len(r) > 1 else a)
                if w2:
                    i, j = hid(a2), hid('en' + e2); B[i] = a2; B[j] = e2; q = K.get(r[0]); K[i] = '; '.join(([q] if isinstance(q, str) else []) + w2); r[0] = i; r[1] = j; a = a2; ch = True; n['lines'] = n.get('lines', 0) + 1
                w = SPACE.sub('', a); why = []
                if w != a: n['space before a stop'] = n.get('space before a stop', 0) + 1
                for o, x, y in FIX:
                    if o.endswith('$'): z = '\n'.join(x if l == o[:-1] else l for l in w.split('\n'))     # ($: a whole line)
                    else: z = w.replace(o, x)
                    if z != w: w = z; why.append(y); n[o] = n.get(o, 0) + 1
                z, pg = ends(w)
                if pg: w = z; why.append(OWN24.get(tuple(pg)) or 'the stop at the end of the line, left out on the page (pdf %s), as in the Breviary of 1909' % ', '.join(pg)); n['final stop'] = n.get('final stop', 0) + 1
                if w == a: continue
                i = hid(w); B[i] = w; k = K.get(r[0]); ch = True
                note = '; '.join(([k] if isinstance(k, str) else []) + why)
                if note: K[i] = note
                if len(r) > 1 and r[1] == r[0]: r[1] = i
                elif 'Et réliqua.\n<r>Homilía sancti Gregórii Papæ' in w:                 # its English line, the same place
                    E, A = B[r[1]].split('\n'), w.split('\n'); q = A.index('<r>Homilía sancti Gregórii Papæ</r>')
                    if len(E) == len(A) - 1: E.insert(q, '<r>Homily of Saint Gregory, Pope</r>'); j = hid('en' + '\n'.join(E)); B[j] = '\n'.join(E); r[1] = j
                r[0] = i
        if ch:
            use = {x for rows in d['h'].values() for r in rows for x in r if x}
            d['b'] = {k: v for k, v in B.items() if k in use}; d['k'] = {k: v for k, v in K.items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    for k, v in n.items(): print(v, k)
    if not n: print('fix24: nothing to change')
if __name__ == '__main__': main()
