from clus import *; from fx import get, add
def lab(k, i, s, w):
    e = get(RF, [k, i])
    if e.get('en_src') == 'ai': return
    if add(RF, [k, i, 'en_src'], 'ai', s, w, op=None if 'en_src' in e else 'add'): print('  +', k, i, 'en_src')
# Matth. 13: 44-52 'quem qui invénit homo' (pp. 27*, 32*; = p. 38*, seen on the scan)
canon_entry('C45s', 1, [('qui ínvenit homo', 'qui invénit homo')], 'M39 p. 27* (pdf 381)', "'quem qui invénit homo' as printed (accent on the e, seen on the scan; as p. 38*)")
canon_entry('C55s', 1, [('qui ínvenit homo', 'qui invénit homo')], 'M39 p. 32* (pdf 384)', "'quem qui invénit homo' as printed (accent on the e, seen on the scan; as p. 38*)")
# Eccli. 51: 13-17 ends 'Proptérea confitébor, et laudem dicam tibi, Dómine Deus noster.' (p. 27*, seen); Vulgate 'et benedicam nomini Domini'
s = 'M39 p. 27* (pdf 381)'
w = "the Missal's Latin ends 'laudem dicam tibi, Dómine Deus noster' (seen on the scan; Vulgate 'benedicam nomini Domini'): English 'praise thee, O Lord our God' as S1122/S1202, not Douay 'bless the name of the Lord'"
if add(RF, ['C45s', 0, 'en'], get(RF, ['S1122', 0, 'en']), s, w): print('  + C45s 0 en')
for k in ('C45s', 'S1122', 'S1202'): lab(k, 0, s, "AI translation where the Missal's Latin departs from the Vulgate ('Dómine Deus noster', p. 27*; RULINGS 27 Nov 23:00)")
# 1 Cor. 7: 25-34 (p. 31*): 'Tempus breve est : Réliquum est' (capital, seen); Latin ends 'córpore, et spíritu : In Christo Jesu Dómino nostro.' (no v. 34b)
s = 'M39 p. 31* (pdf 383)'
canon_entry('C55s', 0, [('est: réliquum est', 'est: Réliquum est')], s, "'Tempus breve est : Réliquum est' as printed (capital, seen on the scan; as S0721)")
w = ("English as the Latin: it ends 'In Christo Jesu Dómino nostro' and has no 'But she that is married thinketh on the things of the world' (v. 34b); "
     "= S0721's English")
if add(RF, ['C55s', 0, 'en'], get(RF, ['S0721', 0, 'en']), s, w): print('  + C55s 0 en')
for k in ('C55s', 'S0721', 'S0118'): lab(k, 0, s, "AI translation where the Missal's Latin departs from the Vulgate (added 'In Christo Jesu Dómino nostro'; RULINGS 27 Nov 23:00)")
# C62s Votive of Corpus Christi, Lesson 1 Cor. 11 (p. 41*): 'Accípite, et manducáte : Hoc est corpus meum'
canon_entry('C62s', 0, [('manducáte: hoc est corpus', 'manducáte: Hoc est corpus')], 'M39 p. 41* (pdf 388)', "'manducáte : Hoc est corpus meum' as printed (capital H, seen on the scan; 'corpus', 'sánguine' lower case there)")
