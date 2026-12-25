# The endings of the prayers written out (25 Dec 2026, the check of the whole site: the prayers of the book of 1895 still ended "Per Dóminum.", "Qui vivis, etc."). The rubric followed is the Breviary's own,
# "Modus terminandi Orationes, quarum non plene fuerit notata conclusio" (1909, p. lxv; tools/office/rubrics/text/1909-MOD.txt): in an Office the first, the last or the only prayer takes the long ending;
# the prayers "quæ dicuntur extra et præter Officium diei" the short one. Where the book prints "Per Dóminum", only the long ending goes on from that word. What is added stands in [+ ], as elsewhere.
import re
S, SE = 'per ómnia sǽcula sæculórum. ℟. Amen', 'world without end. ℟. Amen.'
U, UE = 'in unitáte %sSpíritus Sancti Deus, ' + S, 'in the unity of the %sHoly Ghost, God, ' + SE
UY = 'in the unity of the %sHoly Spirit, God, forever and ever. ℟. Amen.'
def full(la, en, short):
    """(Latin, English) of a prayer with its ending in full; unchanged when it is whole already"""
    m = re.search(r'(?:,? etc\.|\.)$', la)
    if not m: return la, en
    a, you = la[:m.start()], bool(re.search(r'\bYour?\b', en)); etc = 'etc' in m[0]
    def E(rx, new):
        out, n = re.subn(rx, lambda q: new, en); assert n == 1, (la[-60:], en[-80:]); return out
    if re.search(r'Per Dóminum\. in unitáte ejúsdem$', a):
        return (a.replace('Per Dóminum. in unitáte ejúsdem', 'Per Dóminum[+ nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat] in unitáte ejúsdem[+ Spíritus Sancti Deus, ' + S + '].'),
                E(r'through our Lord\.\.\. in the unity of the same\.$', 'through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the same Holy Spirit, God, forever and ever. ℟. Amen.'))
    if re.search(r'Per Dóminum( nostrum)?$', a):
        k = a.endswith('nostrum')
        return a + '[+' + ('' if k else ' nostrum') + ' Jesum Christum Fílium tuum, qui tecum vivit et regnat ' + U % '' + '].', (
            E(r'through our Lord\.$', 'through our Lord Jesus Christ, Your Son, who lives and reigns with You ' + UY % '') if you else E(r'Through our Lord\.$', 'Through our Lord Jesus Christ thy Son, who liveth and reigneth with thee ' + UE % ''))
    if a.endswith('Per eúmdem'):
        if short: return a + '[+ Christum Dóminum nostrum. ℟. Amen].', E(r'Through the same(?:, etc)?\.$', 'Through the same Christ our Lord. ℟. Amen.')
        return a + '[+ Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat ' + U % '' + '].', (
            E(r'through our Lord\.$', 'through the same Jesus Christ our Lord, Your Son, who lives and reigns with You ' + UY % '') if you else E(r'Through the same our Lord\.$', 'Through the same our Lord Jesus Christ thy Son, who liveth and reigneth with thee ' + UE % ''))
    if a.endswith('Per Christum'): return a + '[+ Dóminum nostrum. ℟. Amen].', E(r'Through Christ(?:, etc)?\.$', 'Through Christ our Lord. ℟. Amen.')
    if a.endswith('Qui vivis'):
        if short: return a + '[+ et regnas ' + S + '].', E(r'Who livest(?:, etc)?\.$', 'Who livest and reignest ' + SE)
        return a + '[+ et regnas cum Deo Patre ' + U % '' + '].', (E(r'who live and reign\.$', 'who live and reign with God the Father ' + UY % '') if you else E(r'Who livest\.$', 'Who livest and reignest with God the Father ' + UE % ''))
    if etc and re.search(r'(?:Trinitáte perfécta|Spíritu Sancto) vivis$', a): return a + '[+ et regnas ' + S + '].', E(r'livest, etc\.$', 'livest and reignest ' + SE)
    if etc and a.endswith('per ómnia sǽcula'): return a + '[+ sæculórum. ℟. Amen].', E(r'world without end, etc\.$', SE)
    if etc and re.search(r'(?:regnas|Spíritus Sancti) Deus$', a): return a + '[+ ' + S + '].', (E(r'livest and reignest God, etc\.$', 'livest and reignest God, ' + SE) if a.endswith('regnas Deus') else en)
    return la, en
def ends(lines, short):
    for l in lines:
        if l['k'] in 'PT' and 'la' in l and not l.get('hy') and not l.get('ve'):
            a, b = full(l['la'], l['en'], short)
            if a != l['la']: l['la'], l['en'] = a, b
            assert not re.search(r'(?:Per (?:Dóminum|eúmdem|Christum)|Qui vivis)(?:, etc)?\.(?! )|vivis, etc|sǽcula etc|Deus etc', l['la']), l['la'][-80:]
    return lines
