from clus import *; from fx import get
# S1023b B. Bartholomew of Braganza (23 Oct): Ecce sacerdos printed in full on p. 595 (pdf 336), as the Commune p. 18* and the own prints
# pp. 614, 619, 624 (S1104, S1111, S1117): 'justus : Et in témpore', 'dedit illi : et testaméntum', 'misericórdiam suam, et',
# 'ætérnum : et dedit', 'magnum, et beatificávit', 'ipsíus : Et offérre'
la = get(RF, ['S1104', 0, 'la'])
copies(la, None, None, [('S1023b', 0)], 'M39 p. 595 (pdf 336)',
       "own print p. 595 (seen on the scan): 'justus : Et in témpore', 'dedit illi : et testaméntum', 'misericórdiam suam, et invénit', "
       "'ætérnum : et dedit', 'sacerdótium magnum, et beatificávit', 'ipsíus : Et offérre' (= S1104 p. 614)", '')
