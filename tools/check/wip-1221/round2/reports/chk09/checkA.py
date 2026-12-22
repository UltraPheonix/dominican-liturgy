#!/usr/bin/env python3
"""Test A: every piece of the site must stand on a page of its own feast, of the feast's Common, of the week's Season, or of the Psalter.   python3 checkA.py BASE [FROM TO]"""
import sys, collections, re, json; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from cal09 import *; from place09 import *; from season09 import info, sunday
NM = {}
for new in (False, True):
    for k, v in load(new).items():
        for t, r in v: NM[key(t)] = ('F' + k, t)
MOV = [(r'monteolig|orationisdnic|oratiodnic', 'Olivet', 'Orat'), ('commem.*passionis|passionisdn', 'Passio', 'Pass'), ('translatioscatharinaesen|translationescath', 'TrCath', 'Virg'), ('lancea', 'Lancea', ''), ('sindonis', 'Sindon', ''), ('quinqueuuln|uulnerum', 'Vulnera', ''),
       ('sanguinis', 'Sanguis', ''), ('compassio', 'Compassio', 'B. Maríæ Virg'), ('patrociniumsioseph|patrociniisioseph', 'PatrJos', 'Conf'), ('cordisiesu', 'Cor', ''), ('purissimicordis', 'CorBMV', 'B. Maríæ Virg'), ('inuentiod', 'Inventio', ''), ('rosarii', 'F10-01', 'B. Maríæ Virg'),
       ('nominisbmariae|nominismariae|nominisbeatae', 'F09-09', 'B. Maríæ Virg'), ('ioachim', 'F08-20', 'Conf'), ('patrociniumbmariae|patrociniibmariae|patrociniibeatae', 'F11-08', 'B. Maríæ Virg'), ('nominisiesu', 'F01-15', '')]
BASE = {'octavam?andreae': 'F11-30'}
XT = {'inoctauasstephani': (['F12-26'], 'S. Stephani Mart.'), 'inoctauasioannis': (['F12-27'], 'S. Joannis Apostoli et Evangelistæ'), 'inoctauassinnocentium': (['F12-28'], 'SS. Innocentium MM.'), 'inoctauaepiphaniae': (['F01-13'], '')}
def feast(t):
    if key(re.sub('~.*', '', t)) in XT: return XT[key(re.sub('~.*', '', t))]
    """(zones, title) of a feast named in a title or in the heading of a Memoria"""
    t = re.sub(r'\(translatum\)|~.*', '', t).strip()
    t1 = re.sub(r"^(Dies infra Octavam|In Octava|Octava|de Octava|infra Octavam)\s*", '', t)
    k = key(t1)
    if re.match(r'(Dies infra|In |de )?\s*Octav', t):
        for x, (z, tt) in NM.items():
            if not tt.startswith('Octava') and x.startswith(k[:14]) or (len(k) > 9 and k[:12] in x and not tt.startswith('Octava')): return ([z] + [z2 for z2, t2 in NM.values() if t2.startswith('Octava') and key(re.sub('Octava ', '', t2))[:10] == x[:10]]), tt
    if key(t) in NM and not re.match('Oct', t): return [NM[key(t)][0]], NM[key(t)][1]
    if k in NM: return [NM[k][0]], NM[k][1]
    for rx, z, c in MOV:
        if re.search(rx, k): return [z], c
    # by the names in it
    w = [x for x in re.findall(r'[a-z]+', na(t1).lower()) if len(x) > 3 and x not in ('conf', 'virg', 'mart', 'episc', 'papae', 'octava', 'octavam', 'memoria', 'memoriam', 'sociorum', 'solemnis', 'confessoris', 'martyris', 'virginis', 'laudibus', 'vesperas', 'vesperis')]
    best = (0, None)
    for q, (z, tt) in NM.items():
        if tt.startswith('Octava') : continue
        n = na(tt).lower(); s = sum(1 for x in w if x[:6] in n)
        if w and s / len(w) > best[0]: best = (s / len(w), (z, tt))
    if best[0] >= .6: return [best[1][0]], best[1][1]
    return [], ''
def commons(t, tp=False):
    u = na(t); o = []
    if tp: o += ['TEMPORE PASCHALI', 'TEMP PASCH']                                     # the Paschal Commons send to one another
    if re.search(r'Apostol|Apost\b|Evangel|Ap\.', u): o += ['APOSTO', 'EVANGELIST']
    if re.search(r'\bMM\b|Martyrum', u) or re.search(r'Innocent.*MM', u): o += ['PLURIMORUM']
    if re.search(r'Mart\b|Mart\.|Martyris|Protomart|Stephani|Decoll', u) and not re.search('MM|Virg', u): o += ['UNIUS MARTYRIS']
    if re.search(r'Conf|Abbat|Doct|Cathedra|Papae|Regis|Reg\b|Ambros|Augustini|Dominici|Fundat|Ep\b|Joachim|Thomae Aq|Stigm.*Francisci|Joseph|Vincentii|Raymund|Hyacinthi|Ludovici|Antonini|Pii|Francisci|Martini', u) and not re.search(r'Mart\b|MM', u): o += ['CONFESSORIS', 'ABBATIS', 'DOCTORIS']
    if re.search(r'Virg|Vid|VV\b|Catharin|Annae|Joannae|Matris|Magdalen|Francisc|Stigm.*Cath|Sabinae|Christinae|Felicitat|Elisab|Agnetis|Rosae', u) and 'B. Mariae Virg' not in u: o += ['VIRGINIS', 'SANCTAE MART', 'NEC VIRG']
    if re.search(r'B\. Mariae|S\. Mariae|Domus Laur|Conceptio imm|Beatae Mariae|B\. M\.|Nives', u): o += ['MARIAE V', 'FESTIS']
    if 'Dedicat' in u: o += ['DEDICATIONE', 'ANNIVERSARIO']
    if re.search('Commemoratio Sanctorum|Omnium Sanct', u): o += ['PLURIMORUM', 'CONFESSORIS']
    if re.search('Dominici', u): o += ['DOMINICI']
    if re.search('Vincentii Ferr|Vincentii O', u): o += ['VINCENTII']
    if re.search('Thomae Aq', u): o += ['THOMAE AQ']
    return o
