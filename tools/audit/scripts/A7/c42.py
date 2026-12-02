from clus import *; from fx import get, add
# Vigil of St Andrew (S1129v, and its Graduale-page copy G369): Lesson 'Benedíctio Dómini' printed pp. 321-322 (pdf 199)
s = 'M39 pp. 321-322 (pdf 199)'
R = [('justítiæ: et índuit', 'justítiæ: Et índuit')]
w = "as printed (seen on the scan): 'zona justítiæ : Et índuit eum Dóminus corónam glóriæ' (capital after the colon; 'ætérnum : et circumcínxit' lower case)"
for k in ('S1129v', 'G369'):
    canon_entry(k, 0, R, s, w)
    en = get(RF, [k, 0, 'en'])
    assert en.endswith(' (AI translation)')
    if add(RF, [k, 0, 'en'], en[:-len(' (AI translation)')], s, "label moved out of the text into en_src (as S0920v, A4): the words '(AI translation)' were printed as part of the reading"): print('  +', k, 'en')
    if add(RF, [k, 0, 'en_src'], 'ai', s, "AI translation of the Missal's Latin (Eccli. 44-45 with Prov. 10: 6, departs from the Vulgate; RULINGS 27 Nov 23:00)", op='add'): print('  +', k, 'en_src')
