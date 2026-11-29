from clus import *
RR = [('me: ǽmulor enim', 'me: Æmulor enim')]
w = "'supportáte me : Æmulor enim vos' as printed (capital, unaccented; seen on the scan; CHECK.md #94, #101-#102, #111, #113)"
la = canon_entry('C51s', 0, RR, 'M39 p. 30* (pdf 383)', w)
T = 'S0210 S0102b S0323b S0413b S0427b S0503b S0512b S0520b S0620b S0723b S0904b S1030b S1116b S0609b'.split()
copies(la, None, None, [(k, 0) for k in T], 'M39 p. 30* (pdf 383)', 'Commune copy (2 Cor. 10: 17 - 11: 2, p. 30*): ' + w, '')
canon_entry('S1213', 0, RR, 'M39 p. 337 (pdf 207)', 'own print: ' + w)
