from clus import *; from fx import get, add
# C18s Lesson Sap. 10: 10-14, p. 10* (pdf 373): the Missal's Latin 'Justum dedúxit Dóminus ... Dóminus Deus noster' departs
# from the Vulgate ('Haec profugum irae fratris justum deduxit'); the English must follow it (RULINGS 27 Nov 23:00, p. 541)
s = 'M39 p. 10* (pdf 373)'
en = get(RF, ['S0827', 0, 'en'])
w = ("English follows the Missal's Latin 'JUSTUM dedúxit Dóminus per vias rectas ... claritátem ætérnam, Dóminus Deus noster' (seen on the scan), "
     "not Douay 'She conducted the just, when he fled from his brother's wrath'; same Latin and English as S0825/S0827 (A4), AI translation (RULINGS 27 Nov 23:00)")
print(add(RF, ['C18s', 0, 'en'], en, s, w))
print(add(RF, ['C18s', 0, 'en_src'], 'ai', s, 'label: ' + w, op='add'))
