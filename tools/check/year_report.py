"""Read tools/check/out/year2027_<cal>.jsonl (from year_check.py) and list every finding, grouped by type.
usage: python3 tools/check/year_report.py  ->  tools/check/out/year2027_findings.md (raw list; the report proper,
tools/check/year2027_report.md, is written from it by hand with the diagnoses).

The Kyriale and last-Gospel checks are an independent reading of the rules (Graduale O.P. 1928 pp. 117*-160* headings;
Rubr. gen. XVI.2, M39 pp. 54-55; RULINGS.md "2 Dec 2026, night"), compared with what the page computed and shows."""
import json, os, re, subprocess, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'tools', 'check', 'out')


def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30
    i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    return datetime.date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)


def sections():
    js = "const vm=require('vm');const c={};vm.createContext(c);vm.runInContext(require('fs').readFileSync('data/masses.js','utf8')+';this.D=DOMINICAN',c);const D=c.D;const o={};D.sections.forEach(s=>s.items.forEach(k=>o[k]=s.id));console.log(JSON.stringify(o))"
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=ROOT).stdout)


def load(cal):
    p = os.path.join(OUT, 'year2027_%s.jsonl' % cal)
    if not os.path.exists(p): return []
    rows = {}
    for l in open(p):
        try: r = json.loads(l)
        except Exception: continue
        rows[r['date']] = r
    return [rows[k] for k in sorted(rows)]


ROMAN = r'(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV)'
num_of = lambda name: (re.search(r'\b(' + ROMAN + r')\b', name or '') or [None, None])[1]


_SC = os.path.join(OUT, 'sunday_commems2027.json')   # tools/check/sunday_commems.py (the page's commemorations on Sundays)
SUNCOMM = json.load(open(_SC)) if os.path.exists(_SC) else {}


