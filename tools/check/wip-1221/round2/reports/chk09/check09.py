#!/usr/bin/env python3
"""check09.py: the independent checker of the 1909 Office (Breviary O.P. 1909, 2 vols). Written from the books, without reading tools/b09/build.py. chk09, 22 Dec 2026.

    python3 check09.py BASE                        every test on the days in BASE (folder with YYYY/MM-DD.json and common.json); a summary, the faults in OUT
    python3 check09.py BASE --ref REF              the same, and which faults are GONE and which are NEW against REF (the state before a correction): use this after each correction
    options:  --new        the Memoriae by the calendar with the "Mutanda" (after the four feasts are moved)         --only NAME,NAME

The tests, each in its own file here, with the rule it rests on (v1 / v2 = volume, pdf page):
  CAL   cal09.py, cal09.tsv     which Office on which day: Calendarium v2 pdf 23-35; Festa mobilia v2 pdf 22; Mutanda v1 1560 / v2 1368; § III n. 3-5; § XIV n. 5-6; § XXI n. 7; § XXII n. 2, 9; § XXIII; § XXIV n. 2-17 (v1 pdf 42-58). Validated on the Ordo of 1913.
  VESP  vesp09.py               whose Vespers: § XXV n. 2-15; § XIII n. 5; § XIV n. 1; § XV n. 1; § XXII n. 10
  MEM   mem09.py                which Memoriae at Lauds and Vespers, none twice, order at Lauds: § XII, § XIII n. 7-8, § XIX n. 2, § XX, § XXI n. 6-8, § XXII n. 3, 6, § XXIII n. 1, § XXXII n. 1-9, § XXXIII n. 1-3
  GEN   checkG.py               Preces § XXXIX (v1 pdf 70-71), § XIII n. 1, § XIV n. 4, § XV n. 1, § XXI n. 3, § XXII n. 2; Te Deum § XIII n. 4, § XIV n. 2, § XXI n. 2, § XXII n. 2; Quicumque § XV n. 2, § XVI n. 2, v1 pdf 115;
                                number of lessons § I n. 3, § X n. 2; double Alleluia of the short responsories § XVI n. 2, § XX, § XXII n. 2, v1 pdf 300, Completorium 1911 pp. 7-8, 40
  COUNT checkC.py               psalms, antiphons, versicles, lessons, responsories in each Nocturn: § X n. 2, § XIV n. 2-3, § XXI n. 2, 5
  PLACE checkA.py               every piece stands on a page of its feast, its Common, the week's Season or the Psalter: § X n. 1, 4-8; § I n. 2; § IV; season09.py has the weeks
  HOUR  checkH.py               ... and is printed there under the Hour in which it is said
  NOCT  checkN.py               the antiphons printed for the three Nocturns of a feast are the ones said: § X n. 1 "ex propriis festivitatum locis ..., vel si ibi non habentur, ex Communi"
  PSALM checkP.py               the psalms printed on a feast's own pages are said in that Hour
  RESP  checkR.py               the printed number of each responsory is its number on the site: § X n. 1, § VII
  CUES  checkV2.py              "Capitulum X., Hymnus Y. et V. Z. ut in j. Vesperis": the cues of the feast's own page at Lauds, the Hours and second Vespers
  SCRIP scrip09.py              the Scripture of the day in the first Nocturn (week, feria, page): § IV, § X n. 5-6; scripture_2027.txt is the table
A fault is a place to look at, not yet an error: the machine text misreads letters. The page image decides."""
import sys, os, json, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, '/tmp/chk09']
def tests(base, new):
    if new and '--old' in sys.argv: sys.argv.remove('--old')
    if not new and '--old' not in sys.argv: sys.argv.append('--old')
    def cal():
        import cmpcal
        from load import loader, days
        import datetime
        from cal09 import Year; from place09 import key, na
        S = {datetime.date(2027, 4, 27), datetime.date(2027, 7, 1), datetime.date(2027, 7, 20), datetime.date(2027, 8, 3)} if new else set()
        Y = Year(2027, new=new, seats17=S); L = loader(base); out = []; ok = 0
        for d in days('2027-01-14', '2027-12-23'):
            dd = datetime.date.fromisoformat(d); o = Y.off.get(dd); t = (L(d)[0] or ['-'])[0]; a = re.sub(r'\(translatum\)|~.*', '', t).strip()
            if o is None:
                if re.search(r'Duplex|Simplex', t) and not re.match(r'(In )?Oct|Dom|Fer|Dies|In ', t): out.append('%s site %s | book: no feast' % (d, a[:44]))
                else: ok += 1
            else:
                W = [w for w in re.findall(r'[a-z]+', na(o.t).lower()) if len(w) > 5]
                if key(a)[:12] != key(o.t)[:12] and sum(w[:6] in na(a).lower() for w in W) < max(1, len(W) * .5): out.append('%s site %s | book %s' % (d, a[:44], o.t[:44]))
                else: ok += 1
        return out, ok
    def J(r): return [' '.join(str(x) for x in o) for o in r]
    def place():
        import checkA; b, N = checkA.run(base, '2026-12-22', '2027-12-31')
        return ['%s %s %s | %s | %s' % (x[0], x[1], x[2] if len(x) > 2 else '', k[1] + ' ' + k[2][:50], k[0][:50]) for k, v in b.items() for x in v if 'Jube' not in k[2]], sum(N.values())
    def hour(): 
        import checkH; b, n = checkH.run(base); return ['%s %s' % (k[1], ' '.join(map(str, y[:3]))) for k, v in b.items() for y in v if y[1] != 'V'], n
    def resp():
        import checkR; b, ok, u = checkR.run(base); return ['%s %s %s' % (k[1], k[0], y) for k, v in b.items() for y in v], ok
    def two(m, *a):
        r = importlib.import_module(m).run(base, *a); return J(r[0]), (sum(v for k, v in r[1].items() if k != 'differs') if hasattr(r[1], 'values') else r[1])
    def count():
        import checkC; G = checkC.run(base); rare = [(s, v) for s, v in G.items() if len(v) <= 1]; return ['%s %s' % (v, ' '.join(s)) for s, v in rare], sum(map(len, G.values()))
    def scrip():
        import scrip09, datetime; from load import loader, days; from place09 import key
        O = scrip09.table(); inv = {}
        for k, v in O.items():
            for i, (t, vv, n) in enumerate(v[:3]): inv[key(t)[2:24]] = (k, i, n)
        L = loader(base); out = []; ok = 0
        for d in days('2027-01-14', '2027-12-23'):
            t, h = L(d); e = scrip09.when(datetime.date.fromisoformat(d))
            p = next((p for p in h['Matutinum'] if re.match(r'<h>Lectio (j|i)<', p)), None)
            if not p or not e: continue
            x = key(''.join(re.sub(r'<[^>]*>', '', l) for l in p.split('\n')[1:] if l.strip() and not re.match(r'(⟦\w+⟧)?<', l))); g = inv.get(x[2:24])
            if g and g[0] != e: out.append('%s %s read %s due %s' % (d, t[0][:40], g, e))
            elif g: ok += 1
        return out, ok
    return dict(CAL=cal, VESP=lambda: two('vesp09'), MEM=lambda: two('mem09', '2026-12-22', '2027-12-23'), GEN=lambda: two('checkG'), COUNT=count, PLACE=place, HOUR=hour, NOCT=lambda: two('checkN', '2026-12-22'), PSALM=lambda: two('checkP', '2026-12-22'), RESP=resp, CUES=lambda: two('checkV2'), SCRIP=scrip)
