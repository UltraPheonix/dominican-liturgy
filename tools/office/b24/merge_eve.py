"""The evening of 24 Dec 2026: the I Vespers and Compline of Christmas put into the site's data of the Vigil.

    python3 tools/office/b24/proper24.py 2026-12-24v           # 1. the evening, built by the Christmas helper (dry only)
    python3 tools/office/b24/merge_eve.py                       # 2. this script
    python3 tools/office/b24/assemble24.py 2026-12-24 --data    # 3. the Vigil, Matins to None (advent24.build_vigil); its
                                                                #    keep() takes the Vespers and Compline from the data file

advent24.build_vigil builds 24 Dec from Matins to None only and keeps the Vespera and Completorium Hours that stand in
data/office/2026/12-24.json (advent24.keep). Those were still the former Hours (Divinum Officium 1962). This script puts in
their place the two Hours of tools/office/b24/dry/2026/12-24_vespers.json (proper24.vespers1_nat: the I Vespers of Christmas,
p. 255 ff.), so that step 3 keeps them. Run again after any change to the evening file; idempotent.

What it changes in the data file, and nothing else:
  - h['Vespera'] and h['Completorium']: the rows of the evening file, as they are;
  - b and k: the text ('b') and the citation ('k') of every block of those rows, from the evening file;
  - p['Vespera'] and p['Completorium'] (the priest's variants of the former rows, by row number) are dropped: they belong to
    the former rows; the Hours built from the 1924 book carry none (no 'p' in any b24a day); 'p' goes if left empty;
  - the b and k entries that only the former two Hours used are dropped (no row refers to them any more).
The title ('t', 'tv'), 'src' and the other six Hours are left as they are.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
YEARS = ('2026', '2027')          # the years whose evening file stands in dry/ (2027: 17 Dec 2026)
HOURS = ('Vespera', 'Completorium')


def ids(rows):
    """the block ids of a list of rows (a row: [Latin id, English id])"""
    return [i for r in rows if isinstance(r, list) for i in r if isinstance(i, str)]


def used(d):
    """every block id that a row of an Hour, or a priest's variant row, refers to"""
    out = set()
    for rows in d['h'].values(): out.update(ids(rows))
    for v in d.get('p', {}).values():
        if isinstance(v, dict):
            for r in v.get('i', {}).values(): out.update(ids([r]))
            if v.get('all'): out.update(ids(v['all']))
    return out


def main():
    for y in YEARS:
        if os.path.exists(os.path.join(HERE, 'dry', y, '12-24_vespers.json')): merge(os.path.join(REPO, 'data', 'office', y, '12-24.json'), os.path.join(HERE, 'dry', y, '12-24_vespers.json'))


def merge(DATA, EVE):
    d = json.load(open(DATA, encoding='utf-8'))
    e = json.load(open(EVE, encoding='utf-8'))
    if set(e['h']) != set(HOURS): raise SystemExit('merge_eve: the evening file has the Hours %s, not %s' % (sorted(e['h']), HOURS))
    for h in HOURS:
        if h not in d['h']: raise SystemExit('merge_eve: %s has no %s to replace' % (DATA, h))
    before = used(d)
    # SHARED (f1b, 16 Dec 2026): a block of the evening whose citation (k) changed since data/ was last built (e.g. a note added to
    # it) takes the new citation, and (17 Dec 2026) a block whose psalm moved in the psalter files ("§52.ec77c17bee", set after the
    # block's id) takes the new text, provided no other Hour of the day uses it
    others = set()
    for h, rows in d['h'].items():
        if h not in HOURS: others.update(ids(rows))
    for h in HOURS:
        d['h'][h] = e['h'][h]                       # the key keeps its place among the Hours
        for i in ids(e['h'][h]):
            for f in ('b', 'k'):
                if i not in e.get(f, {}): continue
                if i in d.get(f, {}) and d[f][i] != e[f][i] and i in others:
                    raise SystemExit('merge_eve: block %s differs between the two files (%s)' % (i, f))
                d.setdefault(f, {})[i] = e[f][i]
        if h in d.get('p', {}): del d['p'][h]
    if 'p' in d and not d['p']: del d['p']
    gone = before - used(d)                         # the blocks of the former evening that nothing refers to now
    for f in ('b', 'k'):
        for i in gone: d.get(f, {}).pop(i, None)
    # the same form as assemble24.write()
    json.dump(d, open(DATA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('merge_eve: %s: Vespera %d rows, Completorium %d rows from %s; %d former blocks dropped' % (
        os.path.relpath(DATA, REPO), len(d['h']['Vespera']), len(d['h']['Completorium']), os.path.relpath(EVE, REPO), len(gone)))


if __name__ == '__main__':
    main()