def exp_kyriale(r, sec, cal):
    """(expected Mass number, expected Kyrie, why) by an independent reading of the rules; None where the rules leave it open."""
    c = r['computed']; k = c['key']; d = datetime.date.fromisoformat(r['date']); o = c['office']; R = c.get('rub', {})
    f = (d - easter(d.year)).days; sunday = d.weekday() == 6; pasch = 0 <= f <= 55
    if R.get('requiem'): return 'Requiem', 'Kyrie (Requiem)', 'Requiem'
    if k == 'Quad6f': return None, None, 'Good Friday: no Ordinary (Missa Praesanctificatorum)'
    marian = c.get('isMarian'); why = []
    num = None
    if cal == '1939':
        # the rule of js/app.js kyriale39 (RULINGS.md 3 Dec 2026: Sundays; M39 Kyriale; G28 pp. 123*-136*), read again here
        if sec.get(k) == 'votivae' and not marian: num = 'VI'; why.append('votive (VI)')
        elif o['key'] == k:
            rank, kind = o['rank'], o['kind']
            if rank == 'Tres Lectiones' and kind in ('feast', 'octday'): num = 'VII'; why.append('III lect. (VII)')
            elif kind == 'temporal' and sunday and k != 'Pasc0':
                major = bool(re.match(r'^(Adv[1-4]|7a|6a|5a|Quad[1-6]|Pasc1|Pent0)$', k))
                cm = SUNCOMM.get(cal, {}).get(r['date'])
                memo = cm is not None and any(re.match(r'Totum Duplex', x.get('rank') or '') or (x.get('kind') == 'octave' and (x.get('pv') or 0) >= 79) for x in cm)
                if major: num = 'II'; why.append('Dominica major (II)')
                elif cm is None: num = None; why.append('minor Sunday: commemorations not fetched (run sunday_commems.py)')
                elif memo: num = 'II'; why.append('minor Sunday with a memory of a Totum Duplex / solemn octave (II)')
                else: num = 'III'; why.append('Dominica minor (III)')
            elif not R.get('gloria') and not sunday and kind in ('temporal', 'vigil'): num = 'VIII'; why.append('feria/vigil without Gloria (VIII)')
            elif marian or kind == 'bvmSat': num = 'V'; why.append('of Our Lady (V)')
            elif sec.get(k) == 'votivae': num = 'VI'; why.append('votive (VI)')
            elif kind == 'octave': num = 'VI' if (o.get('pv') or 0) <= 22 else 'III'; why.append('within an octave (VI simple, III solemn)')
            elif kind == 'octday': num = 'II' if re.match(r'Octava( solemnis| solemnissima)?$', rank) else 'VI'; why.append('octave day')
            elif re.match(r'Totum Duplex (I|II) classis$', rank): num = 'I'; why.append(rank + ' (I, ruling)')
            elif rank == 'Totum Duplex': num = 'II'; why.append('Totum Duplex (II)')
            elif rank == 'Duplex': num = 'III'; why.append('Duplex (III)')
            elif rank in ('Semiduplex', 'Simplex'): num = 'VI'; why.append(rank + ' (VI)')
            elif not R.get('gloria') and not sunday: num = 'VIII'; why.append('no Gloria, weekday (VIII)')
        elif sec.get(k) == 'votivae': num = 'V' if marian else 'VI'; why.append('votive')
        elif sunday and c['temporal']['kind'] == 'sunday' and k == c['temporal']['key']:
            num = 'II'; why.append('Sunday Mass (not the office)')
        elif not R.get('gloria') and not sunday: num = 'VIII'; why.append('no Gloria (VIII)')
    else:
        cls = o.get('cls') if o['key'] == k else ''
        if sec.get(k) == 'votivae': num = 'V' if marian else 'VI'; why.append('votive')
        elif not R.get('gloria') and not sunday: num = 'VIII'; why.append('no Gloria (VIII)')
        elif marian: num = 'V'; why.append('of Our Lady (V)')
        elif sunday and c.get('isTemporal') and k not in ('Pasc0', 'Pent0'): num = 'II'; why.append('Sunday (II)')
        elif cls == 'I': num = 'I'; why.append('I class')
        elif sunday: num = 'II'; why.append('Sunday')
        elif cls == 'II': num = 'III'; why.append('II class')
        elif cls == 'III': num = 'VI'; why.append('III class')
    # the Kyrie
    ky = None
    if num and num != 'III?': ky = {'VII': 'Kyrie VI', 'VIII': 'Kyrie VIII'}.get(num, 'Kyrie ' + num)
    if sunday and re.match(r'^(Adv[1-4]|Quad[1-6])$', k): ky = 'Kyrie XII'; why.append('Kyrie XII on Advent/Lent Sundays (ruling, p. 123*)')
    elif pasch and not marian and k != 'Quad6s' and sec.get(k) != 'votivae':
        dup = sunday or bool(re.search(r'(^|\s)(Totum )?Duplex', o.get('rank') or '')) or o.get('kind') == 'octday' if cal == '1939' else (sunday or o.get('cls') in ('I', 'II', 'III'))
        if o['key'] != k and not sunday: dup = None
        if dup: ky = 'Kyrie IV'; why.append('Paschaltide, Sunday/Double and above: Kyrie IV (p. 129*)')
        elif dup is False and ky is None: pass
    return num, ky, '; '.join(why)


def exp_lastgospel(r, sec):
    """1939 only: the expected last Gospel key per form (Rubr. gen. XVI.2, M39 pp. 54-55; RULINGS 2 Dec night)."""
    c = r['computed']; k = c['key']; d = datetime.date.fromisoformat(r['date']); t = c['temporal']
    f = (d - easter(d.year)).days; R = c.get('rub', {})
    out = {}
    for form in ('low', 'sung', 'conv'):
        e = None
        if R.get('requiem') or (k or '').startswith('C114') or k == 'S1102': e = None
        elif k == 'Dec25_3': e = 'Epi'
        elif d.weekday() == 6 and t['kind'] == 'sunday':
            e = None if k == t['key'] or r['date'].endswith('12-24') else t['key']
        elif -46 <= f < 0:
            e = None if k == t['key'] or form == 'conv' else t['key']
        elif re.match(r'^(Adv3[wfs]|EmbWedSept|EmbFriSept|EmbSatSept)$', t['key']):
            e = None if k in (t['key'], t['key'] + 'S') or c.get('isTemporal') else t['key']
            if t['key'] == 'Adv3w' and c.get('isMarian'): e = '?Adv3w-or-none'
        elif f in (36, 37, 38) or (r['date'][5:] == '04-25' and f != 0):   # the Rogation days and the Major Litany
            e = None if k == 'Litaniis' else 'Litaniis'
            if form != 'low' and k != 'AscVig' and e: e = '?Litaniis'   # two conventual Masses: none (St Mark p. 418)
        out[form] = e
    return out