def main():
    A = sys.argv[1:]; base = A[0]; ref = A[A.index('--ref') + 1] if '--ref' in A else None; only = A[A.index('--only') + 1].split(',') if '--only' in A else None; new = '--new' in A
    R = {}
    for b in [base] + ([ref] if ref else []):
        R[b] = {}
        for n, f in tests(b, new).items():
            if only and n not in only: continue
            try: R[b][n] = f()
            except Exception as e: R[b][n] = (['TEST FAILED %r' % e], 0)
    out = '/tmp/chk09/check09_%s.txt' % re.sub(r'\W+', '_', base)[-30:]
    with open(out, 'w') as fo:
        for n, (f, ok) in R[base].items():
            line = '%-6s right %6s   places to look at %4d' % (n, ok, len(f))
            if ref:
                g = set(R[ref][n][0]); line += '   gone %4d   NEW %4d' % (len(g - set(f)), len(set(f) - g))
            print(line); fo.write('## ' + line + '\n')
            for x in f: fo.write(('NEW ' if ref and x not in set(R[ref][n][0]) else '    ') + x[:300] + '\n')
            if ref:
                for x in sorted(set(R[ref][n][0]) - set(f)): fo.write('GONE ' + x[:300] + '\n')
    print('->', out)
if __name__ == '__main__': main()
