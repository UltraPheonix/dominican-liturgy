# applies my corrections to orig/viaticum.py -> viaticum.py ; every replacement must hit exactly once
import re
s=open('orig/viaticum.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# 1. the Gradual Psalms as the Cæremoniale n. 335 orders them at the Viaticum
i=s.index("# the prayers after each five of the Gradual Psalms"); j=s.index("def verses(name, n):"); s=s[:i]+'''# how the Gradual Psalms are said while the Sacrament is carried (Cæremoniale 1869, n. 335, p. 86, seen on the page): each with Glória Patri, without the Réquiem, the versicles and the prayers of the Breviary
E['g'] = 'The said Psalms are also said, without the Versicles and Prayers put in as above, and ending each with *Glory be to the Father*, while the most holy Sacrament is carried by way of Viaticum, and when it happens that it is carried back.'

'''+s[j:]
i=s.index("    pater = lambda whole, p:"); j=s.index("    if not a: grad = [dict(l, **VI) for l in grad]"); s=s[:i]+'''    grad = [L('R', 'Prædicti Psalmi etiam dicuntur, absque interjectis Versiculis et Orationibus ut supra, et terminando singulos per *Gloria Patri,* dum defertur SS. Sacramentum per modum Viatici, et quando contigit illud reportari.', E['g'],
              'Cæremoniale 1869, p. 86 (pdf 113)', sh='Each psalm ends with *Glória Patri*.',
              note='The Processional says only “the Gradual Psalms”. How they are said here is in the Order’s Cæremoniale (1869, n. 335): each with Glória Patri, without the Réquiem, the versicles and the prayers which the Breviary %s puts in for another occasion. The psalms are those of that Breviary.' % X('of 1909 (vol. 1, pp. 158*-159*)', 'of 1924 (pp. 139*-140*)'), **H)]
    for n in range(119, 134): grad += psalm(ed, n, GR) + [glo]
'''+s[j:]
r("    g0, g1 = X(brev('. 158*', 1464), brev('. 139*', 2037)), X(brev('. 159*', 1465), brev('. 140*', 2038)); H = dict(help=1, fold=GR)\n","    H = dict(help=1, fold=GR)\n")
r("    # the Gradual Psalms, as the Breviary of the edition sets them out\n","    # the Gradual Psalms: the words of the Breviary of the edition, each with Glória Patri (Cæremoniale 1869, n. 335)\n")
# 2. the two friars without surplices
r("sh='They go in this order: the candle-bearers; {a friar|a sister|a friar|a sister} without surplice, with a lantern and a small bell, which {he|she|he|she} rings; another, with holy water and with cruets of wine and water; the community, the juniors first; last, the priest with the '",
  "sh='They go in this order: the candle-bearers; two other {friars|sisters|friars|sisters} without surplices, one with a lantern and a small bell, which {he|she|he|she} rings, the other with holy water and with cruets of wine and water; the community, the juniors first; last, the priest with the '")
# 3. the stole
r("The book does not give the colour of the stole.'","The book does not give the colour of the stole; for Communion outside Mass the Cæremoniale (n. 566) asks for the colour of the Mass of the day, and never black.'")
# 4. the Communion that is not Viaticum
r("It does not say whether the asking of pardon is kept when the community is not there.'","It does not say whether the asking of pardon is kept when the community is not there, nor what becomes of the bell, the canopy and the procession; these are left out here, because the priest goes with one server.'")
# 5. when the Sacrament is carried back
r("'with the lights put out and without ringing the bell, unless the Body of the Lord is being carried back.')])","'with the lights put out and without ringing the bell, unless the Body of the Lord is being carried back.',\n        note='If the Sacrament is carried back, the Gradual Psalms are said on the way as before (Cæremoniale 1869, n. 335).' if a else 'If the Sacrament is carried back after Viaticum, the Gradual Psalms are said on the way as before (Cæremoniale 1869, n. 335).')])")
open('viaticum.py','w',encoding='utf-8').write(s)
