#!/usr/bin/env python3
"""1954: the double Allelúia of Compline's R. In manus tuas through the year: python3 tools/office/allel24.py (after finish24.py, before
posture.py; run by after.sh 1954; a second run changes nothing). Only the books of 1924-1944 are used.
The rule (General rubrics of the Breviarium S.O.P. 1924):
  § XIX n. 2 (p. [27], pdf 47), a Totum Duplex: "Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici Alleluia, præterquam a
      Septuagesima usque ad Pascha."
  § XX n. 1 (p. [27], pdf 47), a Totum Duplex of the I and II class: "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha."
  § XXVI n. 2 (pdf 50), the solemn octaves: "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia; quod etiam servetur in Festis Duplicibus,
      et in Octavis aut Festis Simplicibus, infra Octavas Solemnes occurrentibus"; § XXVII (pdf 51), the most solemn ones: "omnia fiant, sicut de Octavis Solemnibus"
  not on the Sundays in them: "¶ R. de Communi Sanctorum ad Horas cum duplici Allelúia dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra
      Septuagesimam et extra Dominicas" (p. 38*, pdf 1938); § XXVI n. 4 (a Sunday's Office in an Advent octave)
  but on two Sundays with it (25 Dec 2026), whose own RR. of the Hours are those of the feast, with the double Allelúia: within Corpus Christi, "Psalmi, Antiphonæ, Capitula, R. et V. et Oratio
      ut in Festo" (p. 738, pdf 818) and of Compline "Eodem modo dicatur Completorium per totam Octavam, etiam in Festis Sanctorum" (p. 717, pdf 797; Ordo 1944, 11 Jun. "Compl. oct."); within
      the Sacred Heart, Ordo 1944, 18 Jun. "Omnia ut in festo SS. Cordis Jesu ... Ad Horas omnia ut in festo", and no "sine Allel." as on the other Sundays
That In manus tuas is one of them: Antiphonarium S.O.P. 1933, p. 88 (pdf 92): "cantetur a Fratre qui scriptus est ad Responsoria Horarum ... Responsorium In manus tuas,
addito vel omisso Allelúia, juxta Rubricas"; both forms p. 89 (pdf 93); the words also Brev. 1924, p. 54 (pdf 132).
Compline is of the Office to which the Vespers of that evening belong. So the Ordo of 1944: 1 Nov. "R. In manus. cum Allel."; 2 Nov. "cum Allel. per tot. oct.";
"sine Allel." on the evenings of the Sunday, 19 and 20 Aug., 7 Oct., 4 and 25 Nov., 9 and 10 Dec.; in the octave of 8 Dec. "Per totam oct. ... (except. Officio Dom.) RR. Hor. cum dupl. Alleluja".
The words "Utrumque Completorium de Dominica" on a feast's own page do not take the Allelúia away: All Saints has them (p. 1732, pdf 1808), and the Ordo of 1944 there "Compl. Dom.; R.
In manus, cum Allel." So the I Compline of the Trinity (p. 703, pdf 783), on the evening of the Saturday when "Nona dicta, explicit Tempus Paschale" (Ordo 1944, 3 Jun.).
Left alone: 24 Dec. - 13 Jan. and Paschaltide (their own pages give the form), Septuagesima to Easter, and the days still on another text."""
import datetime, glob, hashlib, json, os, re, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
LA = ('<h>Responsorium breve</h>\n<r>℟.</r> In manus tuas Dómine comméndo spíritum meum, * Allelúia, Allelúia.\n<r>℟.</r> In manus tuas Dómine comméndo spíritum meum, * Allelúia, Allelúia.\n'
      '<r>℣.</r> Redemísti me Dómine, Deus veritátis.\n<r>℟.</r> Allelúia, Allelúia.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.\n<r>℟.</r> In manus tuas Dómine comméndo spíritum meum, * Allelúia, Allelúia.')
EN = ('<h>Short Responsory</h>\n<r>℟.</r> Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.\n<r>℟.</r> Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.\n'
      '<r>℣.</r> Thou hast redeemed me, O Lord, the God of truth.\n<r>℟.</r> Alleluia, Alleluia.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.\n<r>℟.</r> Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.')
