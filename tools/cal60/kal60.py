#!/usr/bin/env python3
"""Derive the perpetual 1960 Dominican Kalendarium (the fixed feasts and Memoriae, by day) from the yearly Ordos read by
parse.py (tools/cal60/years/YYYY.json, 2018-2027).

A fixed feast shows in a year's Ordo either as the day's title (when it wins) or as a "Memoria" line (when it is a Memoria,
or a feast reduced to one by a higher day: Lenten ferias, Sundays), or as a bare line under the day (C19 21 Mar "S. Benedicti,
Abb. III cl."). Its class is the class printed when it wins; a feast that never wins in these ten years (St Gregory, 12 Mar,
always in Lent) keeps the class of the Missal (masses.js rank, from the Calendarium reformatum), else III.

Output: tools/cal60/kal60.json  {MMDD: [{title, cls, names[], years{won, mem}, prov}]}  and a report of what varies.
"""
import json, re, os, sys, unicodedata, collections
HERE = os.path.dirname(os.path.abspath(__file__))
YEARS = range(2018, 2028)

TEMPORAL = re.compile(r'''^(Feria|FERIA|Dominica|DOMINICA|DOMINICÆ|B\.\s?Mari(æ|ae)\s+Virg\.?\s+in\s+Sabbato|Votiva\s+B\.?\s?V\.?\s?M|Sabbatum|SABBATUM|DIES\s|:?DIES|Dies\s+infra|VIGILIA(\s|$)|Vigilia\s+(Ascensionis|Nativitatis\s+Domini|Pentecostes)|
  PENTECOSTES|ASCENSION|IN\s+ASCENSIONE|EPIPHANI|OCTAVA\s+NATIV|NATIVITAS\s+(DOMINI|D\.\s*N)|SS\.\s+TRINITATIS|SANCTISSIMÆ\s+TRINITATIS|SAN?CTISSIMI\s+(CORPORIS|CORDIS)|SANTISSIMI|
  Sanctissimi\s+Nominis|Ss\.\s+Nominis\s+Iesu|Sanctiss(im)?æ\s+Familiæ|S\.\s+Familiæ|Comm?e?m?eratio\s+Baptismatis|Baptisma\s+Domini|D\.\s*N\.\s*IESU\s+CHRISTI\s+REGIS|Litani|Feriæ|Memoria\s+(Feriæ|feriæ|Vigiliæ\s+Ascens|Litani|Dominicæ)|
  Anniversarium|Missa\s|.*infra\s+Oct|SS\.\s+(CORPORIS|CORDIS)|diei\s+infra|.*infra\s+Oct|Sabbati\s+infra|Memoriam\s|Sanctissi\s|SABBATO|In\s+Compassione|Sabbat[io]\s+(Quatt?uor\s+)?Temporum|ad\s+Missam|COMMEMORATIO\s+OMNIUM\s+FIDELIUM|In\s+Commemoratione\s+Omnium\s+Fidelium)''', re.X)


def fold(s):
    s = s.replace('æ', 'ae').replace('Æ', 'AE').replace('œ', 'oe').replace('Œ', 'OE')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


STOP = set('in et de memoria sancti sanctae ss s b bb virg virginis mariae beatae ep e c d m mm v vv p op o p abb conf martyrum martyris sociorum soc '
           'sfas cl classis pro ord iii ii iv i ap apostoli apostolorum ev evangelistae vid presb doct sfas secundo i'.split())


def tokens(t):
    t = fold(re.sub(r'\(.*?\)|\[|\]|\bin SFAS\b|\bin California\b', ' ', t))
    t = re.sub(r'\b(i{1,3}|iv|1)\.?\s*cl\..*$', '', t)
    return set(w[:5] for w in re.findall(r'[a-z]{3,}', t) if w not in STOP)


def clean(t):
    t = re.sub(r'^\[?\s*(Memoria|Mem\.)\s+', '', t).strip()
    t = re.sub(r'\s*\b(I{1,3}|IV|1)\.?\s*[cC]l\.?.*$', '', t).strip(' ,[]')
    t = re.sub(r'\s+in SFAS\]?$', '', t)
    return re.sub(r'\s+', ' ', t).strip(' ,')


