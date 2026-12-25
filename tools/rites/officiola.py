# The Little Offices of the Order (Joseph, 25 Dec 2026: "Have you added office for the dead and other cool rites"): the Eternal Wisdom, the Blessed Sacrament, the Holy Cross, the Holy Ghost, the Angels,
# St Dominic and St Thomas, from the Officium Beatæ Mariæ Virginis of the Order (Reimprimatur fr. Raphael Pierotti O.P., 1895), pp. 129-218. Read by tools/rites/build.py; the texts are in officiola.txt.
# What the book gives by "etc." or "ut supra" is written out here from the place it names; the Gloria Patri, which it prints after the first psalm only, stands after every psalm and canticle, as in the Office.
import json, os, re, unicodedata
from ends import ends
D = os.path.dirname(os.path.abspath(__file__)); BOOK = 'Officium B.M.V. O.P. 1895'
HRS = dict(mat=('Ad Matutinum', 'Matins'), lau=('In Laudibus', 'Lauds'), pri=('Ad Primam', 'Prime'), ter=('Ad Tertiam', 'Terce'), sex=('Ad Sextam', 'Sext'), non=('Ad Nonam', 'None'), ves=('Ad Vesperas', 'Vespers'), com=('Ad Completorium', 'Compline'))
SAY = dict(sapientia=('losapientia', 'Officiolum de Æterna Sapientia, editum a B. Henrico Susone Ord. Præd.', 'The Little Office of the Eternal Wisdom'), sacramentum=('losacramentum', 'Officiolum de SS. Sacramento', 'The Little Office of the Blessed Sacrament'),
           crux=('locrux', 'Officiolum Sanctæ Crucis', 'The Little Office of the Holy Cross'), spiritus=('lospiritus', 'Officiolum S. Spiritus', 'The Little Office of the Holy Ghost'), angeli=('loangeli', 'Officiolum de Angelis', 'The Little Office of the Angels'),
           dominicus=('lodominicus', 'Officiolum S. Dominici P. N.', 'The Little Office of Our Holy Father Saint Dominic'), thomas=('lothomas', 'Officiolum S. Thomæ de Aquino, Doctoris Angelici', 'The Little Office of Saint Thomas Aquinas'))
