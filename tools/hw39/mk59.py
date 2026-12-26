#!/usr/bin/env python3
"""The three Passions of the restored Holy Week, out of the texts of 1939 (passio, marcus, lucas _parts.txt / _en.txt): they begin later
(Matt. 26, 36; Mark 14, 32; Luke 22, 39), Matthew ends at 27, 60. St Dominic Missal 1959, pp. 291-303, 309-317, 322-330; Missale O.P. 1965,
pp. 106-108, 111-114, 116-118: word for word the text of 1939 (compared 26 Dec 2026) but for the first sentence. St John is the same.
OFF: the paragraph of 1939 that becomes the first; the notes of the others are those of 1939 (build.py)."""
import os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: open(os.path.join(H, n), encoding='utf-8').read().strip().split('\n\n')
OFF = {'passio': 7, 'marcus': 7, 'lucas': 8}
BEG = {   # (from these words on the text of 1939; the first sentence as the two Missals print it), Latin, then English
 'passio': [('✠ Sedéte hic, donec vadam', 'IN illo témpore : Venit Jesus cum discípulis suis in villam, quæ dícitur Gethsémani, et dixit discípulis suis : '),
            ('✠ "Sit down here, while', 'C At that time, Jesus came with His disciples to a country place called Gethsemani, and He said to His disciples: ')],
 'marcus': [('✠ Sedéte hic, donec orem', 'IN illo témpore : Jesus et discípuli ejus véniunt in prǽdium, cui nomen Gethsémani, et ait discípulis suis : '),
            ('✠ Sit you here, while', 'C At that time, Jesus and his disciples came to a farm called Gethsemani, and he saith to his disciples: ')],
 'lucas':  [('Secúti sunt autem illum', 'IN illo témpore : Egréssus Jesus ibat secúndum consuetúdinem in Montem olivárum. '),
            ('And his disciples also followed', 'C At that time, Jesus, going out, went, according to his custom, to the mount of Olives. ')]}
def make():
    for n, off in OFF.items():
        for j, suf in enumerate(('_parts.txt', '_en.txt')):
            P = rd(n + suf)[off - 1:]; a, b = BEG[n][j]; assert P[0].count(a) == 1, (n, suf); P[0] = b + P[0][P[0].index(a):]
            if n == 'passio':     # Mane autem facto without the asterisk of 1939; the end at verse 60
                if j == 0:
                    assert P[4].startswith('* Mane'); P[4] = P[4][2:]
                    P = P[:11]; e = 'et ábiit.'; assert P[10].count(e) == 1 and P[10].startswith('Cum autem sero'); P[10] = 'CUM' + P[10][3:P[10].index(e) + len(e)]
                else:
                    P[4] = P[4].replace('C * ', 'C '); assert ' * ' not in ' ' + P[4][:20]
                    P = P[:11]; e = 'and departed.'; assert P[10].count(e) == 1; P[10] = P[10][:P[10].index(e) + len(e)]
            open(os.path.join(H, n + '59' + suf), 'w', encoding='utf-8').write('\n\n'.join(P) + '\n')
def spare():
    # the notes (node tools/passion/gen_passion.js passio59|marcus59|lucas59 --write, then flats_cadence.py): a paragraph sung as in 1939 needs no file of its own
    import glob, re
    G = os.path.join(H, '..', '..', 'gabc'); body = lambda p: open(p, encoding='utf-8').read().split('%%', 1)[1].strip(); C = {'mt': 'passio', 'mc': 'marcus', 'lc': 'lucas'}
    for f in sorted(glob.glob(os.path.join(G, 'op-passio-??59-*.gabc'))):
        m = re.match(r'op-passio-(..)59-(\d\d)(.*)\.gabc', os.path.basename(f)); o = os.path.join(G, 'op-passio-%s-%02d%s.gabc' % (m[1], int(m[2]) + OFF[C[m[1]]] - 1, m[3]))
        if os.path.exists(o) and body(o) == body(f): os.remove(f)
if __name__ == '__main__': make(); spare()
