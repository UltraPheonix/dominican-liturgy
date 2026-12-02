#!/usr/bin/env python3
"""Read a yearly "Calendarium Ord. Praed. reformatum" (1960 rubrics; media.churchmusicassociation.org/dominican/CYY.pdf,
text made with `pdftotext -layout`) into tools/cal60/years/YYYY.json.

What the calendar gives (its own footnote 1, C26 p.1): page numbers of the Missal of 1933 (M33), 1939 (M39) and 1965 (M65)
"in quibus inveniuntur festa translata in anno 1960, vel addita post 1965"; a superscript 2 marks a second (last) Gospel;
"123 S1 (1)" means "after page 123, in the first supplement, page 1".  Its "Item nota" (after 31 Dec): feasts of O.P. saints
canonised after 1962 and the proper feasts of S.F.A.S. are added; "Festum III cl., si est memoria obligatoria. Memoria, si
est memoria ad libitum."

Output per year: days[] {date, title, class, refs, gospel2, provincial, memoriae[], notes[]}, footnotes[],
particular[] (the diocesan and conventual proper feasts of the Province of the Holy Name, by place), beati[] (the
"Elencus Beatorum O.P. quorum festa alicubi celebrantur", with province numbers), sigla{} (province number -> name).
usage: parse.py C26.txt 2026"""
import re, json, sys, os

