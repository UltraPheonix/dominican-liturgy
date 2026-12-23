#!/usr/bin/env python3
"""obitus54.py: the Obits of the Masters of the Order and the four Anniversaries, announced at the Pretiosa of the 1954 Office (23 Dec. 2026).

"Si vero recitandus fuerit Obitus, vel Anniversarium, tunc antequam dicatur Commemoratio Fratrum, dicendum est: Obitus venerabilis Fratris N. ...
Et illico subjungat Lector: Item Commemoratio Fratrum" (Breviarium S.O.P. 1924, p. 217*, pdf 2115); the Psalm De profundis with its prayers after
Fidelium: pp. 21-22 (pdf 99-100). The day: "Si vero illo die mensis, qui pronuntiatus est in Martyrologio, aliquis Magister Ordinis obierit, vel
Anniversarium fuerit" (Martyrologium S.O.P. 1925, p. 397; Cæremoniale 1869, nn. 298 and 300): the day the Martyrology has just announced, which is the
morrow. Before this script the Anniversary stood on its own day, without the announcement, and the Obits were missing.
The list: 1924, pp. 217*-220* (pdf 2115-2118), compared with tools/b09/obitus09.py (1909, typed from the images) and with the Martyrology of 1925,
pp. 398-406; each difference looked at on the page. The Masters who died after 1924 are written by hand in the copy of that Martyrology (p. 398 and the
two leaves after the Index, pdf 216, 285, 286); their accents, except Frühwirth's, are ours. Run after pretiosa54.py (tools/office/after.sh)."""
import datetime, glob, hashlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + '/tools/b09')
import obitus09 as O9
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
# where the page of 1924 has other letters or accents than that of 1909
W = [('Septuagésimiquárti', 'Septuagesimiquárti'), ('Pipia, Sexagesimiprimi', 'Pipía, Sexagesimiprími'), ('Molendino', 'Molendíno'), ('Quinquagésimiséptimi', 'Quinquagesimiséptimi'),
     ('Vigesimiprimi', 'Vigesimiprími'), (' Quinti ', ' Quínti '), ('Britónis', 'Brítonis'), ('Xavierre Cæsaraugustáni, Quinquagésimisecúndi', 'Xaviérre Cæsaraugustáni, Quinquagesimisecúndi'),
     ('Olivieri', 'Oliviéri'), ('Quadragesimiprimi', 'Quadragesimiprími'), ('Stéphani Ususmáris,', 'Stéphani Ususmáris'), ('Petri de Palma,', 'Petri de Palma'), ('Leonárdi Státii Florentíni,', 'Leonárdi Státii Florentíni'),
     ('Simónis Lingoniénsis,', 'Simónis Lingoniénsis'), ('Claré Galli,', 'Claré Galli')]
OB = {}
for k, (la, en, n, p) in O9.OBITS.items():
    for a, b in W: la = la.replace(a, b)
    if k not in ((2, 21), (2, 23), (4, 21)): la = la.replace('fuit sanctæ Románæ', 'fuit Sanctæ Románæ')      # (the capital, as the page has it)
    OB[k] = (la, en, n, p, 'the page of 1924 prints "Vigesinóni", the Martyrology of 1925 (p. 404) "Vigesiminóni"' if k == (9, 21) else '')