def TP(d): e = easter(d.year); return e <= d < e + T(56)
def ok(P, zs, cs, heads_rx=None):
    for p in P:
        for z in ZN.get(p, ()):
            if z in zs or z == 'Psalt': return True
            if z.startswith('C:') and any(c in z for c in cs): return True
            if heads_rx and z.startswith('T:') and re.search(heads_rx, z[2:].replace('Ae', 'AE')): return True
    return False
def zone_names(P): 
    c = collections.Counter(z for p in P for z in ZN.get(p, ('?',)) if z != 'T'); return ', '.join(z for z, n in c.most_common(4))
def run(base, a, b):
    L = loader(base); prev = {}; bad = collections.defaultdict(list); N = collections.Counter(); T0 = {}
    for d in days(a, b): T0[d] = L(d)[0]
    import datetime
    for d in days(a, b):
        t, h = L(d); dd = datetime.date.fromisoformat(d); nx = str(dd + datetime.timedelta(1)); rx, nm = info(dd)
        rx1, nm1 = info(dd + datetime.timedelta(1))
        for H, rows in h.items():
            ts = list(t) + (T0.get(nx, []) if H in ('Vespera', 'Completorium') else [])
            zs, cs = [], []
            for x in ts: z, tt = feast(x); zs += z; cs += commons(tt, TP(dd)) + commons(x)
            r = rx + ('|' + rx1 if H in ('Vespera', 'Completorium') else '')
            if H == 'Prima': cs = cs + ['UNIUS', 'PLURIM', 'APOST', 'x']                 # Pretiosa
            for place, kind, x in pieces(rows):
                if kind in ('ben', 'GAP', 'brev'): continue
                k = key(x)
                if kind == 'V' and len(k) < 14: continue
                P = where(k); N[kind] += 1
                if P is None: continue
                z2, c2, r2 = zs, cs, r
                if kind == 'R' and len(k) < 34: continue
                if place:
                    if re.search(r'Domini(c|æ)|[Ff]eri|Advent|Quadrag|Octava Nat|Nativ.*D|Ascens|Trinit|Corporis Chr|Epiph|Cruce|Pentec|Rogat', place) and not re.search('Domínici|Dominici', place): z2, c2, r2 = zs, ['CORPORIS', 'MARIAE V'], r + '|ALBIS|FERIAL|OCTAVAM TRIN|EPIPH|NATIV|ASCENS|TRINIT|CORPORIS|ROGAT'
                    elif re.search(r'B(\.|eata|eátæ|eáta) (M|V)|Mariæ V|Maríæ V|M\. V', place) and not feast(re.sub(r'^.*?(de|Memoria)\s+', '', place))[0]: z2, c2 = zs, ['MARIAE', 'FESTIS']
                    else:
                        n = re.sub(r'^(Ad )?(Memori(a|am))\s*(de)?\s*', '', place); z, tt = feast(n); z2, c2 = z + zs, commons(tt, TP(dd)) + commons(n)
                        if re.search('Domínici|Dominici', n): c2 = c2 + ['DOMINICI']
                        if 'Thom' in n: c2 = c2 + ['THOMAE AQ']
                        if 'Vinc' in n: c2 = c2 + ['VINCENTII']
                        if 'Sacram' in n: c2 = c2 + ['CORPORIS']
                if not P: bad['NOT IN THE BOOK', kind, x[:70]].append((d, H, place)); continue
                if not ok(P, z2, c2, r2): bad[zone_names(P), kind, x[:70]].append((d, H, place, t[0][:40] if t else ''))
    return bad, N
if __name__ == '__main__':
    base = sys.argv[1]; a, b = (sys.argv[2:4] + ['2026-12-22', '2027-12-31'])[:2] if len(sys.argv) > 3 else ('2026-12-22', '2027-12-31')
    bad, N = run(base, a, b); json.dump([[list(k), v] for k, v in bad.items()], open('/tmp/chk09/A_%s.json' % re.sub(r'\W', '', base)[-6:], 'w'), ensure_ascii=False)
    print(sum(N.values()), dict(N)); print('flagged pieces', len(bad), 'places', sum(map(len, bad.values())))