MONTHS = ['IANUARIUS', 'FEBRUARIUS', 'MARTIUS', 'APRILIS', 'MAIUS', 'IUNIUS', 'IULIUS', 'AUGUSTUS', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER']
CLS = re.compile(r'\b(I{1,3}|IV|1)\.?\s*[cC]l\b|\b[cC]l\.,?\s*(I{1,3}|IV)\b')
NOTE_START = re.compile(r'\[?\s*(Memoria|Mem\.|Anniversarium|Ante |Post |Ultima |Locus |In |Cum |Item |Si |Oratio |Missa |Commemoratio |Feria )')
DAYLINE = re.compile(r'(?:(?:Ian|Feb|Mar|Apr|Mai|Iun|Iul|Aug|Sep|Oct|Nov|Dec)\.?\s+)?(\d{1,2}):\s+(.*)')


def split_ref(x):
    """'Title   (M33: 341; M39 38 (1); M65: 27)1' -> ('Title', 'M33: 341; M39 38 (1); M65: 27')."""
    t = x.rstrip()
    t = re.sub(r'\)\d$', ')', t)                       # footnote mark after the reference
    if not t.endswith(')'): return x.strip(), ''
    dep = 0
    for i in range(len(t) - 1, -1, -1):
        if t[i] == ')': dep += 1
        elif t[i] == '(':
            dep -= 1
            if dep == 0: break
    inner = t[i + 1:-1]
    if not re.match(r'\s*(M\s?(33|39|65)|\d+\*?)', inner): return x.strip(), ''
    return t[:i].strip(), inner.strip()


def klass(t):
    c = CLS.search(t)
    return ((c.group(1) or c.group(2)).replace('1', 'I')) if c else ''


def joinable(prev, t):
    """A wrapped line: the previous line has no reference yet and is not complete (a title with no class, an open bracket,
    or a Memoria line), and this line does not begin a new item."""
    if prev.count('[') > prev.count(']'): return True
    if split_ref(prev)[1]: return False
    if re.search(r'(,| in| et| a| de)$', prev) and not re.match(r'\[?\s*(Memoria|Mem\.|Anniversarium)', t): return True
    if not klass(prev) and not re.match(r'\[?\s*(Memoria|Mem\.|Anniversarium)', prev) and klass(t) and not NOTE_START.match(t): return True
    if NOTE_START.match(t) and not re.match(r'(III|II|IV|I)\s*cl', t): return False
    if re.match(r'\(M\s?\d', t): return True          # the reference alone on the next line
    if re.match(r'\[?\s*Memoria', prev): return bool(re.match(r'[a-zæœ]|[A-Z][a-zæœ]+ in |(Martyrum|Sociorum|Virginum|Confessorum)\b', t))
    return not klass(prev) and bool(re.match(r'(III|II|IV|I)\s*cl|[a-zæœ]|[A-ZÆŒ ,.]+$|Martyrum|Sociorum', t))


def infn_line(t):
    return bool(re.match(r'\d{1,2}\.\s', t))     # '20. Ascensionæ …' belongs to the appendix


def assign_dates(days, year, sparse):
    """Give each day its date.  Every day of the year is listed (except in the sparse 2011 calendar), so a missing or
    misprinted day number is read from the sequence: C20 prints '3' with no colon, ':' with no number, '14 … 13 …' for
    14, 15 Nov; C26 prints '23' for 22 Dec.  A printed number is kept when it continues the sequence."""
    for i in range(len(days) - 2, -1, -1):    # a stray number: '18: DOMINICA I IN QUADRAGESIMA I cl. 19:' then '19: Feria …' (C24)
        d = days[i]
        if d['lines'][0] == '' and d['printed'] is not None and days[i + 1]['printed'] == d['printed']:
            if i and len(d['lines']) > 1: days[i - 1]['lines'].extend(d['lines'][1:])
            del days[i]
    prev = {}
    for i, d in enumerate(days):
        mo, p = d['month'], d['printed']; last = prev.get(mo, 0)
        nxt = days[i + 1]['printed'] if i + 1 < len(days) and days[i + 1]['month'] == mo else None
        if p is not None and p == last + 1: n = p
        elif p is not None and p > last + 1 and (sparse or not (nxt == last + 2)): n = p
        else:
            n = last + 1
            d['misprint'] = p if p is not None else 'none'
        prev[mo] = n
        d['date'] = '%d-%02d-%02d' % (year, mo, n)
        del d['month'], d['printed']


def parse(path, year):
    L = open(path, encoding='utf8').read().split('\n')
    days, footnotes, particular, beati, sigla = [], [], [], [], {}
    month, cur, part, place, infn, prevmonth, usprov = -1, None, 'days', None, False, -1, None
    L2 = []
    for raw in L:      # two days printed on one line: '… II cl. 4:' (C22, 3-4 Jul), '…(M33: 128* S2 (1)) 29: S. Francisci' (C24)
        L2.extend(re.split(r'(?<=cl\.|..\))\s+(?=\d{1,2}:(?:\s|$))', raw.replace('\f', '')))
    for raw in L2:
        s = raw.rstrip(); t = s.strip()
        if not t: continue
        if part == 'days':
            if t in MONTHS: month = MONTHS.index(t); continue
            if month == 11 and re.match(r'(Item nota|FESTIVITATES PARTICULARES|Elencus)', t): part = 'particular'
        if part == 'end': continue
        if part in ('particular', 'beati', 'sigla'):
            if t.startswith('Elencus'): part = 'beati'; month = -1; continue
            if re.match(r'Sigla', t): part = 'sigla'; continue
        if part == 'particular':
            mp = re.match(r'PROVINCI(A|Æ)\s+(S\.|SS\.|SANCT).*', t)
            if mp and not t.startswith('IN '): usprov = t; place = None; continue
            if re.match(r'IN (PROVINCIA|ARCHIDI|DI|CONVENTU|ARCHIDIOECESI)', t): place = t; continue
            if place is None: continue
            # a whole line in brackets, date included ("[Jan. 21: S. Mainradi ... III cl.]", Lausanne): kept, with its bracket
            lead = '[' if re.match(r'\[(?:Ian|Jan|Feb|Mar|Apr|Mai|May|Iun|Jun|Iul|Jul|Aug|Sep|Oct|Nov|Dec)', t) else ''
            t1 = t[1:] if lead else t
            m = re.match(r'((?:Ian|Jan|Feb|Mar|Apr|Mai|May|Iun|Jun|Iul|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[.,]?\s*\d{1,2}|Dom[^:]{0,40}|Dominica[^:]{0,40}|Feria[^:]{0,40}|Sabbato[^:]{0,40}):\s*(.*)', t1) or \
                re.match(r'((?:Ian|Jan|Feb|Mar|Apr|Mai|May|Iun|Jun|Iul|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[.,]?\s*\d{1,2})\s{2,}(.*)', t1)
            if m: particular.append({'province': usprov, 'place': place, 'when': m.group(1), 'lines': [lead + m.group(2)]})
            elif particular and particular[-1]['place'] == place: particular[-1]['lines'].append(t)
            continue
        if part == 'beati':
            if t in MONTHS: month = MONTHS.index(t); continue
            m = re.match(r'(\d{1,2})(?:\s*\(vel \d+ anno bissextili\))?[:.]\s*(.+?)\s{2,}([\d, ]+)$', t)
            if m and month >= 0: beati.append({'month': month + 1, 'day': int(m.group(1)), 'title': m.group(2).strip(), 'provinces': [int(x) for x in re.findall(r'\d+', m.group(3))]})
            elif beati and not re.fullmatch(r'\d+', t) and not t.startswith('*'): beati[-1]['title'] += ' ' + t
            continue
        if part == 'sigla':
            if t.startswith('Nota'): part = 'end'; continue
            for n, name in re.findall(r'(\d{1,2})\.\s+(.+?)(?=\s{2,}\d{1,2}\.|$)', t): sigla[int(n)] = name.strip(' ,.;')
            continue
        if month < 0: continue
        m = re.match(r'(?:(?:Ian|Feb|Mar|Apr|Mai|Iun|Iul|Aug|Sep|Oct|Nov|Dec)\.?\s+)?(\d{1,2})?\s*([:;.])?(?:\s+(\S.*)|$)', s) if s[:1] not in ' ' else None
        if m and (m.group(1) or m.group(2) in (':', ';')) and (m.group(1) is None or int(m.group(1)) <= 31):
            cur = {'month': month + 1, 'printed': int(m.group(1)) if m.group(1) else None, 'lines': [(m.group(3) or '').strip()]}; days.append(cur); infn = False
        elif re.fullmatch(r'\d{1,2}', t):
            if len(s) - len(s.lstrip()) > 60: continue        # a page number
            footnotes.append(''); infn = True                 # a footnote mark standing alone begins the footnote
        elif infn and not re.match(r'\[?\s*(Memoria|Anniversarium)', t): footnotes[-1] = (footnotes[-1] + ' ' + t).strip()
        elif cur is not None:
            infn = False
            if joinable(cur['lines'][-1], t): cur['lines'][-1] += ' ' + t
            else: cur['lines'].append(t)
    assign_dates(days, year, year == 2011)
    for d in days:
        d['title'], d['refs'] = split_ref(d['lines'][0])
        d['class'] = klass(d['title'])
        d['provincial'] = d['title'].startswith('[')
        d['memoriae'], d['notes'] = [], []
        for x in d['lines'][1:]:
            xt, xr = split_ref(x)
            if re.match(r'\[?\s*(Memoria|Mem\.)', xt): d['memoriae'].append({'title': xt, 'refs': xr, 'provincial': xt.startswith('[')})
            elif re.match(r'\[?\s*Anniversarium', xt): d['memoriae'].append({'title': xt, 'refs': xr, 'anniv': True})
            elif not xt and xr or xt == '.': d['refs'] = d['refs'] or xr
            elif re.match(r'(S\.|Ss\.|B\.|Bb\.|Dominica|Feria)\s', xt):
                d.setdefault('also', []).append({'title': xt, 'refs': xr})   # printed under the day without "Memoria": a feast or Sunday it outranks (C19 21 Mar, 29 Sep)
            else: d['notes'].append({'text': xt, 'refs': xr})
        d['gospel2'] = bool(re.search(r'\d\*?\]?2(;|$)', d['refs']))
        del d['lines']
    for p in particular:
        p['title'], p['refs'] = split_ref(' '.join(p.pop('lines')))
    return {'year': year, 'source': os.path.basename(path).replace('.txt', '.pdf'), 'footnotes': footnotes, 'days': days,
            'particular': particular, 'beati': beati, 'sigla': sigla}


if __name__ == '__main__':
    p, y = sys.argv[1], int(sys.argv[2]); out = parse(p, y)
    od = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'years'); os.makedirs(od, exist_ok=True)
    json.dump(out, open(os.path.join(od, '%d.json' % y), 'w'), ensure_ascii=False, indent=1)
    print(y, 'days', len(out['days']), 'no-class', sum(1 for d in out['days'] if not d['class'] and not d['provincial']),
          'particular', len(out['particular']), 'beati', len(out['beati']), 'sigla', len(out['sigla']))