M = ' Magístri Ordinis'; H = 'written by hand in the copy of the Martyrology of 1925 (%s)'
OB[12, 17] = ('Obitus venerábilis Fratris Hyacínthi Maríæ Córmier Aurelianénsis, Septuagesimiséxti' + M + '.', 'The obit of the venerable Brother Hyacinth Mary Cormier of Orléans, seventy-sixth Master of the Order.', 1, False, '')
OB[2, 9] = ('Obitus venerábilis Fratris Andréæ Frühwirth, Styríaci in Áustria, Septuagesimiquínti' + M + ': qui fuit Sanctæ Románæ Ecclésiæ Cardinális.', 'The obit of the venerable Brother Andrew Frühwirth, of Styria in Austria, seventy-fifth Master of the Order, who was a Cardinal of the holy Roman Church.', 1, True, H % 'p. 398 and pdf 285')
OB[5, 2] = ('Obitus venerábilis Fratris Ludovíci Theissling Alcmariénsis, Septuagesimiséptimi' + M + '.', 'The obit of the venerable Brother Louis Theissling of Alkmaar, seventy-seventh Master of the Order.', 1, False, H % 'pdf 285')
OB[6, 30] = ('Obitus venerábilis Fratris Emmanuélis Suárez, Hispáni, Octogésimi' + M + '.', 'The obit of the venerable Brother Emmanuel Suárez, a Spaniard, eightieth Master of the Order.', 1, False, H % 'pdf 286')
OB[8, 12] = ('Obitus venerábilis Fratris Bonaventúræ García de Paredes, Hispáni, Septuagesimioctávi' + M + '.', 'The obit of the venerable Brother Bonaventure García de Paredes, a Spaniard, seventy-eighth Master of the Order.', 1, False, H % 'pdf 286')
OB[9, 4] = ('Obitus venerábilis Fratris Martíni Stanislái Gillet, Galli, Septuagesiminóni' + M + '.', 'The obit of the venerable Brother Martin Stanislaus Gillet, a Frenchman, seventy-ninth Master of the Order.', 1, False, H % 'pdf 286')
AJ = 'Vincéntii Ajéllo Lucaniénsis in regno Neapolitáno, Septuagesimisecúndi' + M + '.'; OB[2, 4] = ('Obitus venerábilis Fratris ' + AJ, 'The obit of the venerable Brother Vincent Ajello of Lucania in the kingdom of Naples, seventy-second Master of the Order.', 1, False, '')
AN = {2: ('Anniversárium Patrum et Matrum. <n>Novem Lectiones.</n>', 'Anniversary of the Fathers and Mothers. <n>Nine lessons.</n>'),
      7: ('Anniversárium ómnium sepultórum in Cœmetériis nostris. <n>Novem Lectiones.</n>', 'Anniversary of all who are buried in our cemeteries. <n>Nine lessons.</n>'),
      9: ('Anniversárium familiárium et benefactórum Ordinis nostri. <n>Novem Lectiones.</n>', 'Anniversary of the familiars and benefactors of our Order. <n>Nine lessons.</n>'),
      11: ('Anniversárium ómnium Fratrum et Sorórum Ordinis nostri. <n>Novem Lectiones.</n>', 'Anniversary of all the Brothers and Sisters of our Order. <n>Nine lessons.</n>')}
PS = ('<r>Psalmus 129</r>\n§62.172d03480d\nRéquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.', '<r>Psalm 129</r>\n§62.172d03480e\nEternal rest give to them, O Lord: * and let perpetual light shine upon them.')
RO = ('⟦f⟧<n>Si recitatus fuerit Obitus alicujus Magistri Generalis, immediate post Fidélium ánimæ dicatur pro ejus anima Psalmus 129. De profúndis (ut in Psalterio ad Vesperas Feriæ quartæ), cum Versu Réquiem ætérnam, et in fine ℣. A porta ínferi.</n>',
      '⟦f⟧<n>If the obit of a Master General has been read out, immediately after Fidélium ánimæ there is said for his soul Psalm 129, De profúndis (as in the Psalter at Vespers of Wednesday), with the verse Réquiem ætérnam, and at the end ℣. A porta ínferi.</n>')
RA = ('⟦f⟧<n>Si recitatum fuerit Anniversarium, dicto Ps. De profúndis, ℣. A porta ínferi, Dominus vobiscum, Oremus, ut supra, sequitur Oratio:</n>',
      '⟦f⟧<n>If an Anniversary has been read out, when Ps. De profúndis, ℣. A porta ínferi, Dominus vobiscum and Oremus have been said as above, the prayer follows:</n>')
