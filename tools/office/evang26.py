#!/usr/bin/env python3
"""The Gospel at the Pretiosa of the Breviary of 1909, and the days whose Gospel, Homily or Compline was not the book's own (29 Dec 2026, Joseph: "some of the proper gospels
of prime are still not working"; "The compline nunc Dimittis Antiphon is wrong").  Run by after.sh after antfix26.py, before pack.py; a second run changes nothing.

1. 1909, every day that has a Gospel: the day's own Gospel for everyone.  "In princípio" stands in the book only for "Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in
   promptu non habuerint" (vol. 1 p. 26, pdf 112): who has it on the screen before him has it at hand.  Until now one who had chosen "Alone" read John 1 on every such day.  In the Office
   of 1954 this was settled on 22 Dec 2026 (pretiosa54.py, rule 6; v621).
   And the 15 days that read the Constitutions: "De Constitutionibus extra Chorum aut Capitulum dicatur Lectio. Prolog." is for one alone; the choir had it after its own lesson, two lessons
   for one.
2. 1909, HOM: "Homilia in Evangelium ... de Communi" as the feast's own page names it; the Pretiosa follows Matins ("semper legatur de Evangelio festi, nisi aliquando occurrat legi Hom.
   alterius Evangelii quam festi ... tunc enim in Pretiósa legetur illud Evangelium quod lectum est in Matutinis", vol. 1 p. 300, pdf 386).
3. 1909, GOSPEL: days whose Matins were right and only the Pretiosa was not.
4. 1909, COMPL: the antiphons of Compline of three feasts of our Lady ("ad utrumque Completorium").
5. 1954, 16 Dec 2026: Prime and Compline were still in the form of the Breviary of 1962.
6. 30 Dec 2026, the check Joseph asked for: the label "Benedictio" (and on 16 Dec 2026 "Hymnus") stood in Latin over an English text (rule: never Latin in the English); it is "Blessing", "Hymn", as on
   every other day.  1909, the Lesson of the Prologue for one alone (vol. 1 p. 26, pdf 112): "Quóniam" with its accent on four days that had it without, as on the
   other eleven (the page prints the word in capitals, QUONIAM, which bear no accent; "Quóniam confirmáta" stands lower on the same page).
Every text is taken from another day of the same Office that has the same Homily, Gospel or antiphon; no text is written here.   python3 tools/office/evang26.py [1909|1954]"""
import hashlib, json, os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data')
SINT, NOLITE, PEREGRE = '2027-11-24', '2027-11-20', '2027-11-15'
# day: (the day the Homily is taken from, the page that names it)
HOM = {'2026-11-03': ('2027-11-03', 'B. Simon Ballacchi: "Ecce nos relíquimus ómnia", Matt. 19 (vol. 2 pdf 1029)'),
       '2026-11-04': ('2027-11-04', 'S. Charles: "Homo péregre proficíscens", Matt. 25 (vol. 2 pdf 1030)'),
       '2026-11-06': ('2027-11-06', 'BB. Jerome, Valentine, Francis, Hyacinth: "Videns Jesus turbas", Matt. 5 (vol. 2 pdf 1034)'),
       '2026-11-13': (NOLITE, 'S. Didacus: "Nolíte timére pusíllus grex", Luke 12 (vol. 2 pdf 1061)'),
       '2026-11-14': (SINT, 'B. John Licci: "Sint lumbi", Luke 12 (vol. 2 pdf 1062)'),
       '2026-11-15': (PEREGRE, 'B. Albert the Great: "Homo péregre proficíscens", Matt. 25 (vol. 2 pdf 1064)'),
       '2026-11-20': (NOLITE, 'S. Felix of Valois: "Nolíte timére pusíllus grex", Luke 12 (vol. 2 pdf 1073)'),
       '2026-11-24': (SINT, 'S. John of the Cross: "Sint lumbi", Luke 12 (vol. 2 pdf 1090)'),
       '2026-11-26': (SINT, 'S. Andrew Avellino: "Sint lumbi", Luke 12 (vol. 2 pdf 1098)'),
       '2026-12-01': (PEREGRE, 'B. James of Benefactis: "Homo péregre proficíscens", Matt. 25 (vol. 1 pdf 772, vol. 2 pdf 1103)'),
       '2026-12-02': (SINT, 'B. John of Vercelli: "Sint lumbi", Luke 12 (vol. 2 pdf 1111)'),
       '2026-12-16': (SINT, 'B. Sebastian Maggi: "Sint lumbi", Luke 12 (vol. 1 pdf 820)'),
       '2027-09-09': (SINT, 'B. Andrew Abellon: "Sint lumbi", Luke 12 (vol. 2 pdf 558; vol. 1 pdf 1254)'),
       '2027-12-02': (SINT, 'B. John of Vercelli: "Sint lumbi", Luke 12 (vol. 2 pdf 1111)'),
       '2027-12-06': ('2026-12-09', 'S. Nicholas: "Homo péregre proficíscens", Matt. 25 (vol. 1 pdf 786); had "Vos estis sal terræ", the Homily of S. Ambrose on the next page')}
