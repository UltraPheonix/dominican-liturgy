# CHECK.md DISAGREE items still open in the final state (each seen again on the scan crop)
from fx import get, add
OF, RF, MF = 'data/orations.js', 'data/readings33.js', 'data/memoriae.js'
def rep(fn, path, a, b, src, why):
    v = get(fn, path); assert v.count(a) == 1, (path, a, v.count(a))
    if add(fn, path, v.replace(a, b), src, why): print('  +', path)
# CHECK #96 (and the Collect and Secret of the same Mass): C79s De sancta Maria in Sabbato III, pp. 58*-59* (pdf 397)
for f in ('or', 'se', 'pc'):
    rep(OF, ['C79s', f, 0], 'semper Vírginis', 'semper vírginis', 'M39 pp. 58*-59* (pdf 397)',
        "'beátæ Maríæ semper vírginis' as printed (lower-case v in the Collect, Secret and Postcommunion of this Mass, seen on the scan; CHECK.md #96)")
# CHECK #117: memoria of the Octave of St John Baptist, Secret, pp. 474-475 (pdf 276)
rep(MF, ['0701|Octava S. Joannis Baptistæ', 'se', 0], 'illíus nativitátem', 'illíus Nativitátem', 'M39 pp. 474-475 (pdf 276)',
    "'cumulámus, illíus Nativitátem honóre débito' as printed (capital N, seen on the scan; CHECK.md #117)")
# CHECK #76: S0725 Epistle 1 Cor. 4, pp. 505-506 (pdf 291)
rep(RF, ['S0725', 0, 'la'], 'ómnium peripséma usque', 'ómnium perípsema usque', 'M39 pp. 505-506 (pdf 291)',
    "'ómnium perípsema usque adhuc' as printed (accent on the i, seen on the scan; CHECK.md #76)")
# CHECK Part 3 #14: Sap. 7 'Optávi, et datus est' (p. 452, pdf 265): the Missal has no 'Proptérea' (Vulgate 'Propterea optavi')
s = 'M39 p. 452 (pdf 265)'
for k in ('S0526', 'S0920', 'G481'):
    rep(RF, [k, 0, 'en'], 'Wherefore I wished', 'I wished', s,
        "the Missal's Lesson begins 'OPTAVI, et datus est mihi sensus' (seen on the scan), without the Vulgate's 'Proptérea': English without Douay's 'Wherefore' (CHECK.md Part 3 #14)")
    e = get(RF, [k, 0])
    if add(RF, [k, 0, 'en_src'], 'ai', s, "AI translation where the Missal's Latin departs from the Vulgate (no 'Proptérea'; RULINGS 27 Nov 23:00)", op=None if 'en_src' in e else 'add'): print('  +', k, 'en_src')
