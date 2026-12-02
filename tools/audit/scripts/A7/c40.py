from clus import *; from fx import get, add
import copy
# S0603 BB. Petri Sanz et Soc. (3 Jun), rubric p. 459 (pdf 268): 'Temp. Pasch. Officium Sancti tui, ut in Communi plurimorum
# Martyrum, pag. 15*. Post Trinitatem Officium Intret, pag. 14*' -> readings of Intret (C25s, pp. 14*-15*) and, in
# Paschaltide, of Sancti tui (C28s, p. 16*), as S0529b/S0602b (RULINGS 27 Nov 22:25). The site had Hebr. 7 / Matth. 24 (Confessor).
s = 'M39 p. 459 (pdf 268); pp. 14*-15* (pdf 375)'
w = ("rubric p. 459 (seen on the scan): 'Temp. Pasch. Officium Sancti tui, ut in Communi plurimorum Martyrum, pag. 15*. "
     "Post Trinitatem Officium Intret, pag. 14*': the readings of Intret (= C25s, Sap. 5: 16-20 and Matth. 5: 1-12), not Hebr. 7 / Matth. 24 (A4 open item)")
for i in (0, 1):
    print(add(RF, ['S0603', i], copy.deepcopy(get(RF, ['C25s', i])), s, w))
MF = 'data/masses.js'
print(add(MF, ['masses', 'S0603', 'readings', 0, 'type'], 'Lesson', 'M39 p. 14* (pdf 375)', "Sap. 5 is headed 'Léctio libri Sapiéntiæ' (a Lesson, as C25s)"))
pr = copy.deepcopy(get(MF, ['masses', 'S0529b', 'season', 'pasch', 'readings']))
print(add(MF, ['masses', 'S0603', 'season', 'pasch', 'readings'], pr, 'M39 p. 459 (pdf 268); p. 16* (pdf 376)',
          "rubric p. 459 'Temp. Pasch. Officium Sancti tui, ut in Communi plurimorum Martyrum, pag. 15*' (seen on the scan): Paschaltide readings "
          "Apoc. 19: 1-9 and Joan. 15: 5-11 of p. 16*, copied from S0529b/S0602b season.pasch (same Common, checked by A7)", op='add'))