GOSPEL = {'2026-11-08': ('2027-11-14', 'the Patronage of our Lady: as in the Feasts of the B.V.M., Luke 11 (vol. 2 pdf 1040)'),
          '2026-11-28': ('2027-12-23', 'B. Zdislava: Matt. 13, "Símile est regnum cælórum thesáuro" (vol. 2 pdf 1101)'),
          '2026-12-11': ('2026-12-15', 'in the Octave of the Immaculate Conception: the Gospel of the feast, Luke 1 (vol. 1 p. 300, pdf 386; pdf 796)'),
          '2026-12-12': ('2026-12-15', 'the same'),
          '2027-04-29': ('2027-12-09', 'S. Peter Martyr: Luke 9, printed under "Ad Pretiosa" (vol. 1 p. 1117, pdf 1203); had the Gospel of S. Peter\'s Chair')}
COMPL = {'2026-11-20': ('2027-11-20', 'the Presentation: "ad utrumque Completorium ... Virgo María", "Corde et ánimo" (vol. 2 p. 992, pdf 1074)'),
         '2026-11-21': ('2027-11-21', 'the same'),
         '2026-12-17': ('2027-12-17', 'the Expectation: "ad utrumque Completorium ... Ecce Virgo concípiet", "Ecce ancílla Dómini" (vol. 1 p. 735, pdf 821)'),
         '2026-12-18': ('2027-12-18', 'the same'),
         '2027-05-24': ('2027-09-12', 'our Lady Help of Christians: "Ad Nunc dimíttis Ana. Sub tuum præsídium" (vol. 2 p. 487, pdf 569)')}

class Office:
    def __init__(s, name):
        s.b = os.path.join(D, name); s.C = json.load(open(os.path.join(s.b, 'common.json'), encoding='utf-8')); s.days = {}; s.old = {}
        s.h = (lambda t: hashlib.blake2b(t.encode('utf-8'), digest_size=8).hexdigest()[:10]) if name == 'office1909' else (lambda t: hashlib.sha1(t.encode('utf-8')).hexdigest()[:10])
        s.names = [y + '-' + f[:-5] for y in sorted(os.listdir(s.b)) if re.match(r'20\d\d$', y) for f in sorted(os.listdir(os.path.join(s.b, y))) if re.match(r'\d\d-\d\d\.json$', f)]
    def get(s, k):
        if k not in s.days:
            t = open(os.path.join(s.b, k[:4], k[5:] + '.json'), encoding='utf-8').read(); s.days[k] = json.loads(t); s.old[k] = t
        return s.days[k]
    def T(s, d, x): return d.get('b', {}).get(x) or s.C[x]
    def row(s, d, h, rx): return next(i for i, r in enumerate(d['h'][h]) if re.search(rx, s.T(d, r[0]), re.M))
    def put(s, d, h, i, la, en):
        new = [s.h(la), s.h(en)]
        if [s.T(d, x) for x in d['h'][h][i]] == [la, en]: return False
        d['h'][h][i] = new
        for x, t in zip(new, (la, en)):
            if s.C.get(x) != t: d.setdefault('b', {})[x] = t
        return True
    def copy(s, d, h, i, src, j):
        return s.put(d, h, i, *[s.T(src, x) for x in src['h'][h][j]])
    def save(s):
        n = 0
        for k, d in s.days.items():
            used = {x for h in d['h'].values() for r in h or [] for x in r}
            for p in ('b', 'k'):
                if p in d and s.old[k] != json.dumps(d, ensure_ascii=False, separators=(',', ':')):
                    for x in [x for x in d[p] if x not in used and x in s.was.get(k, ())]: del d[p][x]
            t = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            if t != s.old[k]: open(os.path.join(s.b, k[:4], k[5:] + '.json'), 'w', encoding='utf-8').write(t); n += 1
        return n
    was = {}

ALONE = re.compile(r'^⟦af?⟧(?:<n>¶? ?(?:Fratres qui extra Chorum|Brethren who are outside)|<r>(?:Secúndum Joánnem\. Cap\. 1\.|According to John\. Chapter 1)</r>|In princípio erat|In the beginning was|<r>℟\.</r> (?:Deo grátias|Thanks be to God)\.)')
CHOIR = re.compile(r'^⟦c⟧(?=<r>(?:Secúndum|According to) |(?:<c>)?(?:I|A)(?:</c>)?(?:n illo témpore|t that time)|[^<⟦]|<c>|<r>℟\.</r> (?:Deo|Thanks))')
def plain(t):
    """rule 1: the lines of John 1 out, the day's own Gospel for all"""
    return '\n'.join(re.sub(r'^<c>(\w)</c>', r'\1', CHOIR.sub('', l)) for l in t.split('\n') if not ALONE.match(l))      # (a large red letter stood on some days and not on others)
