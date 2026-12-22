"""which pages of the Season (by their running head) belong to a day; Rubr. gen. §§ I, III, IV; v1 pdf 248-666, v2 pdf 244-448"""
import datetime, re
from cal09 import easter, sun_on_or_after
D = datetime.date; T = datetime.timedelta; R = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX', 'XXI', 'XXII']
def sunday(d): return d - T((d.weekday() + 1) % 7)
def month_sunday(su):
    """§ IV: the first Sunday of a month is the one nearest to the 1st (Thursday or later: the following one). Returns (month, number)"""
    def first(y, m):
        c = D(y, m, 1); w = (c.weekday() + 1) % 7      # 0 Sunday .. 6
        return c - T(w) if w <= 3 else c + T(7 - w)
    for y, m in ((su.year, su.month + 1) if su.month < 12 else (su.year + 1, 1), (su.year, su.month), (su.year, su.month - 1) if su.month > 1 else (su.year - 1, 12)):
        f = first(y, m)
        if f <= su: return m, (su - f).days // 7 + 1
def info(d):
    """(regex for the running head, name)"""
    y = d.year; E = easter(y); W = lambda n: E + T(n); su = sunday(d); wd = (d.weekday() + 1) % 7; a1 = sun_on_or_after(D(y, 11, 27)); md = (d.month, d.day)
    if md == (12, 24): return 'VIGILIA NATIV', 'Vig. Nat.'
    if md == (12, 25): return 'NATIVITATE DOMINI', 'Nativ.'
    if md >= (12, 26): return 'OCT NATIV|OCTAVA[MN] NATIV|NATIVITATE DOMINI', 'Oct. Nat.'
    if md == (1, 1): return 'CIRCUMCIS|SEPTUAGESIMA', 'Circumc.'
    if md == (1, 5): return 'VIGILIA EPIPH|CIRCUMCIS', 'Vig. Epiph.'
    if md <= (1, 5) and d.month == 1: return 'CIRCUMCIS|VIGILIA EPIPH|OCT NATIV|OCTAVA[MN] NATIV|NATIVITATE DOMINI', '2-4 Jan.'
    if d.month == 1 and md <= (1, 13): return 'EPIPHANIAE? DOMINI|EPIPHANIA|INVENTIONE|XIV JAN|XV JAN', 'Oct. Epiph.'
    if d >= a1:
        n = (su - a1).days // 7 + 1
        x = '(DOMINICA|HEBD) %s ADVENTUS' % R[n]
        if md >= (12, 16): x += '|VII ANTIPHONAE|ANAE SUP|HEBD I[IV]+ ADVENTUS|VIGILIA NATIV'
        return x, 'Adv. %d' % n
    ep = sun_on_or_after(D(y, 1, 14))
    if d < W(-64):
        n = (su - ep).days // 7 + 1 if d >= ep else 1
        return '(DOMINICA|DOM) %s POST OCT[A-Z]* EPI|INFRA HEBD DOM %s POST OCT EPI|XIV JAN|XV JAN|DE DOMINICA I POST' % (R[n], R[n]), 'p. Epiph. %d' % n
    if d < W(-46): n = (d - W(-64)).days; return ('SEPTUAG|DOMINICA V POST OCTAVAM EPI' if d < W(-56) else 'SEXAG' if d < W(-49) else 'QUINQUAG|CINERUM') + '|SEPTUAGESIMA', 'Septuag.'
    if d < W(-42): return 'CINER', 'p. Cin.'
    if d < W(-14): n = (su - W(-42)).days // 7 + 1; return '(DOMINICA|HEBD) %s QUADRAG|HEBD QUADRAG|QUADRAGESIMAE' % R[n], 'Quadr. %d' % n
    if d < W(-7): return 'PASSION', 'Pass.'
    if d < E: return ('RAMIS|MAJORIS' if d < W(-3) else 'CENA|PARASC|SABBATO SANCTO'), 'Maj. Hebd.'
    if d < W(7): return 'PASCHAE', 'Pascha'
    if d < W(39):
        n = (su - W(7)).days // 7; return 'ALBIS|FERIAL DIEBUS|(OCT|OCTAVAM) PASCHAE|ROGATION|VIGILIA ASC', 'p. Pasch. %d' % n
    if d < W(48): return 'ASCENSION|VIGILIA PENT', 'Asc.'
    if d <= W(55): return 'PENTEC', 'Pent.'
    if d < W(60): return 'TRINIT', 'Trin.'
    if d <= W(68): return 'CORPORIS|TRINITATIS', 'Corp. Chr.'
    n = (su - W(70)).days // 7 + 1 if d >= W(70) else 1
    m, k = month_sunday(su); MN = {8: 'AUGUSTI', 9: 'SEPTEMBE?RIS', 10: 'OCTOBRIS', 11: 'NOVEMBRIS'}
    last = (a1 - W(70)).days // 7                    # number of Sundays after the octave of Trinity
    x = []
    hm = n                                           # whose homily and prayer
    if n == last: hom = 'XXII ET ULTIMA'
    elif n >= 22: hom = 'EPIPH'                        # v2 pdf 440-441, p. 358-359: the Sundays left over after Epiphany are taken up between the xxjst and the last
    else: hom = 'DOMINICA %s POST OCTAVAM TRIN|HEBD DOM %s POST OCT[A-Z]* TRIN' % (R[n], R[n])
    x.append(hom)
    if m >= 8 and (m > 8 or k >= 1) and m in MN:
        kk = k
        x.append('DOMINICA [IVXEL ]+ %s|HEBD DOM [IVXEL ]*%s|ANTE DOMINICAM AUGUSTI' % (MN[m], MN[m]))
    else: x.append('DOMINICA POST OCT|HEBD DOM [IVX ]*POST OCTAVAM TRIN')
    return '|'.join(x), 'p. Trin. %d (%d of month %d)' % (n, k, m)
if __name__ == '__main__':
    for i in range(0, 380, 9): d = D(2026, 12, 22) + T(i); print(d, info(d))
