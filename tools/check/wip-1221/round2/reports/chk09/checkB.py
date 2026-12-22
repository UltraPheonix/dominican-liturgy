#!/usr/bin/env python3
"""Test B: every piece printed on a feast's own pages must stand in its own Hour on the day of the feast (book -> site).   python3 checkB.py BASE"""
import sys, re, json, collections, datetime; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import key, na; from checkA import feast
HR = [(r'^(IN |AD )?(I|J|PRIMAS|PRIMIS|UTRASQUE|UTRISQUE)?[. ]*(ET IJ[. ]*)?VESPER', 'V1'), (r'^(IN |AD )?(II|IJ|SECUNDAS|SECUNDIS)[. ]*VESPER', 'V2'), (r'COMPLETOR', 'C'), (r'MATUTIN', 'M'), (r'NOCTURN', 'M'), (r'^AD LAUDES|^LAUDES|^IN LAUDIBUS', 'L'), (r'^AD PRIMAM', 'P'), (r'^AD TERTIAM', 'T'), (r'^AD SEXTAM', 'S'), (r'^AD NONAM', 'N'),
      (r'OCTAVA|PER HEBD|^INFRA|TEMPORE|^SI ', 'O')]
RUB = re.compile(r'\bpag\b|dica(n)?tur|ut in|\bfiat\b|fiunt|omitt|Memoria[m ]|evenerit|legantur|sumantur|servat|celebr\w+ fuerit|ut supra|cum ceteris|cum reliquis|\bMissa\b|Rubric|contigerit|repetatur', re.I)
MOV = [(1, 667, 678, 'Olivet'), (1, 678, 692, 'Passio'), (1, 692, 700, 'TrCath'), (1, 700, 711, 'Lancea'), (1, 711, 723, 'Sindon'), (1, 723, 734, 'Vulnera'), (1, 734, 748, 'Sanguis'), (1, 748, 763, 'Compassio'), (2, 457, 470, 'Cor'), (2, 470, 477, 'CorBMV'), (1, 356, 367, 'Inventio'), (2, 906, 922, 'F10-01')]
def segs(only=None):
    out = []
    for v, a, b, zz in [(1, 771, 1311, None), (2, 478, 1116, None), (1, 1563, 1577, None)] + MOV:
        cur = zz; hour = 'V1' if zz else None
        for n, L in pages(v, a, b):
            for x in L:
                if x.get('category') in ('Page-header', 'Page-footer', 'Picture', 'Caption'): continue
                raw = re.sub(r'-\n', '', x.get('text') or '').replace('\n', ' '); t = na(raw).strip(); u = re.sub(r'^[#\s*]+', '', t)
                m = re.match(r'(?:EADEM )?DIE ([IVXLCJivxlcj]+)\.?(?: VEL [IVX]+\.)?(?: \(ANNO[^)]*\))? *([A-Z]{3,10})', u)
                if not zz and m and (MO.get(m.group(2)[:4]) or m.group(2)[:2] == 'MA'):
                    if not (cur and 'OCTAV' in u): pass
                    cur = 'F%02d-%02d' % (MO.get(m.group(2)[:4], 5), rom(m.group(1))); hour = 'V1'
                    if re.search('OCTAVA', u[:60]): hour = 'O'
                    continue
                if cur is None: continue
                if (x.get('category') in ('Section-header', 'Title') or u.isupper()) and len(u) < 90:
                    U = u.upper()
                    for rx, h in HR:
                        if re.search(rx, U): hour = h; break
                    continue
                out.append((cur, hour, v, n, raw, t))
    return out
SP = re.compile(r'(?:Ad (?:Magnificat|Benedictus)[^.]{0,60}?|super psalmos\.? ?)?\bA[ñn]a\.? ?|(?<![A-Za-z])[VR]\. (?:[ivxj]+\. )?|^\d\. |Capitulum\.? ?|Oratio\.? ?|Hymnus\.? ?|Invit(?:atorium)?\.? ?')
def bits(raw, t):
    """the pieces inside one block"""
    if len(t) > 700 and not re.search(r'A[ñn]a\.', raw): return [raw]
    p = [q.strip() for q in SP.split(raw)]; return [q for q in p if len(key(q)) >= 22]
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); S = collections.defaultdict(list)
    for s in segs(): S[s[0]].append(s)
    day = {}; T = {}
    HN = {'M': 'Matutinum', 'L': 'Laudes', 'P': 'Prima', 'T': 'Tertia', 'S': 'Sexta', 'N': 'Nona', 'V2': 'Vespera', 'C': 'Completorium'}
    prev = str(datetime.date.fromisoformat(a) - datetime.timedelta(1)); PR = L(prev)
    res = []; cnt = collections.Counter()
    for d in days(a, b):
        t, h = L(d); pv, PR0 = PR, PR; PR = (t, h); ti = t[0] if t else ''
        if re.match('Dies infra|Fer|Dom|Octava|In |Sabb', ti): continue
        zs, tt = feast(ti)
        for z in zs:
            K = {H: ''.join(key(re.sub(r'⟦\w+⟧<n>.*|^<n>.*', '', p, flags=re.M)) for p in rows) for H, rows in h.items()}; Kp = ''.join(key(p) for p in PR0[1]['Vespera']); full = ''.join(K.values())
            for cur, hour, v, n, raw, tx in S.get(z, ()):
                if hour in (None, 'O'): continue
                for q in bits(raw, tx):
                    if RUB.search(na(q)) or (q.count('*') and not re.search(r'(^|[. ])[VR]\. |Aña|Ana', raw)) or raw.count(' * ') > 2: continue      # rubrics; psalms
                    k = key(q); w = [k[i:i + 18] for i in (0, 4, 9)] + [k[len(k) // 2:len(k) // 2 + 18]]
                    where = Kp if hour == 'V1' else K.get(HN[hour], '')
                    if any(x and x in where for x in w): cnt['ok'] += 1; continue
                    o = [H for H in K if any(x in K[H] for x in w)] + (['V of the eve'] if any(x in Kp for x in w) else [])
                    cnt['other hour' if o else 'absent'] += 1; res.append((d, ti[:40], hour, v, n, q[:70], o))
    return res, cnt
if __name__ == '__main__':
    res, cnt = run(sys.argv[1]); print(cnt); json.dump(res, open('/tmp/chk09/B_%s.json' % re.sub(r'\W', '', sys.argv[1])[-6:], 'w'), ensure_ascii=False)