def prologue(t):
    """the Constitutions: the three lines after "De Constitutionibus extra Chorum aut Capitulum dicatur" are for one alone; they stood for all, after the lesson of the choir"""
    L = t.split('\n'); i = next(k for k, l in enumerate(L) if re.search(r'De Constitutionibus extra Chorum|From the Constitutions, outside', l))
    return '\n'.join(L[:i + 1] + [l if l.startswith('⟦') else '⟦a⟧' + l for l in L[i + 1:]])
def gospel(t):
    """the three lines of the Gospel in a cell already plain: heading, words, answer"""
    L = t.split('\n'); i = next(k for k, l in enumerate(L) if re.match(r'<r>(?:Secúndum|According to) ', l)); return L[i:i + 3]
LABEL = [('<r>Benedictio.</r>', '<r>Blessing.</r>'), ('<r>Hymnus</r>', '<r>Hymn</r>')]
def labels(O, en):
    """rule 6: the label over an English text in English; en: how the number of an English text is made in this Office"""
    say = []
    for k in O.names:
        d = O.get(k); hit = []
        for h, rows in d['h'].items():
            for r in rows or []:
                if len(r) < 2 or not isinstance(r[1], str) or r[1].startswith('@'): continue
                t = new = O.T(d, r[1]) if r[1] in d.get('b', {}) or r[1] in O.C else ''
                for a, b in LABEL: new = new.replace(a, b)
                if new == t: continue
                x = en(new); old = r[1]; r[1] = x; hit.append(h)
                if O.C.get(x) != new: d.setdefault('b', {})[x] = new
                if old in d.get('k', {}): d['k'][x] = d['k'][old]
        if hit: say.append((k, sorted(set(hit))))
    return say
def nineteen09():
    O = Office('office1909'); O.was = {k: {x for h in O.get(k)['h'].values() for r in h or [] for x in r} for k in O.names}
    LES = r'^<h>Lectio</h>'; n = c = 0; say = []
    for k in O.names:
        d = O.get(k)
        for i, r in enumerate(d['h'].get('Prima') or []):
            la, en = (O.T(d, x) for x in r)
            if 'Fratres qui extra Chorum' in la or la.startswith('<h>Lectio</h>') and '\n<c>I</c>n illo' in la: n += O.put(d, 'Prima', i, plain(la), plain(en))
            elif 'De Constitutionibus extra Chorum' in la: c += O.put(d, 'Prima', i, prologue(la), prologue(en))
    for k, (s, why) in HOM.items():
        d, e = O.get(k), O.get(s); done = False
        for q in ('vij', 'viij', 'ix'):
            rx = r'^<h>Lectio %s</h>' % q; done |= O.copy(d, 'Matutinum', O.row(d, 'Matutinum', rx), e, O.row(e, 'Matutinum', rx))
        done |= O.copy(d, 'Prima', O.row(d, 'Prima', LES), e, O.row(e, 'Prima', LES))
        if done: say.append((k, why))
    for k, (s, why) in GOSPEL.items():
        d, e = O.get(k), O.get(s); m = O.row(e, 'Prima', LES); G = [[re.sub(r'</?c>', '', x) for x in gospel(O.T(e, y))] for y in e['h']['Prima'][m]]
        i = O.row(d, 'Prima', LES)
        new = []
        for j in (0, 1):      # the frame of the lesson as on the other day, with this Gospel
            L = O.T(e, e['h']['Prima'][m][j]).split('\n'); at = next(q for q, l in enumerate(L) if re.match(r'<r>(?:Secúndum|According to) ', l)); new.append('\n'.join(L[:at] + G[j] + L[at + 3:]))
        if O.put(d, 'Prima', i, *new): say.append((k, why))
    for k in ('2026-11-02', '2027-11-02'):      # All Souls: the heading stood in the line of the Gospel
        d = O.get(k); i = O.row(d, 'Prima', LES); la, en = (O.T(d, x) for x in d['h']['Prima'][i])
        la = re.sub(r'^Secúndum Joánnem\. Cap\. v\. (In illo.*?) Tu autem Dómine\.$', r'<r>Secúndum Joánnem. Cap. 5.</r>\n\1 Tu autem Dómine miserére nostri.\n<r>℟.</r> Deo grátias.', la, flags=re.M)
        en = re.sub(r'^According to John, chapter 5\. (At that time.*?) But thou, O Lord\.$', r'<r>According to John. Chapter 5</r>\n\1 But thou, O Lord, have mercy upon us.\n<r>℟.</r> Thanks be to God.', en, flags=re.M)
        if O.put(d, 'Prima', i, la, en): say.append((k, 'All Souls: heading and answer, John 5 (vol. 2 pdf 1024)'))
    for k, (s, why) in COMPL.items():
        d, e = O.get(k), O.get(s); done = False
        for rx in (r'^<h>Psalmi</h>', r'^<r>Psalmus 133</r>', r'^<h>Canticum: Nunc dimittis</h>'):
            done |= O.copy(d, 'Completorium', O.row(d, 'Completorium', rx), e, O.row(e, 'Completorium', rx))
        if done: say.append((k, why))
    QU = 'uoniam ex præcépto Régulæ jubémur habére cor unum et ánimam unam in Dómino: justum est'
    for k in O.names:
        d = O.get(k)
        for i, r in enumerate(d['h'].get('Prima') or []):
            la, en = (O.T(d, x) for x in r)
            if QU in la and O.put(d, 'Prima', i, la.replace(QU, QU.replace('uoniam', 'uóniam')), en): say.append((k, 'the Prologue: Quóniam (vol. 1 p. 26, pdf 112)'))
    say += [(k, 'the label in English: ' + ', '.join(h)) for k, h in labels(O, O.h)]
    print('1909: the day\'s own Gospel for all on %d days; the Prologue of the Constitutions for one alone on %d' % (n, c)); [print('  ', *x) for x in say]; print('   files written:', O.save())
