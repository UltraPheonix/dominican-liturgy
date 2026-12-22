# The Commendation of the soul of a dying friar or sister, and what is said when the soul has departed: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images: Processionarium of 1913, pp. 174-188 (pdf = page + 16), and of 1930, pp. 170-186 (double pages, pdf = (even page + 26) / 2);
# the Protestations and the prayers which the books let the priest read to a dying friar or sister (1913 p. 178, 1930 p. 174) from their chapter for seculars: 1913 pp. 214-221, 1930 pp. 213-219.
# It ends where the books say "Et hic Commendationis finitur Officium"; the carrying of the body to the church follows there (the burial).
# The marks and keys are those explained in anointing.py. More: prot = the Protestations and the long prayers, yes or no; {N} the name in the accusative, {Ng} in the genitive, {Nn} in the nominative (all of the dying person);
#   ⁎ = the middle of a psalm verse. The rite is for one person: the words have two forms, written {friar|sister|friar|sister}.
# The psalms are in psalms_sick.txt (sick_psalms.py): Psalm 113 as the Processionals print it; Psalms 114-118, which they only name, from the Breviary of the same edition.
import re
from anointing import E as A, PER_EN, EN_DOM
from sick_psalms import PS, psalm, star

SW = [dict(id='prot', label='Protestations and prayers', vals=[['no', 'not read'], ['yes', 'read']], dflt='no')]
def m(a, b): return '{%s|%s|%s|%s}' % (a, b, a, b)
FR, HE, HIM, HIS, FRS = m('friar', 'sister'), m('he', 'she'), m('him', 'her'), m('his', 'her'), m('friars', 'sisters')
CHE, PRI = m('He', 'She'), m('the Prior', 'the Prioress')

# ---------------------------------------------------------------- the long Latin texts, each edition by itself: key: (page or pages, text)