RB = ('⟦f⟧<n>Si eadem die Anniversarium et Obitus inciderint, sub una conclusione dicatur utraque Oratio, deinde: Requiéscant in pace. ℟. Amen.</n>', '⟦f⟧<n>If an Anniversary and an obit fall on the same day, both prayers are said under one conclusion, then: Requiéscant in pace. ℟. Amen.</n>')
VV = ('<r>℣.</r> A porta ínferi.\n<r>℟.</r> Erue Dómine ánimas eórum.\n⟦s⟧<r>℣.</r> Dóminus vobíscum.\n⟦s⟧<r>℟.</r> Et cum spíritu tuo.\n⟦l⟧<r>℣.</r> Dómine exáudi oratiónem meam.\n⟦l⟧<r>℟.</r> Et clamor meus ad te véniat.\nOrémus.\n',
      '<r>℣.</r> From the gate of hell.\n<r>℟.</r> Deliver their souls, O Lord.\n⟦s⟧<r>℣.</r> The Lord be with you.\n⟦s⟧<r>℟.</r> And with thy spirit.\n⟦l⟧<r>℣.</r> O Lord, hear my prayer.\n⟦l⟧<r>℟.</r> And let my cry come unto thee.\nLet us pray.\n')
RP = ('⟦f⟧<n>Pro pluribus Magistris Oratio sic dicátur:</n>', '⟦f⟧<n>For several Masters the prayer is said thus:</n>')
RQ = ('⟦f⟧<n>Post Orationem dicatur:</n>', '⟦f⟧<n>After the prayer there is said:</n>')
RV = ('⟦f⟧<n>Si vero recitandus fuerit Obitus, vel Anniversarium, tunc antequam dicatur Commemorátio Fratrum, dicendum est:</n>', '⟦f⟧<n>But if an obit or an Anniversary is to be read out, then before the Commemoration of the Brethren is said, there is to be said:</n>')
RL = ('⟦f⟧<n>Et illico subjungat Lector:</n>', '⟦f⟧<n>And at once the Reader adds:</n>')
def prayer(n, p):
    la = O9.prayer(n, p)[0]; w = 'Bishop' if p else 'Priest'
    return la, ('O God, who didst make thy servant flourish among the apostolic Priests in the dignity of a %s: grant, we beseech thee, that he may be joined also to their everlasting company. Through Christ our Lord.' % w if n == 1 else
                'O God, who didst make thy servants flourish among the apostolic Priests in the dignity of %ss: grant, we beseech thee, that they may be joined also to their everlasting company. Through Christ our Lord.' % w)
AM = ('\n<r>℟.</r> Amen.\nRequiéscant in pace.\n<r>℟.</r> Amen.', '\n<r>℟.</r> Amen.\nMay they rest in peace.\n<r>℟.</r> Amen.')
OA = ('Deus indulgentiárum Dómine, da animábus famulórum famularúmque tuárum, quorum anniversárium depositiónis diem commemorámus, refrigérii sedem, quiétis beatitúdinem et lúminis claritátem.',
      'O God, the Lord of pardons, grant to the souls of thy servants and handmaids, the anniversary of whose burial we commemorate, a place of refreshment, the blessedness of rest, and the brightness of light.')