def nineteen54():
    """16 Dec 2026, B. Sebastian Maggi, Semiduplex, on the Ember Wednesday: Prime and Compline as on his feast in 2027, with the psalms of Wednesday (23 Dec 2026, a Semiduplex); the Gospel of the Feria,
    whose Homily Matins reads ("in Festis ... quæ incidunt in Ferias propriam Homiliam habentes, legendum est Evangelium Feriæ currentis", Martyrologium 1925 p. 360, pdf 197 L), as on the Ember Wednesday of 2027"""
    O = Office('office'); O.was = {k: {x for h in O.get(k)['h'].values() for r in h or [] for x in r if isinstance(x, str)} for k in O.names}
    for k, h in labels(O, lambda t: O.h('en' + t)): print('   ', k, 'the label in English:', ', '.join(h))
    print('   files written:', O.save()); O = Office('office'); k = '2026-12-16'; d, y, w, q = O.get(k), O.get('2027-12-16'), O.get('2026-12-23'), O.get('2027-12-15')
    if not any('Regula vel Evangelium' in O.T(d, r[0]) for r in d['h']['Prima']): print('1954: 16 Dec 2026 as it should be'); return
    O.was = {k: {x for h in d['h'].values() for r in h for x in r}}
    def rows(e, h, a, b): return [(e, r) for r in e['h'][h][a:b]]
    def psalms(e, h):
        i = O.row(e, h, r'^<h>Psalmi</h>'); j = O.row(e, h, r'^<h>Capitulum</h>'); return i, j
    for h in ('Prima', 'Completorium'):
        (i, j), (a, b) = psalms(y, h), psalms(w, h); R = rows(y, h, 0, i) + rows(w, h, a, b) + rows(y, h, j, None)
        if h == 'Prima': g = O.row(q, h, r'^<h>Evangelium</h>'); R = [(q, q['h'][h][g]) if O.T(e, r[0]).startswith('<h>Evangelium</h>') else (e, r) for e, r in R]
        new = []
        for e, r in R:
            r = list(r)
            for n in (0, 1):
                t = O.T(e, r[n])
                if t.startswith(('<h>Martyrologium</h>', '<h>Martyrology</h>')):
                    t2 = O.T(d, next(x for x in d['h'][h] if O.T(d, x[0]).startswith('<h>Martyrologium</h>'))[n]); luna = r'(Luna )[^.]*\.|(the )[^.]*( day of the Moon\.)|(?i:moon)[^.]*\.'
                    print('   ', t.split('\n')[1][:90], '|', t2.split('\n')[1][:90]); m1, m2 = t.split('\n'), t2.split('\n'); m1[1] = m2[1]; t = '\n'.join(m1); r[n] = O.h(t) if n == 0 else O.h('en' + t)
                d['b'][r[n]] = t
                if r[n] in e.get('k', {}): d['k'][r[n]] = e['k'][r[n]]
            new.append(r)
        d['h'][h] = new
    d['ht']['Prima'] = y['ht']['Prima']; print('1954: 16 Dec 2026: Prime and Compline'); print('   files written:', O.save())
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or '1909' in a: nineteen09()
    if not a or '1954' in a: nineteen54()
