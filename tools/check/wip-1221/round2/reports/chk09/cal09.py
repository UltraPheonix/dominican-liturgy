#!/usr/bin/env python3
"""The calendar of the 1909 Office worked out from the book alone (Rubricæ generales Breviarii, v1 pdf 42 ff. = pp. xxxviij ff.; Calendarium; Mutanda et addenda).
   python3 cal09.py 2027          the table of the year with the Mutanda      --old  without them      --ordo 1913  against the printed Ordo
Written by chk09, 22 Dec 2026, without reading tools/b09/build.py. Nothing of 1924."""
import datetime, sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); D = datetime.date; T = datetime.timedelta
TD, DU, SI, L3, ME = 4, 3, 2, 1, 0
RK = {'Totum Duplex': TD, 'Duplex': DU, 'Simplex': SI, 'Tres Lectiones': L3, 'Memoria': ME}; RN = {v: k for k, v in RK.items()}
def easter(y):
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; n = h + l - 7 * m + 114; return D(y, n // 31, n % 31 + 1)
class F:   # a feast
    def __init__(s, t, r, d=None): s.t = t; s.r = r; s.d = d
    def __repr__(s): return '%s [%s]' % (s.t, RN.get(s.r, s.r))
APOST = ('Matthíæ Ap', 'Philíppi et Jacóbi', 'Bárnabæ', 'Petri et Pauli Ap', 'Jacóbi Ap', 'Bartholomǽi Ap', 'Matthǽi Ap', 'Simónis et Judæ', 'Andréæ Ap', 'Thomæ Ap', 'Joánnis Apóstoli et')
ORDO = ('Raymúndi Conf', 'Catharínæ de Rí', 'S. Thomæ Aquinátis Conf', 'Vincéntii Ferr', 'Agnétis de Monte', 'S. Petri Mártyris', 'S. Catharínæ Senénsis Virg', 'Pii Quinti', 'Antoníni', 'Joánnis O.P.', 'S. P. N. Domínici', 'Hyacínthi Conf', 'Rosæ a Lima', 'Ludovíci Bertr', 'Joánnis et Soc', 'Sanctórum Ordinis')
def is_ap(f): return any(x in f.t for x in APOST) and not re.match('Commem|Conv|Oct|Cáth', f.t)
def is_ord(f): return f.r == TD and any(x in f.t for x in ORDO) and not re.match('Transl|Commem|Oct|BB?\\.|Sacr', f.t)   # § XXIV n. 13: not Translations, Commemorations, Beati
HAS_OCT = ('Raymúndi Conf', 'Catharínæ de Rí', 'Vincéntii Ferr', 'Agnétis de Monte', 'S. Petri Mártyris', 'Catharínæ Senénsis Virg', 'Pii Quinti', 'Antoníni', 'Hyacínthi Conf', 'Rosæ a Lima', 'Ludovíci Bertr', 'Lauréntii Mart', 'Martíni Ep', 'Catharínæ Virg. et Mart', 'Maríæ Magd', 'S. Michaélis Archángeli', 'Natívitas B', 'Visitátio')
def load(new=True, extra=()):
    C = {}
    for l in open(os.path.join(HERE, 'cal09.tsv'), encoding='utf-8'):
        if l.startswith('#'): continue
        k, t, r, f = l.rstrip('\n').split('|')
        if f == ('old' if new else 'new'): continue
        C.setdefault(k, []).append((t, r))
    for k, t, r in extra: C.setdefault(k, []).append((t, r))
    return C
def sun_on_or_after(d): return d + T((6 - d.weekday()) % 7)
class Year:
    def __init__(s, y, pend=(), new=True, extra=(), moves={}, seats17=None, homily=False, drop=()):
        s.y = y; s.E = E = easter(y); W = lambda n: E + T(n); s.W = W; s.new = new; s.moves = moves
        s.C = load(new, extra); s.drop = drop
        s.adv1 = sun_on_or_after(D(y, 11, 27)); s.sept = W(-63); s.ash = W(-46); s.pent = W(49); s.trin = W(56); s.corp = W(60)
        s.homily = homily; s.seats17 = seats17 or set()
        m = {}
        def add(d, t, r=TD): m.setdefault(d, []).append(F(t, r, d))
        # Festa mobilia, v2 pdf 22, p. xx.
        add(W(-61), 'Orátio D. N. J. C. in monte Olivéti'); add(W(-54), 'Commemorátio Passiónis D. N. J. C.'); add(W(-52), 'Translátio S. Catharínæ Senénsis')
        add(W(-37), 'SS. Lánceæ et Clavórum'); add(W(-30), 'SS. Síndonis'); add(W(-23), 'SS. Quinque Vúlnerum'); add(W(-16), 'Pretiosíssimi Sánguinis'); add(W(-9), 'Compássio B. Maríæ')
        add(W(21), 'Patrocínium S. Joseph'); add(W(68), 'SS. Cordis Jesu'); add(W(70), 'Puríssimi Cordis B. Maríæ')
        for a, z, t in (((8, 16), (8, 22), 'S. Jóachim'), ((9, 9), (9, 15), 'Nóminis B. Maríæ'), ((11, 8), (11, 14), 'Patrocínium B. Maríæ'), ((10, 1), (10, 7), 'SS. Rosárii B. Maríæ')):
            add(sun_on_or_after(D(y, *a)), t)
        s.epi1 = sun_on_or_after(D(y, 1, 14))                                           # Dominica prima post Octavam Epiphaniæ
        inv = sun_on_or_after(D(y, 1, 7))
        if inv < D(y, 1, 13): add(inv, 'Invéntio D. N. J. C. in médio Doctórum')
        if new: add(s.epi1, 'SS. Nóminis Jesu')                                          # Mutanda
        s.m = m; s.log = []; s.day = {}; s.left = s.run(list(pend))
    # ---- what the Season does to a day
    def blocked(s, d):
        """no feast at all may be kept (reason)"""
        W = s.W
        if d == s.ash: return 'Feria iv. Cinerum, § XXIV n. 6'
        if W(-7) <= d <= W(7): return 'Palm Sunday to Low Sunday, § XXIV n. 2'
        if d == W(39): return 'Ascensio'
        if d == W(48): return 'Vigilia Pentecostes, § XXIV n. 7'
        if W(49) <= d <= W(56): return 'Pentecost to Trinity, § XXIV n. 2'
        if W(60) <= d <= W(68): return 'Corpus Christi to the Friday after the octave, § XXIV n. 4'
        if d == W(46): return 'dies octava Ascensionis, § XXIV n. 8'
        if (d.month, d.day) in ((1, 1), (1, 6), (1, 13), (11, 2) if D(s.y, 11, 2).weekday() != 6 else (11, 3), (12, 24), (12, 25)): return 'fixed day of the Season'
    def lentsunday(s, d): return d.weekday() == 6 and (d >= s.adv1 and d < D(s.y, 12, 25) or s.sept <= d < s.W(-7))      # § III n. 3
    def solemn_oct(s, d):
        """name of the solemn octave the day lies in (days after the feast to the eighth), § XVIII n. 3; the feasts' actual days"""
        out = []
        for t, a in s.octs.items():
            if a < d <= a + T(7): out.append((t, (d - a).days == 7))
        return out
    def run(s, pend):
        y = s.y; W = s.W; s.octs = {}
        q = pend                                                                          # waiting feasts, in the order of arrival
        fixed = {}                                                                        # sedes propria, § XXIV n. 13
        SOL = {'Ascénsio': W(39), 'SS. Trínitas': W(56)}
        for t, a in SOL.items(): s.octs[t] = a
        d = D(y, 1, 1); s.off = {}; s.mem = {}
        sat = {}
        while d.year == y:
            k = d.strftime('%m-%d'); nat = [F(t, RK[r], d) for t, r in s.C.get(k, []) if r in RK and not t.startswith('Octava') and t not in s.drop] + [f for f in s.m.get(d, []) if f.t not in s.drop]
            nat += fixed.pop(d, [])
            for f in nat: s.log.append
            soct = [t for t, r in s.C.get(k, []) if t.startswith('Octava') and r == 'Simplex'] + sat.pop(d, [])
            big = sorted([f for f in nat if f.r >= SI], key=lambda f: -s.weight(f, d)); wait = []; o = None
            b = s.blocked(d); sol = s.solemn_oct(d); solday = [t for t, x in sol if x]
            in_sol = bool(sol)
            keep_b = None
            if b:
                if W(60) < d <= W(68): keep_b = [f for f in big if 'Joánnis Bapt' in f.t and 'Nat' in f.t or 'Petri et Pauli Ap' in f.t]     # § XXIV n. 5
                if d == W(68): keep_b = keep_b or [f for f in big if 'Cordis Jesu' in f.t]
                if (d.month, d.day) in ((1, 1), (1, 6), (12, 25)) : keep_b = [f for f in big if re.match('Circum|Epiph|Nativ|Natív', f.t)]
                o = keep_b[0] if keep_b else None; wait = [f for f in big if f is not o]
            elif s.lentsunday(d):                                                         # § III n. 3-5
                ok = [f for f in big if 'Purificátio' in f.t or (any(x in f.t for x in ('S. Thomæ Aquinátis Conf', 'S. Joseph', 'Annuntiátio', 'Concéptio')) and 'Transl' not in f.t and f.r == TD and d not in (s.adv1, W(-42), W(-14)))]
                o = ok[0] if ok else None; wait = [f for f in big if f is not o]
            else:
                cand = big
                if solday: cand = [f for f in big if f.r == TD]                          # § XXII n. 2
                elif d.weekday() == 6 and not in_sol: cand = [f for f in big if f.r >= DU]   # § III n. 1; § XXIV n. 12
                if d >= D(y, 12, 26): cand = big                                          # § XXIV n. 12: Innocents, S. Thomas, S. Silvester keep their days
                if cand:
                    o = cand[0]
                    if o.r == SI and soct and d + T(1) and s.can_move(o, d): wait_s = o; o = None; wait = big       # § XXIV n. 11
                    else: wait = [f for f in big if f is not o]
                else: wait = big
            # what must wait
            for f in wait:
                if 'S. Joseph' in f.t and f.r == TD and 'Patro' not in f.t:               # § XXIV n. 13
                    if d == W(-14): fixed.setdefault(W(-13), []).append(f); s.log.append((d, f, 'sedes propria', W(-13))); continue
                    if W(-7) <= d: fixed.setdefault(W(10), []).append(f); s.log.append((d, f, 'sedes propria', W(10))); continue
                if 'Annuntiátio' in f.t:
                    x = W(-13) if d == W(-14) else W(8); fixed.setdefault(x, []).append(f); s.log.append((d, f, 'sedes propria', x)); continue
                if 'S. P. N. Francísci' in f.t and d.weekday() == 6 and d.month == 10: fixed.setdefault(d + T(1), []).append(f); continue
                if 'Compássio' in f.t: fixed.setdefault(d + T(1), []).append(f); s.log.append((d, f, 'Sabb. sequens, § XXIV n. 2', d + T(1))); continue
                if 'Cordis Jesu' in f.t: fixed.setdefault(d + T(1), []).append(f); continue
                s.put(q, f); s.log.append((d, f, 'waits', None))
            # may a waiting feast come in today?
            vac = o is None and not b and d.weekday() != 6 and not soct and not solday and not (D(y, 12, 25) <= d or d <= D(y, 1, 6))
            if o is None and not vac and not b and d.weekday() != 6 and d in s.seats17 and soct and not solday: vac = True      # § XXIV n. 17: dies octavæ Simplices
            if d in s.seats17 and o is not None and o.r == SI and not b and d.weekday() != 6 and q: s.put(q, F(o.t, o.r, o.d)); vac = True      # § XXIV n. 17
            hom = s.homily and vac and s.homday(d)
            if vac and q and not hom:
                q_s = [f for f in q if f.r == SI and (d - f.d).days <= 15]
                last = [f for f in q_s if not s.room(f, d)]
                du = [f for f in q if f.r >= DU]
                if s.passion_first(q, d): o = s.passion_first(q, d)
                elif last and not (d in s.seats17): o = last[0]                              # § XXIV n. 14
                elif du: o = du[0]
                elif q_s: o = q_s[0]
                if o: q.remove(o); s.log.append((d, o, 'placed, from %s' % o.d, None))
            q[:] = [f for f in q if not (f.r == SI and (d - f.d).days >= 15)]
            # octaves that begin today
            if o is not None: s.begin(o, d, sat)
            s.off[d] = o; s.day[d] = dict(office=o, block=b, soct=soct, sol=sol, nat=nat, wait=wait, vac=vac, q=list(q))
            d += T(1)
        return q
    def weight(s, f, d):
        """who keeps the day when two feasts fall on it, § XXIV n. 9"""
        w = f.r * 100
        if re.search('Exaltátio|Hyacínthi Conf', f.t): w += 60                            # over the Name of Mary, S. Joachim
        if re.search('Rosárii|Nóminis Jesu|Invéntio D|Patrocínium B', f.t): w += 50
        if f.r == TD and not re.match('Transl|Appar', f.t) and any(x in f.t for x in ('S. Thomæ Aquinátis Conf', 'S. Joseph Conf. Sp', 'Annuntiátio', 'Purific', 'Concéptio', 'Assúmptio', 'Petri et Pauli Ap', 'Natívitas S. J')): w += 80
        if re.search('Nóminis B. M', f.t): w += 40
        if re.search('Lánceæ|Síndonis|Vúlnerum|Sánguinis|Passiónis|Olivéti', f.t): w += 45   # § XXIV n. 2: only a feast of higher rite moves them
        if is_ap(f): w += 30
        elif is_ord(f): w += 20
        return w
    def put(s, q, f):
        """§ XXIV n. 13-14: in the order in which they came; but the Apostles, then the Saints of the Order, before all others (n. 13; so the Ordo 1913: SS. Philip and James of
        1 May on 21 May, S. Antoninus of 10 May on 3 June, before B. Sibyllina, Duplex, waiting since 18 March); a Totum Duplex with an octave before one without; Simplex after Duplex"""
        def G(x): return 3 if is_ap(x) and x.r == TD else 2 if is_ord(x) else 1 if x.r == TD and any(z in x.t for z in HAS_OCT) and not re.match('Appar|Transl|Commem', x.t) else 0
        g = G(f)
        if g:
            for i, x in enumerate(q):
                if G(x) < g and (g > 1 or x.r == TD): q.insert(i, f); return
        q.append(f)
    def passion_first(s, q, d):                                                           # § XXIV n. 2: the feasts of the Passion must find a place within Lent
        for f in q:
            if re.search('Olivéti|Passiónis D|Lánceæ|Síndonis|Vúlnerum|Sánguinis', f.t) and d < s.W(-7): return f
    def native_free(s, d):
        k = d.strftime('%m-%d')
        return not s.blocked(d) and d.weekday() != 6 and not any(r in ('Totum Duplex', 'Duplex', 'Simplex', 'Solemnis') for t, r in s.C.get(k, []) if t not in s.drop) and not s.m.get(d)
    def can_move(s, f, d): return any(s.native_free(d + T(i)) for i in range(1, 16) if (d + T(i)).year == s.y)
    def room(s, f, d): return any(s.native_free(d + T(i)) for i in range(1, 16) if (d + T(i) - f.d).days <= 15 and (d + T(i)).year == s.y)
    def homday(s, d):
        """§ VI n. 1-2, § XXIV n. 16: the feria that must read the homily of an impeded Sunday (vj., ij., iv., iij., v., Sabbato)"""
        su = d - T(d.weekday() + 1); o = s.off.get(su)
        if o is None or s.blocked(su) or s.sept <= su < s.W(8) or su == s.W(35): return False
        for i in (5, 1, 3, 2, 4, 6):
            x = su + T(i)
            if s.native_free(x) and not s.solemn_oct(x): return x == d
        return False
    def begin(s, f, d, sat):
        """§ XVIII n. 3-4, § XXIV n. 10: a transferred feast takes its octave with it"""
        k = d.strftime('%m-%d')
        SOL = {'S. Joseph Conf. Sp': 'S. Joseph', 'Annuntiátio': 'Annuntiátio', 'Assúmptio': 'Assúmptio', 'Rosárii': 'Rosárium', 'Petri et Pauli Ap': 'SS. Petri et Pauli', 'S. P. N. Domínici Conf. Ord': 'S. Domínici', 'S. P. N. Domínici Conf.': 'S. Domínici',
               'Ómnium Sanctórum': 'Omn. Sanctorum', 'S. Augustíni Ep': 'S. Augustíni', 'S. Thomæ Aquinátis Conf': 'S. Thomæ Aq.', 'S. P. N. Francísci': 'S. Francísci', 'S. Catharínæ Senénsis Virg': 'S. Catharínæ Sen.', 'Concéptio immac': 'Concéptio'}
        if f.r == TD and not re.match('Transl|Commem|Conv|Festívitas Ómnium Sanctórum Ord|Patroc', f.t):
            for a, n in SOL.items():
                if a in f.t: s.octs[n] = d
        if f.d and f.d != d:      # a simplex octave that moved with its feast
            for x in HAS_OCT:
                if x in f.t and f.r == TD and not re.match('Transl|Commem', f.t): sat.setdefault(d + T(7), []).append('Octava ' + f.t)
def years(a, b, **kw):
    """§ XXIV n. 15, 17: every year finds room for its own feasts"""
    Y = {}
    for y in range(a, b + 1): Y[y] = Year(y, **kw)
    return Y
def demand17(y, **kw):
    """§ XXIV n. 17: when the free ferias do not suffice, first the Simplex octave days, then the Simplex feasts, as early as each is needed"""
    base = Year(y, **kw); return base
if __name__ == '__main__':
    a = sys.argv[1:]; new = '--old' not in a; hom = '--homily' in a; y = int([x for x in a if x.isdigit()][0])
    Y = Year(y, new=new, homily=hom)
    for d, x in sorted(Y.day.items()):
        o = x['office']
        if (o is not None and o.d != d) or x['wait']: print(d, d.strftime('%a'), o, '' if o is None or o.d == d else '<- ' + o.d.strftime('%m-%d'), '| waits:', '; '.join('%s' % f.t for f in x['wait']))
    print('LEFT', Y.left)