FORM = 'Brev. S.O.P. 1924, p. 54 (pdf 132); Antiphonarium S.O.P. 1933, p. 89, pdf 93: "Idem Responsorium cum Allelúia", read on the page images; '
OLDFORM = 'Brev. S.O.P. 1924, p. 54 (pdf 132), and Antiphonarium S.O.P. 1933, p. 89 (pdf 93), "Idem Responsorium cum Allelúia", read on the page images; '          # read as p. 89 of the Breviary (PAGE-CITE, gate of 22 Dec 2026)
WHY = {'td': 'a Totum Duplex: "Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha" (Rubr. gen. § XIX n. 2 and § XX n. 1, p. [27], pdf 47)',
       'oct': 'within a solemn octave: "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia; quod etiam servetur in Festis Duplicibus, et in Octavis aut Festis Simplicibus, infra Octavas Solemnes occurrentibus" (Rubr. gen. § XXVI n. 2, pdf 50)',
       'CorpusChristi': 'the Sunday within the octave of Corpus Christi: "Eodem modo dicatur Completorium per totam Octavam, etiam in Festis Sanctorum" (p. 717, pdf 797); "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia" (Rubr. gen. § XXVI n. 2, pdf 50)',
       'SCJ': 'the Sunday within the octave of the Sacred Heart: "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia" (Rubr. gen. § XXVI n. 2, pdf 50); Ordo S.O.P. 1944, 18 Jun.: "Omnia ut in festo SS. Cordis Jesu"'}
AP = '; In manus tuas "addito vel omisso Allelúia, juxta Rubricas" (Antiphonarium S.O.P. 1933, p. 88, pdf 92)'
OPEN = set()          # 25 May 2027, the eve of S. Philip Neri, a Duplex within the solemn octave of the Trinity, is settled by § XXVI n. 2 itself: "quod etiam servetur in Festis Duplicibus ... infra Octavas Solemnes occurrentibus" (gate54, 22 Dec 2026). 
OWN = {}
def own_sundays(D):
    """the Sundays within the octaves of Corpus Christi and of the Sacred Heart: 'cc' | 'scj' by date"""
    for x, o in D.items():
        if o['cls'] == 'SUN' and o['inSolemnOctave']:
            y = (datetime.date.fromisoformat(x) + datetime.timedelta(1)).isoformat(); q = [m for m in o['vesperae'].get('memoriae', []) if m.get('kind') == 'sequentis' and m.get('key') in ('CorpusChristi', 'SCJ')]
            if q: OWN[x] = q[0]['key']
def rule(o):
    """'td' | 'oct' | None for the Office o (a day of tools/office/orank_dump.js)"""
    if o['date'] in OWN: return OWN[o['date']]
    if o['season'] in ('sept', 'quad', 'pass', 'pasch') or o['cls'] in ('SUN', 'SUN1', 'SUN2'): return None
    if o['cls'] in ('TD', 'TD1', 'TD2'): return 'td'
    if o['inSolemnOctave'] or o['cls'] in ('INOCT', 'OCTD') and o['grade'] in ('solemnis', 'solemnissima'): return 'oct'
def days(years):
    out = {}
    for y in years:
        r = subprocess.run(['node', os.path.join(R, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True, cwd=R); out.update({d['date']: d for d in json.loads(r.stdout)})
    return out
def main():
    files = sorted(glob.glob(R + '/data/office/20??/*.json')); ys = sorted({int(f[-15:-11]) for f in files}); D = days(ys + [ys[-1] + 1]); own_sundays(D); n = []
    for f in files:
        x = f[-15:-5].replace('/', '-')
        if OLDFORM in open(f, encoding='utf-8').read().replace('\\"', '"'):
            d = json.load(open(f, encoding='utf-8')); d['k'] = {i: v.replace(OLDFORM, FORM) if isinstance(v, str) else v for i, v in d['k'].items()}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        if '12-24' <= x[5:] or x[5:] <= '01-13' or x not in D: continue
        o = D[x]; nx = (datetime.date.fromisoformat(x) + datetime.timedelta(1)).isoformat(); ev = D[nx] if o['vesperae']['of'] == 'next' else o
        # the evening before Septuagesima: "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum" (p. 431, pdf 509), said after the Vespers of that Saturday
        w = rule(ev) if D[nx]['season'] != 'sept' and x not in OPEN else None
        if not w: continue
        d = json.load(open(f, encoding='utf-8'))
        if not d.get('fin'): continue
        for r in d['h'].get('Completorium', []):
            a = d['b'].get(r[0], '')
            if not a.startswith('<h>Responsorium breve') or 'In manus tuas' not in a or 'llelúia' in a: continue
            i, j = hid(LA), hid('en' + EN); d['b'][i], d['b'][j] = LA, EN; d.setdefault('k', {})[i] = FORM + 'Compline of %s, ' % (ev['title'] or ev['key']) + WHY[w] + AP; r[0], r[1] = i, j; n.append(x)
        use = {y for rs in d['h'].values() for r in rs for y in r if y}; d['b'] = {k: v for k, v in d['b'].items() if k in use}; d['k'] = {k: v for k, v in d['k'].items() if k in use}
        if n and n[-1] == x: json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('allel24: %d Complines given the double Allelúia' % len(n)); return n
if __name__ == '__main__': main()