def build():
    days = collections.defaultdict(list)          # MMDD -> [(year, how, title, cls, prov, refs)]
    for y in YEARS:
        d = json.load(open(os.path.join(HERE, 'years', '%d.json' % y)))
        for x in d['days']:
            md = x['date'][5:7] + x['date'][8:10]
            t = x['title']
            if t and not TEMPORAL.match(t.lstrip('[ ')) and not TEMPORAL.match(clean(t)):
                days[md].append((y, 'won', t, x['class'], x['provincial'] or ' in SFAS' in t, x['refs']))
            for m in x['memoriae']:
                if m.get('anniv') or TEMPORAL.match(m['title']) or TEMPORAL.match(clean(m['title'])): continue
                free = x['class'] in ('IV', '') or bool(re.search(r'Sabbato|Votiva|^\[?Missa', x['title']))   # a day that does not outrank a feast
                days[md].append((y, 'mem', m['title'], '', m.get('provincial') or 'SFAS' in m['title'], m['refs'], free))
            for a in x.get('also', []):
                if TEMPORAL.match(a['title']) or TEMPORAL.match(clean(a['title'])): continue
                c = re.search(r'\b(I{1,3}|IV)\s*cl', a['title'])
                days[md].append((y, 'also', a['title'], c.group(1) if c else '', False, a['refs']))
    kal = {}
    for md in sorted(days):
        groups = []
        for e in days[md]:
            tk = tokens(e[2])
            for g in groups:
                if tk and len(tk & g['tk']) / max(1, min(len(tk), len(g['tk']))) >= .5: g['e'].append(e); g['tk'] |= tk; break
            else: groups.append({'tk': set(tk), 'e': [e]})
        out = []
        for g in groups:
            titles = collections.Counter(clean(e[2]) for e in g['e'] if e[1] == 'won') or collections.Counter(clean(e[2]) for e in g['e'])
            cls = collections.Counter(e[3] for e in g['e'] if e[1] in ('won', 'also') and e[3])
            refs = collections.Counter(e[5] for e in g['e'] if e[5])
            out.append({'title': titles.most_common(1)[0][0], 'cls': cls.most_common(1)[0][0] if cls else '',
                        'clsVaries': dict(cls) if len(cls) > 1 else None,
                        'memFree': sorted(set(e[0] for e in g['e'] if e[1] == 'mem' and len(e) > 6 and e[6])),
                        'won': sorted(set(e[0] for e in g['e'] if e[1] == 'won')), 'mem': sorted(set(e[0] for e in g['e'] if e[1] == 'mem')),
                        'also': sorted(set(e[0] for e in g['e'] if e[1] == 'also')),
                        'prov': any(e[4] for e in g['e']), 'refs': refs.most_common(1)[0][0] if refs else '', 'allrefs': sorted(refs),
                        'names': sorted(set(clean(e[2]) for e in g['e']))})
        kal[md] = out
    # a feast printed on a later day in a year or two is the feast transferred (I class, Codex n. 89/96: St Thomas
    # 7->8 Mar, St Joseph 19->20 Mar, the Annunciation after Easter): keep it only on its own day
    flat = [(md, e) for md in sorted(kal) for e in kal[md]]
    for md, e in flat:
        if e['mem'] or len(e['won']) > 2: continue        # a transfer is a feast won on this day in a year or two, never a Memoria
        for md2, e2 in flat:
            if md2 < md and e2 is not e and tokens(e2['title']) == tokens(e['title']) and len(e2['won']) + len(e2['mem']) > len(e['won']):
                a, b = int(md2[:2]) * 31 + int(md2[2:]), int(md[:2]) * 31 + int(md[2:])
                if 0 < b - a <= 40: e['transferOf'] = md2
    # the present state of the Kalendarium is the latest Ordos': an entry no longer printed in 2025-2027 and seen in fewer
    # than three years is dropped (B. Hyacinth Cormier, 21 May, once in 2019; B. Pier Giorgio Frassati, moved after 2025);
    # a feast printed as a Memoria in the latest years is a Memoria (B. Zedislava, 3 Jan.; the Martyrs of Japan, 28 Sept.)
    for md, es in kal.items():
        for e in es:
            yrs = set(e['won']) | set(e['mem']) | set(e['also'])
            if not (yrs & {2025, 2026, 2027}) and len(yrs) < 3: e['transferOf'] = 'gone'
            if e['cls'] and e['won'] and len([y for y in e['memFree'] if y > max(e['won'])]) >= 2:
                e['clsWas'] = e['cls']; e['cls'] = ''
    # the same person on two days: the day of the latest Ordo (B. Pier Giorgio Frassati, 4 Jul. until 2025, then 28 Jun.)
    for md, e in flat:
        for md2, e2 in flat:
            if e2 is not e and md2 != md and len(tokens(e['title']) & tokens(e2['title'])) >= 3:
                ly = max(set(e['won']) | set(e['mem']) | {0}); ly2 = max(set(e2['won']) | set(e2['mem']) | {0})
                if ly2 > ly: e['transferOf'] = e.get('transferOf') or 'moved:' + md2
    for md in kal: kal[md] = [e for e in kal[md] if not e.get('transferOf')]
    return {k: v for k, v in kal.items() if v}


if __name__ == '__main__':
    kal = build()
    json.dump(kal, open(os.path.join(HERE, 'kal60.json'), 'w'), ensure_ascii=False, indent=1)
    n = sum(len(v) for v in kal.values())
    print('days', len(kal), 'entries', n, 'no class', sum(1 for v in kal.values() for e in v if not e['cls']),
          'class varies', sum(1 for v in kal.values() for e in v if e['clsVaries']))