def main():
    sec = sections()
    F = collections.defaultdict(list)    # (type, cal) -> lines
    stats = {}
    for cal in ('1939', '1960'):
        rows = load(cal); stats[cal] = len(rows)
        for r in rows:
            c = r.get('computed') or {}; L = r.get('low') or {}; P = r.get('pro') or {}
            d = datetime.date.fromisoformat(r['date'])
            tag = '%s %s %s %-8s' % (cal, r['date'], 'MTWTFSS'[d.weekday()], c.get('key') or ('LACK:' + str(c.get('lack'))))
            if r.get('fatal'): F['fatal'].append(tag + ' ' + r['fatal'][:200])
            for e in r.get('errors_low', []) + r.get('errors_pro', []):
                F['errors'].append(tag + ' ' + e[:220])
            for x in ('err_masses', 'err_rub', 'err_kyr', 'err_lg'):
                if c.get(x): F['errors'].append(tag + ' computed ' + x + ': ' + c[x][:200])
            if L.get('lackCard') or c.get('lack'): F['lack'].append(tag + ' lack=' + str(c.get('lack')) + ' | ' + (L.get('title') or '') + ' | ' + (L.get('title_en') or ''))
            if c.get('missing'): F['missing'].append(tag + ' ' + '; '.join(c['missing'])[:250])
            for e in sorted(set(L.get('empty', []) + P.get('empty', []))): F['empty'].append(tag + ' ' + e[:220])
            for e in P.get('chant_empty', []): F['chant'].append(tag + ' ' + e)
            for e in sorted(set(L.get('noEn', []) + P.get('noEn', []))): F['english'].append(tag + ' ' + e[:220])
            for e in sorted(set(L.get('badText', []) + P.get('badText', []))): F['text'].append(tag + ' ' + e[:260])
            if c.get('key') and not L.get('rubline'): F['rubline'].append(tag + ' no rubric line')
            if c.get('key') and L.get('rubline') != P.get('rubline'): F['rubline'].append(tag + ' low/sung rubric lines differ')
            if c.get('key') and c.get('win') and c['key'] != c['win']: F['win'].append(tag + ' page shows %s, massesOf().win = %s' % (c['key'], c['win']))
            if c.get('key') and not c.get('lack'):
                if len(L.get('readings', [])) < 2 and not re.match(r'^Quad6', c['key']): F['struct'].append(tag + ' readings: ' + str(L.get('readings')))
                for kk in ('or', 'se', 'pc'):
                    if kk not in L.get('orations', []) and not re.match(r'^Quad6[fs]', c['key']): F['struct'].append(tag + ' no oration ' + kk)
            # Kyriale
            if c.get('key') and c.get('ord') is not None:
                o = c['ord']; num, ky, why = exp_kyriale(r, sec, cal)
                shownK = [x for x in P.get('sections', []) if x.startswith('ky:')]
                if num == 'III?' and o.get('num') == 'II':
                    F['kyr_q'].append(tag + ' Mass II on a minor Sunday (%s)' % why)
                elif num and num not in ('Requiem',) and o.get('num') != num:
                    F['kyr'].append(tag + ' page Missa %s, expected %s (%s; office %s %s)' % (o.get('num'), num, why, c['office']['rank'], c['office']['kind']))
                if ky and o.get('ky') and o['ky'] != ky and not (ky == 'Kyrie VIII' and o['ky'].startswith('Kyrie VIII')):
                    F['kyr'].append(tag + ' page %s, expected %s (%s)' % (o['ky'], ky, why))
                if shownK and o.get('ky') and o['ky'].split(' - ')[0] not in shownK[0] and not ('Kyrie (Requiem)' == o['ky']):
                    F['kyr'].append(tag + ' shown Kyrie section "%s" vs computed %s' % (shownK[0], o['ky']))
                # parts present vs rubrics
                R = c.get('rub', {})
                if R.get('gloria') and not o.get('gl') and not R.get('requiem'): F['kyr'].append(tag + ' Gloria due but no Gloria chant')
                if not R.get('gloria') and o.get('gl'): F['kyr'].append(tag + ' Gloria chant on a day without Gloria')
                if o.get('num') == 'VII' and (o.get('sa') != 'Sanctus VIII' or o.get('ag') != 'Agnus VIII'): F['kyr'].append(tag + ' Missa VII but Sanctus/Agnus %s/%s (p. 136*: ut profestis diebus)' % (o.get('sa'), o.get('ag')))
                if o.get('num') == 'VI' and o.get('sa') not in ('Sanctus III', 'Sanctus XIV'): F['kyr'].append(tag + ' Missa VI with %s (p. 136*: ut pag. 128*-129* [III] vel 156* [XIV])' % o.get('sa'))
                sanum = num_of(o.get('sa')); n0 = o.get('num')
                if n0 in ('I', 'II', 'III', 'V') and sanum and sanum != n0: F['kyr'].append(tag + ' Missa %s with %s' % (n0, o.get('sa')))
                if o.get('pk') and o.get('gl') and num_of(o['gl']) not in (n0, None): F['kyr'].append(tag + ' Paschal: Gloria %s not of the day (%s)' % (o['gl'], n0))
            # last Gospel
            if c.get('key') and c.get('lastGospel') is not None:
                lg = c['lastGospel']; shown = ' '.join(L.get('lastGospelShown') or [])
                if cal == '1960':
                    if any(lg.values()): F['lg'].append(tag + ' 1960 but a proper last Gospel: ' + json.dumps(lg, ensure_ascii=False)[:200])
                    if shown and 'Inítium sancti Evangélii secúndum Ioánnem' not in shown: F['lg'].append(tag + ' 1960, shown: ' + shown[:120])
                else:
                    ex = exp_lastgospel(r, sec)
                    for form in ('low', 'sung', 'conv'):
                        got = (lg.get(form) or {}).get('key'); want = ex[form]
                        if want and want.startswith('?'):
                            F['lg_info'].append(tag + ' %s: page %s (rule needs the day\'s Masses: %s)' % (form, got, want[1:]))
                        elif got != want:
                            F['lg'].append(tag + ' %s: page %s, expected %s (temporal %s %s)' % (form, got, want, c['temporal']['key'], c['temporal']['kind']))
                    if lg.get('low'):
                        F['lg_list'].append(tag + ' low=%s %s | sung=%s | conv=%s | "%s"' % (lg['low']['key'], lg['low']['ref'], (lg.get('sung') or {}).get('key'), (lg.get('conv') or {}).get('key'), lg['low']['r'][:90]))
                        if 'Sequéntia sancti Evangélii' not in shown and 'In princípio' in shown: F['lg'].append(tag + ' computed %s but the Low Mass page shows In principio' % lg['low']['key'])
                    elif shown and 'Inítium sancti Evangélii secúndum Ioánnem' not in shown: F['lg'].append(tag + ' no proper last Gospel computed, page shows: ' + shown[:100])
    names = [('fatal', 'Script failures'), ('errors', 'Page errors, console errors, HTTP errors'), ('lack', 'Mass not available (lack card)'),
             ('missing', 'Masses of the day listed as "not available yet"'), ('empty', 'Empty sections / "not available yet" / not typeset'),
             ('chant', 'Chants that do not draw'), ('english', 'Missing English'), ('text', 'Conclusions, punctuation, placeholders'),
             ('rubline', 'Rubric line'), ('win', 'Mass shown differs from the engine'), ('struct', 'Readings / orations missing'),
             ('kyr', 'Kyriale: differs from the rules'), ('kyr_q', 'Kyriale: open question (Dominicae minores; obsolete since the rule of 3 Dec)'),
             ('lg', 'Last Gospel (1939): differs'), ('lg_info', 'Last Gospel (1939): depends on the day\'s Masses'), ('lg_list', 'Last Gospel (1939): every proper one')]
    with open(os.path.join(OUT, 'year2027_findings.md'), 'w') as f:
        f.write('# Raw findings, year 2027 (days read: %s)\n' % stats)
        for k, t in names:
            v = F.get(k, [])
            f.write('\n## %s (%d)\n' % (t, len(v)))
            for x in v: f.write('- ' + x + '\n')
    print({k: len(v) for k, v in F.items()}, stats)


if __name__ == '__main__':
    main()
