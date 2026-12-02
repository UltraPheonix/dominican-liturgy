from fx import get, add
import copy
RF, OF = 'data/readings33.js', 'data/orations.js'
A, B = 'At that time: After these things the Lord appointed', 'At that time: The Lord appointed'
s = 'M39 p. 25* (pdf 380)'
w = ("the Missal's Gospel begins 'IN illo témpore : Designávit Dóminus et álios septuagínta duos' (seen on the scan), without the Vulgate's "
     "'Post hæc autem': English without Douay's 'After these things'")
K = 'S0425 S0719 S0731 S0802 S1018 S0119b S0225b S0717b S0428b S0428'.split()
for k in K:
    v = get(RF, [k, 1, 'en']); assert v.startswith(A), k
    if add(RF, [k, 1, 'en'], B + v[len(A):], s, w): print('  +', k)
# S1012b B. Dominic Spadafora: rubric p. 579 (pdf 328) 'Officium Os justi, de Communi Confessoris non Pontificis, pag. 23*, cum Evangelio
# Designávit Dóminus, pag. 25*' -> readings33 entry with the Missal's text (as S0119b, which has the same rubric, p. 358)
L = copy.deepcopy(get(RF, ['S0119b']))
assert L[0]['ref'] == 'Ecclesiasticus 31: 8-11' and L[1]['ref'] == 'Lucas 10: 1-9'
L[1]['en'] = B + L[1]['en'][len(A):]
if add(RF, ['S1012b'], L, 'M39 p. 579 (pdf 328); pp. 23*-25* (pdf 379-380)',
       "rubric p. 579 (seen on the scan): 'Officium Os justi, de Communi Confessoris non Pontificis, pag. 23*, cum Evangelio Designávit Dómi[nus], pag. 25*': "
       "the Missal's Lesson Eccli. 31 (p. 23*) and Gospel Luc. 10: 1-9 (p. 25*), copied from S0119b (same rubric, p. 358; both checked on the scan by A7); "
       "without an entry the page showed Bible text by reference (CHECK.md #114 note)", op='add'): print('  + S1012b')
# CHECK.md #81: S0719 Postcommunion English = St Dominic Missal 1959 (dm_prayers.json key 0719, OCR 'm;:i.y', 'Your. cdnfessor' read 'may', 'Your confessor')
pc = get(OF, ['S0719', 'pc'])
dm = ('We beseech You, almighty God, that we who have received this heavenly food may, through the pleading of blessed Vincent, Your confessor, '
      'be shielded from all adversity. Through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, world without end.')
if add(OF, ['S0719', 'pc', 1], dm, 'M39 p. 499; St Dominic Missal 1959 (19 July)',
       "the St Dominic Missal 1959 prints English for this Postcommunion (tools/orat39/dm_prayers.json 0719, xpc; Latin = the Missal's): verbatim, with the site's expanded conclusion; "
       "RULINGS: AI only where the 1959 Missal has none (CHECK.md #81)"): print('  + S0719 pc en')
if add(OF, ['S0719', 'en_src', 'pc'], 'dm', 'St Dominic Missal 1959 (19 July)', 'label: English from the St Dominic Missal 1959 (CHECK.md #81)'): print('  + S0719 en_src pc')