# the prayer that stands after an Office
AFTER = dict(dominicus=('Oratio B. Jordani, secundi Generalis Ordinis Præd., ad S. P. N. Dominicum', 'Prayer of Blessed Jordan of Saxony to Saint Dominic'), thomas=('Oratio ad S. Thomam Aquinatem, scholarum cælestem Patronum', 'Prayer to Saint Thomas, Patron of schools'))
BOOKS = {'Sap.': 'Wisdom', 'Eccli.': 'Ecclesiasticus', 'Isa.': 'Isaias', 'Malach.': 'Malachias', 'Jac.': 'James'}
GP, GPE = 'Glória Patri, et Fílio, et Spirítui Sancto.', 'Glory be to the Father, and to the Son, and to the Holy Ghost.'
bare = lambda t: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', t.replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'Ae')) if not unicodedata.combining(c)).lower())
src = lambda p: '%s, p. %d (pdf %d)' % (BOOK, p, 80 + (p - 136) // 2)
star = lambda s: s.replace(' * ', ' ⁎ ')
flat = lambda t: unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFD', t) if c != '\u0301'))   # (the directions stand without accents)


def read():
    T, o, h, p = {}, None, None, 0
    for l in open(os.path.join(D, 'officiola.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l.startswith('=== '): o = T.setdefault(l[4:], {}); continue
        if l.startswith('-- '): m = re.match(r'-- (\S+) \{(\d+)\}$', l); h = o.setdefault(m[1], []); p = int(m[2]); continue
        if re.fullmatch(r'\{\d+\}', l): p = int(l[1:-1]); continue
        a, _, b = l.partition('\t'); q = p; m = re.match(r'(..)\{(\d+)\} ', a)       # (a page that turns before the first word)
        if m: q = p = int(m[2]); a = a[:2] + a[m.end():]
        n = [int(x) for x in re.findall(r'\{(\d+)\}', a)]; a = re.sub(r' ?\{\d+\}', '', a)
        if n: p = n[-1]
        h.append((a[0], a[1:].strip() if a[0] in '+=' else a[2:], b, q))
    return T


T = read(); COM = T['commune']


def L(k, la, en, p, **o): return dict(dict(k=k, la=star(la), en=en, src=src(p)), **o)


def resp(la, en, p):
    """a responsory: the first part, its verse, the Gloria Patri, with what is repeated written out"""
    a, v = la.split(' ℣. ', 1); x, y = a.split(' * ', 1); whole = y.endswith(' ||'); y = y[:-3] if whole else y; ex, ey, ev = en.split(' | '); full, efull = x + ' ' + y, ex + ' ' + ey
    out = [L('T', x + ' * ' + y, ex + ' ⁎ ' + ey, p, lab='℟.')]
    if whole: out.append(L('T', '[+' + full + ']', efull, p))
    v, _, g = v.partition(' Glória '); v, _, r = v.rpartition(' * ')
    again = lambda r: y if bare(y).startswith(bare(r)) else r
    ea = lambda r: ey if bare(y).startswith(bare(r)) else {'alleluia': 'Alleluia.', 'alleluiaalleluia': 'Alleluia, alleluia.'}[bare(r).replace('j', 'i')]
    r = r.strip()
    out += [L('V', v, ev, p), L('T', '⁎ ' + again(r), '⁎ ' + ea(r), p)]
    if g:
        z = g.split(']', 1)[1].lstrip('. ').strip()
        out.append(L('V', GP, GPE, p))
        if z.startswith('*'): out.append(L('T', '⁎ ' + again(z[2:]), '⁎ ' + ea(z[2:]), p))
        else: assert bare(full).startswith(bare(z)), (full, z); out.append(L('T', '[+' + full + ']', efull, p))
    return out


def common(n, a=0, b=None, **o):
    out = []
    for k, la, en, p in COM[n][a:b]: out.append(L({'P': 'T'}.get(k, k), la, en, p, **dict({'ve': 1} if k == 'P' else {}, **o)))
    return out


def gloria(p): return [L('T', '[+' + ' / '.join(x[1] for x in COM['gloria']) + ']', ' / '.join(x[2] for x in COM['gloria']), p, ve=1)]


def psalm(n, p): return L('H2', 'Psalmus %s.' % n, 'Psalm %s' % n, p)


def ind(key, h): x = IND.get((key, h)); return [L('R', x[0], x[1], x[2], sh=INDS)] if x else []


def office(key):
    O = T[key]; m = O['mat']; v0 = m[:2] if m[0][0] == 'V' else None; dox = [x for x in m if x[0] == 'H'][-1:]; parts = []
    for h, rows in O.items():
        if h == 'ora':
            parts.append(dict(id='ora', la=AFTER[key][0], en=AFTER[key][1], lines=[L('P', a, e, p) for _, a, e, p in rows] + ind(key, h))); continue
        out, hy = [], 0
        for k, la, en, p in rows:
            hy = hy if k == 'H' or (k == 'R' and hy) or (k == '+' and la == 'dox') else 0
            if k == '+':
                if la == 'v0': out += [L(a, b, c, p) for a, b, c, _ in v0]
                elif la == 'dox': a = dox[0]; out.append(L('T', a[1], a[2], a[3], hy=1))
                elif la == 'gloria' or la == 'gloria1': out += gloria(p)
                elif la == 'pater': out.append(L('R', '*Pater noster.*', '*Our Father.*', p, sh='The *Pater noster* is said.'))
                elif la == 'veni': out += [L('T' if a == 'N' else a, b, c, q, **({'lab': 'Ant.'} if a == 'N' else {})) for a, b, c, q in O['mat'] if a == 'N'] + [L(a, b, c, q) for a, b, c, q in O['mat'][-3:-1]]
                elif la == 'tedeum1': out += [L('R', 'Te Deum laudámus, *usque ad* Pleni sunt cæli.' if key == 'dominicus' else '*Canticum,* Te Deum *usque ad* Pleni sunt *exclusive.*', 'We praise thee, O God, *as far as* Full are the heavens%s.' % (', *but not that verse*' if key == 'thomas' else ''), p, sh='The *Te Deum*, its first five verses:')] + common('tedeum', 0, 5)
                elif la == 'tedeum2': out += [L('R', '*Canticum.* Tu Rex glóriæ Christe. *Dicatur usque ad finem.*', '*Canticle.* Thou art the King of Glory, O Christ. *Let it be said to the end.*', p, sh='The *Te Deum*, from this verse to the end:')] + common('tedeum', 6)
                elif la == 'benedictus3': out += [L('H2', 'Canticum Zachariæ.', 'The Benedictus', p), L('R', '*Tres primi versiculi%s.*' % ('' if key == 'dominicus' else ' tantum'), '*The first three verses%s.*' % ('' if key == 'dominicus' else ' only'), p, sh='Its first three verses:')] + common('benedictus3') + gloria(p)
                elif la == 'magnificat3': out += [L('H2', 'Canticum B. Mariæ.', 'The Magnificat', p), L('R', '*Tres primi versiculi%s.*' % ('' if key == 'dominicus' else ' tantum'), '*The first three verses%s.*' % ('' if key == 'dominicus' else ' only'), p, sh='Its first three verses:')] + common('magnificat', 0, 3) + gloria(p)
                elif la == 'magnificat': out += [L('H2', 'Canticum B. Mariæ.', 'The Magnificat', p), L('R', '*Ad Magnificat.*', '*At the Magnificat.*', p, sh='The book names the *Magnificat* here and gives no verses; at Lauds it has only the first three of the *Benedictus.*')] + common('magnificat') + gloria(p)
                elif la == 'nunc': out += [L('H2', 'Canticum Simeonis.', 'The Nunc dimittis', p)] + common('nunc') + gloria(p)
                elif la in ('ps116', 'ps8', 'ps23'): out += [psalm(la[2:], p)] + common(la) + gloria(p)
                else: out += common(la)
            elif k == '=':
                b = bare(la[2:]); z = [x for r in O.values() for x in r if x[0] == 'O' and bare(x[1]).startswith(b)]; assert len(z) == 1, (key, h, la, len(z)); out += [L('H2', 'Oratio.', 'Collect', p), L('P', z[0][1], z[0][2], z[0][3])]
            elif k == 'S': n = re.search(r'\d+', la)[0]; out.append(psalm(n, p))
            elif k == 'P': out.append(L('T', la, en, p, ve=1))
            elif k in 'NM': out.append(L('T', la, en, p, lab='Ant.'))
            elif k == 'I': out += [L('H2', 'Invitatorium.', 'Invitatory', p), L('T', la, en, p)]
            elif k == 'H':
                if not hy: out.append(L('H2', 'Hymnus.', 'Hymn', p))
                hy = 1; out.append(L('T', la, en, p, hy=1))
            elif k == 'C': a, b = la.split(' :: '); out += [L('H2', 'Capitulum. ' + a, 'Chapter. ' + re.sub(r'^\S+', lambda m: BOOKS[m[0]], a).replace(' et ', ' and ').rstrip('.').replace('. ', ' '), p), L('T', b, en, p)]
            elif k == 'B': out += [L('T', la, en, p, lab='Ben.'), L('A', 'Amen.', 'Amen.', p)]
            elif k == 'L':
                a, b = la.split(' :: '); n = re.search(r'L[eé]ctio (I+)', a)[1]; e = 'Lesson %d' % len(n); q = re.search(r'Cap\. (\d+)', a)
                if q: e += '. %s %s' % ('Wisdom' if n == 'I' else 'Ecclesiasticus', q[1])
                out += [L('H2', re.sub('é', 'e', a), e, p), L('T', b, en, p)]
            elif k == 'E': out += resp(la, en, p)
            elif k == 'O': out += [L('H2', 'Oratio.', 'Collect', p), L('P', la, en, p)]
            elif k == 'R' and re.match('(Ad )?Memóriam? ', la): out.append(L('H2', flat(la), en.rstrip('.').replace('At the ', ''), p))
            elif k == 'R' and '℣' in la: out.append(L('R', '*Hic* ℣. Salútem. *dicitur ante Laudes et omnes Horas.*', '*This* ℣. Health of mind, *is said before Lauds and all the Hours.*', p, sh='This versicle and its answer come before Lauds and all the Hours.'))
            elif k == 'R': e = en.strip('*').rstrip('.:') + '.'; out.append(L('R', '*' + flat(la).rstrip('.:') + '.*', '*' + e + '*', p, sh=e))
            elif k in 'TVA': out.append(L(k, la, en, p))
            else: raise ValueError(k)
        if ind(key, h): i = next(i for i, x in enumerate(out) if x['la'].startswith('Te Deum')) if h == 'mat' else len(out); out[i:i] = ind(key, h)
        parts.append(dict(id=h, la=HRS[h][0], en=HRS[h][1], lines=out))
    for p in parts: ends(p['lines'], False)
    return parts


# what the book says of indulgences, in its own words, where it says it
IND = {('dominicus', 'mat'): ('Leo XIII. 23 Aug. 1890 alumnis univ. etiam Tertiar. Ord. S. Dominici, qui corde saltem contrito ac devote ℟. *O spem miram* cum respect. ℣℣. sive privatim, sive una simul in choro aut alibi publice recitaverint, concessit Indulg. defunct. quoque applicab. 500 dierum semel quolibet anni die acquirendam; plenariam vero, animabus pariter purgatorii applicab., 25 Maii, 4 Aug. et 15 Sept. iisdem Alumnis ac Tertiariis, qui memoratum ℟. etc. integro anno quotidie, uti supra, recitaverint, simulque, dictis diebus, vere pœnitentes, confessi ac S. Synaxi refecti, aliquandiu, ad mentem S. Suæ, pias ad Deum preces effuderint.',
                              'Leo XIII, on 23 August 1890, granted to all the members of the Order of Saint Dominic, the Tertiaries also, who with at least a contrite heart devoutly say the responsory *O spem miram* with its verses, privately, or together in choir or publicly elsewhere, an indulgence, applicable also to the dead, of 500 days, to be gained once on any day of the year; and a plenary indulgence, likewise applicable to the souls in purgatory, on 25 May, 4 August and 15 September, for the same members and Tertiaries who have said the said responsory every day for a whole year, as above, and who on those days, truly penitent, having confessed and received Holy Communion, pray devoutly to God for some time for the intention of His Holiness.', 183),
       ('thomas', 'com'): ('Leo XIII. 26 Martii 1887 annuit ut omnes utriusque sexus christifideles, qui corde saltem contrito præfatum Officiolum S. Thomæ Aquinatis devote recitaverint, Indulgentiam 300 dierum, fidelibus quoque defunctis applicabilem, semel in die lucrari valeant.',
                           'Leo XIII, on 26 March 1887, granted that all the faithful of either sex who with at least a contrite heart devoutly say the foregoing Little Office of Saint Thomas Aquinas may gain once a day an indulgence of 300 days, applicable also to the faithful departed.', 212),
       ('thomas', 'ora'): ('Leo XIII. 3 Julii 1885 concessit omnibus Christifidelibus semel in die 200 dierum Indulgentiam.', 'Leo XIII, on 3 July 1885, granted to all the faithful an indulgence of 200 days, once a day.', 213)}
INDS = 'The book notes here an indulgence of Leo XIII. Whether it still holds is for present Church law to say.'


ABOUT = {
    'sapientia': [['Where it comes from', 'The book gives it as the work of Blessed Henry Suso, of the Order of Preachers (died 1366). The hymns are parts of “Jesu dulcis memória”, spread over the Hours. The text is that of the Order’s own book of the Office of Our Lady, printed in 1895.']],
    'sacramentum': [['Where it comes from', 'The hymns are those of Saint Thomas for Corpus Christi, divided over the Hours; it has no psalms and no Lauds.']],
    'crux': [['Where it comes from', 'The hymns are those of the feasts of the Cross and of Passiontide; the responsories follow the Passion hour by hour. It has no psalms and no Lauds.']],
    'spiritus': [['Where it comes from', 'The hymns are those of Pentecost, divided over the Hours. It has no psalms and no Lauds.']],
    'angeli': [['Where it comes from', 'It is said to one’s own Angel guardian. It has three verses of a psalm at each Hour, and no Lauds.']],
    'dominicus': [['Where it comes from', 'The antiphons, hymns and responsories are mostly those of the Office of Saint Dominic. At Lauds and Vespers it has a memorial of Saint Augustine, whose Rule the Order keeps. After it stands the prayer of Blessed Jordan of Saxony, the second Master of the Order.']],
    'thomas': [['Where it comes from', 'Approved by a decree of the Congregation of Rites, 28 February 1887. The antiphons, hymns and responsories are mostly those of the Office of Saint Thomas.']]}
ALL = [['When it is said', 'The book names no day for it: it is a private devotion, for any day.'],
       ['What is written out', 'Where the book has “etc.” or “ut supra”, the words stand here in full, from the place it names; and the endings of the prayers, which it cuts short, by the rule of the Breviary (1909, p. lxv). It prints the Glória Patri after the first psalm only; here it follows every psalm and canticle, as in the Office.'],
       ['The accents', 'The book prints none; they follow the Breviary.'],
       ['The notes', 'The book has none: it was made to be said. Where an antiphon, a responsory or a hymn stands with the same words in the Order’s chant books, its melody is given from there, as in the Office of this site (Antiphonaries of 1862 and 1933, Matutinum of 1936; the Te Deum: Processionary of 1913). A hymn spread over the Hours keeps the tune of the hymn it is taken from.%s The rest is in words.'],
       ['The English', 'The psalms and the lessons and chapters from Scripture are from the Douay-Rheims Bible; collects that stand in the Saint Dominic Missal (1959) are given as it has them. All else is an unofficial translation made with AI, for understanding only.']]
# ---- the notes (officiola_notes.json): each antiphon, responsory and hymn that stands with these very words in the Order's chant books, as the Office of the site has it. The strophes of a hymn that the
# book spreads over the Hours go to the tune of the hymn they belong to; those of the Eternal Wisdom at Sext, None, Vespers and Compline stand in no hymn of the chant books: they have the tune that the same poem has at Matins.
NOTES = json.load(open(os.path.join(D, 'officiola_notes.json'), encoding='utf-8')); CH = {k: dict(v) for k, v in NOTES['scores'].items()}
fold = lambda t: bare(re.sub(r'\[\+|\]', '', t).replace('ǽ', 'æ')).replace('j', 'i').replace('y', 'i')
def tie(rid, parts, NOTES=NOTES, raw='LO_RAW'):
    if os.environ.get(raw): return parts   # (for the script that finds the notes)
    for p in parts:
        out, n = [], 0
        for l in p['lines']:
            n = n + 1 if l.get('hy') else 0
            if n > 1: l['hy'] = 2
            key = '%s|%s|' % (rid, p['id'])
            if l.get('hy') and '%s|%s' % (rid, p['id']) in NOTES['noamen'] and re.search(r' Amen\.\]?$', l['la']):   # (the tune's Amen is not in the score: it stands in words, for itself)
                b = l['la'].endswith(']'); l = dict(l, la=re.sub(r' Amen\.\]?$', ']' if b else '', l['la']), en=re.sub(r' Amen\.$', '', l['en'])); out += [l, dict(l, la='[+Amen.]' if b else 'Amen.', en='Amen.', hy=3)]; g = NOTES['lines'].get(key + fold(l['la'])); l.update({'g': g} if g else {}); continue
            g = NOTES['lines'].get(key + fold(l['la'])) if l.get('hy') or l.get('lab') or l['k'] in 'TV' else None
            if g: l['g'] = g
            out.append(l)
        p['lines'] = out
    return parts


RITES = [dict(id=SAY[k][0], title=dict(la=SAY[k][1], en=SAY[k][2]), sw=[], rows=[], editions={'1895': dict(label='1895', era='old', book='Officium Beatæ Mariæ Virginis for the friars and sisters of the Order, 1895', la=SAY[k][1], about=ABOUT[k] + [[a, b.replace('%s', ' The strophes at Sext, None, Vespers and Compline are in none of those books; they have the tune of the same poem at Matins.' if k == 'sapientia' else '')] for a, b in ALL], parts=tie(SAY[k][0], office(k)))}) for k in SAY]
if __name__ == '__main__':
    for r in RITES:
        print(r['id'], [(p['id'], len(p['lines'])) for p in r['editions']['1895']['parts']])
