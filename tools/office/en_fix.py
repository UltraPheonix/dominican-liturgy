#!/usr/bin/env python3
"""Corrections of the English, by the LATIN line: python3 tools/office/en_fix.py 1954|1909   (run at the end of after.sh)
The old Divinum Officium day files gave the English by position, so when the Latin was replaced by the Dominican text the English of another line stayed
beside it. tools/office/en_fix.json lists, for each such Latin line, the right English and its source:
  {"la": start of the Latin line (accents, case and the label ignored), "old": the wrong English (the whole text of the line, label ignored; "*" = whatever stands there;
   or a part of it when "part": true), "new": the right English, "src": Douay-Rheims chapter and verse / "file: ... " (an English already filed) / "AI" (own translation),
   "rite": optional "1954"|"1909"}
Beside the list, the script applies in every responsory cell the rule of the repeat: a response that repeats the words of the first one (before or after the asterisk) has
the SAME English words as the first one, cut where the Latin is cut (Brev. 1924, rubric of the responsories).  Flags, labels, numbers and markup stay as they are; a
second run changes nothing; it prints how many places it changed.   Past days that are not b24a are left alone."""
import glob, hashlib, math, json, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
PFX = re.compile(r'^((?:⟦[^⟧]*⟧)*(?:<r>[^<]*</r> ?)?)'); MARK = re.compile(r'⟦[^⟧]*⟧|⟨[^⟩]*⟩|</?[a-z]+>|\u2060')
def txt(l): return PFX.match(l).group(1), l[PFX.match(l).end():]
def core(s): return re.sub(r'\s+', ' ', MARK.sub(' ', s)).strip()
def nrm(s):
    s = unicodedata.normalize('NFD', core(s)); s = ''.join(c for c in s if not unicodedata.combining(c)).replace('æ', 'ae').replace('Æ', 'AE').replace('œ', 'oe')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', '', s.lower().replace('j', 'i'))).strip()
def lab(p): return re.sub(r'\s+', '', re.sub(r'<[^>]*>|⟦[^⟧]*⟧', '', p))
def split_star(t):
    m = re.search(r'\s\*\s', t); return (t[:m.start()], t[m.end():]) if m else None
def load_rules(rite):
    f = os.path.join(R, 'tools/office/en_fix.json'); rs = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []
    return [dict(x, k=nrm(x['la'])) for x in rs if 'la' in x and x.get('rite') in (None, rite)]
def fix_cell(L, E, rules):
    """L, E: lists of lines; returns the new English lines"""
    E = list(E)
    for i, (a, b) in enumerate(zip(L, E)):
        pa, ta = txt(a); pb, tb = txt(b); k = nrm(ta)
        for x in rules:
            if not k.startswith(x['k']): continue
            if x['old'] != '*' and not x.get('star_after') and not (x['old'] in tb if x.get('part') else core(tb) == core(x['old'])): continue
            if x.get('star_after'):   # the asterisk of the English where the Latin has it (Brev. 1924), the words untouched
                if ' * ' not in ta or x['star_after'] not in tb or not nrm(ta.split(' * ')[0]).endswith(nrm(x['before'])): continue
                u = tb.replace(' * ', ' ', 1); q = u.index(x['star_after']) + len(x['star_after']); nt = u[:q] + ' *' + u[q:]
                if nt != tb: E[i] = pb + nt
                break
            new = x['new'].replace('{*}', ' * ' if ' * ' in ta else ' ')
            nt = tb.replace(x['old'], new) if x.get('part') else new
            if nt != tb: E[i] = pb + nt; break
    # an ending said twice: "through the same. Through the same our Lord ..." / "Through Christ our Lord. Through Christ our Lord."
    E = [re.sub(r'(Through Christ our Lord\.) Through Christ our Lord\.', r'\1', re.sub(r'(?i:(through the same))\. Through the same', r'\1', e)) for e in E]
    # repeat of a response: the same English words as the first time, cut where the Latin is cut
    anchor = None
    for i, (a, b) in enumerate(zip(L, E)):
        pa, ta = txt(a); pb, tb = txt(b)
        if not lab(pa).startswith('℟'): continue
        sa, sb = split_star(ta), split_star(tb)
        if anchor is None:
            if sa and sb and abs(math.log((len(sb[0]) + 5) / (len(sb[1]) + 5)) - math.log((len(sa[0]) + 5) / (len(sa[1]) + 5))) < .7: anchor = (sa, sb, tb)
            continue
        (a1, a2), (b1, b2), full = anchor[0], anchor[1], anchor[2]; k = nrm(ta)
        want = full if sa and nrm(ta) == nrm(anchor[0][0] + ' * ' + anchor[0][1]) else b2 if k == nrm(a2) else b1 if k == nrm(a1) else None
        if want is not None and want.count(' * ') == ta.count(' * ') and want.strip():
            if ta[:1].isupper() and want[:1].islower(): want = want[:1].upper() + want[1:]
            if want != tb: E[i] = pb + want
    return E
def psalter(rite):
    """verses of the psalter that stand without English though it is filed elsewhere: {"psalter": "61", "old": ..., "new": ..., "src": ...}"""
    f = os.path.join(R, 'tools/office/en_fix.json'); rs = [x for x in json.load(open(f, encoding='utf-8')) if 'psalter' in x and x.get('rite') in (None, rite)] if os.path.exists(f) else []; n = 0
    for x in rs:
        p = os.path.join(R, 'data/office' + ('1909' if rite == '1909' else ''), 'psalter', x['psalter'] + '.json'); d = json.load(open(p, encoding='utf-8')); ch = False
        for k, v in d.items():
            if isinstance(v, str) and x['old'] in v: d[k] = v.replace(x['old'], x['new']); ch = True; n += 1
        if ch: json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('en_fix psalter %s: %d verses filled' % (rite, n))
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = R + '/data/office' + ('1909' if rite == '1909' else ''); cp = base + '/common.json'; rules = load_rules(rite)
    C = json.load(open(cp, encoding='utf-8')) if rite == '1909' else {}; new = dict(C); files = sorted(glob.glob(base + '/20??/*.json')); n = 0; by = {}
    for f in files:
        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = False
        if rite == '1954' and not d.get('fin'): continue
        for h, rows in d['h'].items():
            for r in rows:
                if len(r) < 2 or not r[0] or not r[1]: continue
                la = B.get(r[0]) or C.get(r[0], ''); en = B.get(r[1]) or C.get(r[1], '')
                if not la or not en or la.startswith('§') or en.startswith('§'): continue
                L, E = la.split('\n'), en.split('\n')
                if len(L) != len(E): continue
                F = fix_cell(L, E, rules)
                if F == E: continue
                t = '\n'.join(F); j = hid('en' + t); (new if rite == '1909' else B)[j] = t; r[1] = j; ch = True; n += 1
                for a, b in zip(E, F):
                    if a != b: by[core(a)[:40]] = by.get(core(a)[:40], 0) + 1
        if ch:
            if rite == '1954': use = {x for rows in d['h'].values() for r in rows for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}; d['k'] = {k: v for k, v in d.get('k', {}).items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909' and n:
        use = {'_fin'}
        for f in files:
            for rows in json.load(open(f, encoding='utf-8'))['h'].values(): use |= {x for r in rows for x in r if x}
        json.dump({k: v for k, v in new.items() if k in use}, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('en_fix %s: %d cells changed' % (rite, n)); psalter(rite)
    if '-v' in sys.argv:
        for k, v in sorted(by.items(), key=lambda x: -x[1])[:40]: print(' ', v, k)
if __name__ == '__main__': main()
