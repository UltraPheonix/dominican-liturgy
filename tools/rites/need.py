# What the one who gives a rite needs before he begins: what he wears, what stands ready, who may give it (js/rites.js shows it over the text: "Before you begin").
# Nothing here is new: every word comes from the rubrics of that rite, and the rubrics it replaces are marked top=1 (they stand in the text only when the rubrics are shown in full). 22 Dec 2026
import re
FAC = 'This blessing is given by Bishops, by Prelates, or by others who have the faculty; Prelates of an Order, only for their own churches.'
TOP = {   # the rubric -> what it says in the list ('' = the list says it already)
 'The priest wears a stole, as in every blessing.': '', 'The priest, wearing a stole, says:': '', 'The priest wears a violet stole.': '',
 FAC: ('who', 'Bishops, Prelates (those of an Order only for their own churches), and priests with the faculty'),
 'Any priest can give this blessing privately.': ('who', 'Any priest, privately'),
 'This blessing belongs to Prelates, or to those who have faculty from them.': ('who', 'Prelates, and priests with faculty from them'),
 'Only priests of the Order can use this form. Other priests need leave from the Master of the Order.': ('who', 'Priests of the Order; other priests with leave from the Master of the Order'),
 'Stole and holy water may be used or left out.': ('note', 'The stole and the holy water may be left out.')}
HAVE = {'aqua': 'Water and salt', 'domalio': 'Holy water', 'aqpet': 'The water, and the relics of Saint Peter Martyr', 'dompasc': 'Water from the blessing of the font, taken before the chrism was poured in', 'aqvinc': 'The water, and a relic or an image of Saint Vincent',
        'mulier': 'Holy water; a lighted candle for the mother', 'blas': 'The candles, holy water', 'agri': 'Holy water; a blessed image of Saint Vincent'}


def blessing(p):
    sh = ' '.join(l.get('sh', '') for l in p['lines'] if l['k'] == 'R'); n = {}
    n['wear'] = ('Surplice and white stole' if re.search('surplice and (a )?white stole', sh) else 'Surplice and stole' if 'surplice and stole' in sh else 'Violet stole' if 'violet stole' in sh else 'Stole' if re.search(r'\bstole\b', sh, re.I) else '')
    n['have'] = HAVE.get(p['id'], 'Holy water' if re.search('holy water', sh) else '')
    for l in p['lines']:
        if l['la'] == 'Orémus.': l['k'] = 'O'
        if l['k'] == 'R' and l.get('sh') in TOP:
            l['top'] = 1; t = TOP[l['sh']]
            if t: n[t[0]] = t[1]
    p['need'] = {k: v for k, v in n.items() if v}


ANOINT = 'The holy Oil, six balls of cotton wool or linen, holy water, a cross, candles, a lantern; salt, bread and water for washing the fingers'
RITE = {   # rite -> the page's rows
 'anointing': dict(wear='Surplice and violet stole', have=ANOINT),
 'dying': dict(have='Holy water', who='A priest who has the faculty for it from the Apostolic See'),
 'confession': dict(wear='In the church, a violet stole and the cappa'),
 # (Processionarium 1913, pp. 163-165; 1930, pp. 158-161)
 'viaticum': dict(wear='Camisia, surplice and stole; to carry the Blessed Sacrament, the long veil on the shoulders',
                  have='A pyx with its lid, or a chalice and paten, and a clean cloth; the canopy, candles, a lantern and a small bell; holy water; cruets of wine and water. In the sickroom: a table with a clean cloth and a corporal, two candles and a crucifix, a vessel for washing the fingers, a purificator',
                  who='The Prelate, or the priest charged with it'),
 # (1913, pp. 174, 182, 186; 1930, pp. 171, 180, 183; the violet stole: Cæremoniale 1869, n. 567)
 'commendation': dict(wear='A violet stole; after death, a black one', have='A cross and holy water; after death, also the thurible and candles'),
 # (1913, pp. 188-193, 221-222, 302-303; 1930, pp. 186-191, 219-221, 300-301)
 'burial': dict(wear='The priest, the deacon and the subdeacon: albs, stoles and maniples; the candle-bearers: surplices. To carry the body to the church, or to receive a lay person: a stole',
                have='Holy water, a thurible, the cross and two candles'),
 'habit': dict(have='The clothes of the Order; holy water'),
 'profession': dict(have='The book of the Constitutions; holy water'),
 'veil': dict(have='The veil, candles, and a cushion before the altar')}
