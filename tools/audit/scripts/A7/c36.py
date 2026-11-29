from clus import *
RR = [('prudéntes: sed quinque', 'prudéntes: Sed quinque'), ('secum: prudéntes vero', 'secum: Prudéntes vero'), ('sponsus: et quæ', 'sponsus: Et quæ')]
w = "capitals after the colon as printed: 'prudéntes : Sed quinque fátuæ', 'óleum secum : Prudéntes vero', 'venit sponsus : Et quæ parátæ' (seen on the scan, pp. 29*, 30*-31*; CHECK.md #95, #103)"
la = canon_entry('C51s', 1, RR, 'M39 pp. 30*-31* (pdf 383)', w)
T = 'C48s S0121 S0210 S0102b S0323b S0413b S0427b S0503b S0512b S0520b S0620b S0723b S0904b S1030b S1116b S0609b'.split()
copies(la, None, None, [(k, 1) for k in T], 'M39 pp. 29*, 30*-31* (pdf 382-383)', 'Commune copy (Matth. 25: 1-13, printed alike pp. 29* and 30*-31*): ' + w, '')
for k, p in (('S0213', 'M39 p. 383 (pdf 230)'), ('S1122', 'M39 p. 629 (pdf 353)'), ('S1125', 'M39 p. 633 (pdf 355)')):
    canon_entry(k, 1, RR, p, 'own print: ' + w)