PC = (' Per Christum Dóminum nostrum.', ' Through Christ our Lord.')
IT = ('Commemorátio Fratrum, Sorórum, Familiárium Benefactórum defunctórum Ordinis nostri.', 'Commemoration of the deceased Brethren, Sisters, Familiars and Benefactors of our Order.')
IT2 = ('Item Commemorátio Fratrum, Sorórum, Familiárium, Benefactórum defunctórum Ordinis nostri.', 'Also the Commemoration of the deceased Brethren, Sisters, Familiars and Benefactors of our Order.')
SRC = 'Brev. S.O.P. 1924, pp. 21-22 (pdf 99-100) and 217*-220* (pdf 2115-2118), read on the page images; the day: "illo die mensis, qui pronuntiatus est in Martyrologio" (Martyrologium S.O.P. 1925, p. 397; Cæremoniale 1869, n. 298)'
def main(a):
    lo, hi = a[:2] if len(a) > 1 else ('2026-12-23', '2099-12-31'); n = 0
    F = {f[-15:-5].replace('/', '-'): f for f in glob.glob(R + '/data/office/20??/*.json')}
    for day in sorted(F):
        if not lo <= day <= hi: continue
        s0 = open(F[day], encoding='utf-8').read(); d = json.loads(s0); B = d['b']; K = d.setdefault('k', {}); P = d['h'].get('Prima', [])
        nx = datetime.date.fromisoformat(day) + datetime.timedelta(1); fx = F.get(nx.isoformat())
        an = AN.get(nx.month) if fx and 'Defunctorum' in json.load(open(fx, encoding='utf-8'))['h'] else None; ob = OB.get((nx.month, nx.day))
        # what an earlier run, or the builder, has put there goes out first
        out = []
        for r in P:
            la = B.get(r[0], '')
            if la.startswith(('<h>In Anniversario Defunctorum</h>', '<h>Psalmus 129. De profúndis</h>')) or (la.startswith('<r>℣.</r> A porta ínferi.') and out is not None and 'Requiéscant in pace.' in la): continue
            out.append(r)
        i = next((q for q, r in enumerate(out) if B.get(r[0], '').startswith('<h>Commemoratio Defunctorum</h>')), None); z = next((q for q, r in enumerate(out) if 'Adjutórium nostrum in nómine Dómini.' in B.get(r[0], '') and i is not None and q > i), None)
        if i is None or z is None:
            if an or ob: print('obitus54: %s has no Pretiosa of the usual shape' % day)
            continue
        def put(la, en, why):
            B[hid(la)], B[hid('en' + en)] = la, en
            if why: K[hid(la)] = why
            return [hid(la), hid('en' + en)]
        A, E = B[out[i][0]].split('\n'), B[out[i][1]].split('\n'); why0 = K.get(out[i][0], '').split('; the Obit')[0]
        c = next(q for q, l in enumerate(A) if IT[0] in l or IT2[0] in l); A[2:c + 1], E[2:c + 1] = [IT[0]], [IT[1]]      # (the two lines of heading and rubric stay)
        if an or ob:
            L = ([an] if an else []) + ([(('Item ' + ob[0]) if an else ob[0], ('Also the' + ob[1][3:]) if an else ob[1])] if ob else [])
            A[2:3], E[2:3] = [RV[0]] + [x[0] for x in L] + [RL[0], IT2[0]], [RV[1]] + [x[1] for x in L] + [RL[1], IT2[1]]; src = SRC + ('; ' + ob[4] if ob and ob[4] else '')
            out[i] = put('\n'.join(A), '\n'.join(E), (why0 + '; ' if why0 else '') + 'the Obit or Anniversary: ' + src)
            hd = [('<h>Psalmus 129. De profúndis</h>', '<h>Psalm 129. De profúndis</h>')] + ([RO] if ob else [RA]) + [PS]
            pr = prayer(ob[2], ob[3]) if ob else None
            T = ([RA, RB, OA] if an else []) + ([RP] if ob and ob[2] > 1 else []) + ([pr] if ob else [])
            body = ('\n'.join(x[0] for x in T), '\n'.join(x[1] for x in T)) if ob else (OA[0] + PC[0], OA[1] + PC[1])
            am = [x.replace(w, q + '\n' + w) for x, w, q in zip(AM, ('Requiéscant in pace.', 'May they rest in peace.'), RQ)] if ob else AM      # (p. 22: "Post Orationem dicatur: Requiéscant in pace")
            out[z + 1:z + 1] = [put('\n'.join(x[0] for x in hd), '\n'.join(x[1] for x in hd), src), put(VV[0] + body[0] + am[0], VV[1] + body[1] + am[1], src)]
        else: out[i] = put('\n'.join(A), '\n'.join(E), why0)
        d['h']['Prima'] = out
        use = {y for rs in d['h'].values() for r in rs for y in r if y}; d['b'] = {k: v for k, v in d['b'].items() if k in use}; d['k'] = {k: v for k, v in d['k'].items() if k in use}
        s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if s != s0: open(F[day], 'w', encoding='utf-8').write(s); n += 1
    print('obitus54: %d Obits, %d days changed' % (len(OB), n)); return n
if __name__ == '__main__': main(sys.argv[1:])
