#!/usr/bin/env python3
"""Four Hours of 2026 whose antiphons went against the rubrics of their Breviary (found 27 Dec 2026, when every Hour of the two Offices was counted
against the rubrics on antiphons; the like days stand right in 2027). Two Vespers of 1954:

  2026-12-03  S. Francis Xavier, Totum Duplex, II Vespers: had one antiphon of the Common over the psalms of the Common. "In quolibet alio Festo Toto
              Duplici (exceptis I Vesp. confer. n. 8) et infra ... semper dicuntur Psalmi cum Antiphonis ad omnes Horas ... ut in Psalterio de occurrenti
              hebdomadæ die" (§ XII n. 4, p. [22]). The five psalms and five antiphons of Thursday, as on 10 Dec. 2026.
  2026-11-23  S. Clement, Duplex, II Vespers to the Chapter: had the feria's. "Quod si aliquod ex Festis prædictis proprias ... habeat Antiphonas in
              Matutino, Laudibus aut Vesperis, eas cum suis Psalmis ... retineat" (§ XII n. 4, p. [22]). His own antiphon, as on 23 Nov. 2027 (p. 1807).

Two Memoriæ of S. Britius at Lauds, on days whose own Office is of the Common of a Confessor: the Memoria had the very antiphon of the Benedictus.
  1909: 2026-11-13; 1954: 2026-11-14.  "In Laudibus, Memoria prima fiat per secundam Antiphonam Laudum" (Breviary 1909 § XXXII n. 6; 1924 § XXXII
  n. 7, p. [42]). Antiphon and versicle as in the Memoria of S. Julian, 27 Jan. 2027 (1909), and of B. Guala, 3 Sept. 2027 (1954).

The rows are taken from the day named, with their pages; no text is written here. A second run changes nothing.   python3 tools/office/antfix26.py"""
import hashlib, json, os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'office')
load = lambda k: json.load(open(os.path.join(D, k[:4], k[5:] + '.json'), encoding='utf-8'))
for day, src in (('2026-12-03', '2026-12-10'), ('2026-11-23', '2027-11-23')):
    a, b = load(day), load(src)
    old, new = a['h']['Vespera'][1:6], b['h']['Vespera'][1:6]
    if old == new: print(day, 'as it should be'); continue
    a['h']['Vespera'][1:6] = new
    used = {x for h in a['h'].values() for r in h for x in r}
    for r in new:
        for x in r:
            if x in b['b']: a['b'][x] = b['b'][x]
            if x in b['k']: a['k'][x] = b['k'][x]
    for r in old:
        for x in r:
            if x not in used:
                for part in ('b', 'k'): a[part].pop(x, None)
    json.dump(a, open(os.path.join(D, day[:4], day[5:] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(day, 'Vespers 1-5 from', src)

hid = lambda s: hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:10]
SIGN = re.compile(r'^<r>(?:Ant\.|℣\.|℟\.)</r> (?!Amen)')
for off, day, src, who, whom in (('office1909', '2026-11-13', '2027-01-27', 'S. Br', 'Juliáni'), ('office', '2026-11-14', '2027-09-03', 'S. Br', 'Gualæ')):
    O = os.path.join(D, '..', off); C = json.load(open(os.path.join(O, 'common.json'), encoding='utf-8'))
    get = lambda k: json.load(open(os.path.join(O, k[:4], k[5:] + '.json'), encoding='utf-8'))
    a, b = get(day), get(src); T = lambda d, x: d['b'].get(x) or C[x]
    find = lambda d, w: next(r for r in d['h']['Laudes'] if T(d, r[0]).startswith('<h>Memoria') and w in T(d, r[0]).split('\n')[0])
    row, model = find(a, who), find(b, whom); new = []
    for j in (0, 1):
        t, m = T(a, row[j]).split('\n'), [x for x in T(b, model[j]).split('\n') if SIGN.match(x)][:3]
        at = [i for i, x in enumerate(t) if SIGN.match(x)][:3]
        assert len(m) == len(at) == 3
        for i, x in zip(at, m): t[i] = x
        new.append('\n'.join(t))
    ids = [hid(x) for x in new]
    if ids == row: print(day, 'as it should be'); continue
    old = list(row); row[:] = ids; a['b'].update(zip(ids, new))
    if 'k' in a and old[0] in a['k']:
        a['k'][ids[0]] = a['k'].pop(old[0]) + '; the antiphon and versicle: § XXXII.7 (p. [42], pdf 62), "In Laudibus, Memoria prima fiat per secundam Antiphonam Laudum"'
    used = {x for h in a['h'].values() for r in h for x in r}
    for x in old:
        if x not in used: a['b'].pop(x, None)
    json.dump(a, open(os.path.join(O, day[:4], day[5:] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(day, off, 'Memoria of S. Britius:', new[0].split('\n')[1])
