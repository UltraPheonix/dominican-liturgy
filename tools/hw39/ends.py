# The endings of the prayers of Holy Week in full (25 Dec 2026, the check of the whole site). The Missal cuts them short ("Per Dóminum.", "Per Christum."), and the collects of every other Mass on the site have them whole.
# The rule: Rubricæ generales Missarum, tit. XI, n. 2 ("Modus terminandi Orationes"); the words as in data/orations.js. At the washing of the altars and the blessings the book ends "Per Christum.", the short form,
# and so "Qui vivis." among them takes its short form too (Breviary 1909, p. lxv, for the prayers said outside the Office).
import re
S = ': per ómnia sǽcula sæculórum.'; U = 'in unitáte %sSpíritus Sancti Deus' + S
DOM = ' nostrum Jesum Christum Fílium tuum; qui tecum vivit et regnat '
UE = 'in the unity of the %sHoly Spirit, God, forever and ever.'; DE = 'our Lord Jesus Christ, Your Son, who lives and reigns with You '; SE = 'the same Jesus Christ our Lord, Your Son, who lives and reigns with You '
END = r'(?=\)?(?: ?\{℟\.\} Amen\.)?$)'
R = [  # Latin, its full form, English, its full form
    (r'Per Dóminum\.\.\. ejúsdem\.', 'Per Dóminum' + DOM + U % 'ejúsdem ', r'([Tt])hrough our Lord\.\.\. of the same\.', r'\1hrough ' + DE + UE % 'same '),
    (r'Per Dóminum\.\.\. in unitáte Spíritus\.', 'Per Dóminum' + DOM + U % '', r'([Tt])hrough our Lord\.\.\. in the unity of the Spirit\.', r'\1hrough ' + DE + UE % ''),
    (r'Per Dóminum(?: nostrum)?\.', 'Per Dóminum' + DOM + U % '', r'([Tt])hrough our Lord\.', r'\1hrough ' + DE + UE % ''),
    (r'Per eúmdem(?: Dóminum(?: nostrum)?)?\.', 'Per eúmdem Dóminum' + DOM.replace(';', ',') + U % '', r'([Tt])hrough the same(?: Lord)?\.', r'\1hrough ' + SE + UE % ''),
    (r'Qui tecum vivit(?: et regnat)?\.', 'Qui tecum vivit et regnat ' + U % '', r'([Ww])ho lives and reigns with You\.', r'\1ho lives and reigns with You ' + UE % ''),
    (r'Per Christum\.', 'Per Christum Dóminum nostrum.', r'([Tt])hrough Christ\.', r'\1hrough Christ our Lord.'),
    (r'Per (eúmdem|eúndem) Christum\.', r'Per \1 Christum Dóminum nostrum.', r'([Tt])hrough the same Christ\.', r'\1hrough the same Christ our Lord.'),
    (r'Qui vivis et regnas per ómnia\.', 'Qui vivis et regnas per ómnia sǽcula sæculórum.', r'(w)ho live and reign for ever\.', r'\1ho live and reign forever and ever.'),
    (r'Qui vivis\.', 'Qui vivis et regnas per ómnia sǽcula sæculórum.', r'([Ww])ho livest\.', r'\1ho livest and reignest world without end.')]
def full(la, en):
    for a, b, c, d in R:
        x, n = re.subn(a + END, b, la)
        if n: y, m = re.subn(c + END, d, en); assert m == 1, (la[-90:], en[-90:]); return x, y
    return la, en
def ends(blocks):
    n = 0
    for b in blocks:
        if b.get('blocks'): n += ends(b['blocks'])
        elif b['t'] == 'T':
            x, y = full(b['la'], b['en'])
            if x != b['la']: b['la'], b['en'] = x, y; n += 1
            assert not re.search(r'(?:Per (?:Dóminum|eúmdem|eúndem|Christum)|Qui vivis|Qui tecum vivit)\.', b['la']), b['la'][-90:]
    return n
