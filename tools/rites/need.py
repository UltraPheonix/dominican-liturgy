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
 'habit': dict(have='The clothes of the Order; holy water'),
 'profession': dict(have='The book of the Constitutions; holy water'),
 'veil': dict(have='The veil, candles, and a cushion before the altar')}
