#!/usr/bin/env python3
"""Check a built day of the 1954 Office against tools/check/rubric_spec54.json and the engine (js/orank.js).
usage: python3 tools/check/check54.py 2026-12-17 [more dates] [--file path.json]   (exit 1 if an 'error' rule fails)"""
import json, re, sys, os, subprocess, datetime
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPEC = json.load(open(os.path.join(REPO, 'tools/check/rubric_spec54.json')))['rules']
O_ANT = {'12-17': 'O Sapi', '12-18': 'O Adon', '12-19': 'O radix', '12-20': 'O Clavis', '12-21': 'O Oriens', '12-22': 'O Rex', '12-23': 'O Emm'}
COMPL = {0: (4, 90, 133), 1: (6, 7), 2: (11, 12, 15), 3: (33, 60), 4: (69, 70), 5: (76, 85), 6: (87, 102)}   # Psalter, Compline
def engine(date):
    y, md = date[:4], date[5:]
    return json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), y, md], capture_output=True, text=True, check=True, cwd=REPO).stdout)
def plain(s):
    s = s[0] if isinstance(s, list) else (s or '')
    s = re.sub(r'<h>(.*?)</h>', r'\n[\1] ', s)
    return re.sub(r'[ \t]+', ' ', re.sub(r'<[^>]+>', ' ', s))
def hours(day):
    return {h: [plain(day['b'].get(r[0], '')) for r in rows] for h, rows in day['h'].items()}
def check(date, path=None):
    path = path or os.path.join(REPO, 'data/office', date[:4], date[5:] + '.json')
    day, e = json.load(open(path)), engine(date)
    H, dow, md = hours(day), datetime.date.fromisoformat(date).isoweekday() % 7, date[5:]
    ember = bool(re.search(r'Quatuor Temporum|Q\. ?T\.', ' '.join(day.get('t', [])))) or e.get('key') in ('Adv3w', 'Adv3f', 'Adv3s')
    res = []
    for r in SPEC:
        w = r.get('when', {})
        if 'cls' in w and not re.search(w['cls'], e['cls']): continue
        if 'season' in w and not re.search(w['season'], e.get('season') or ''): continue
        if 'md' in w and not (w['md'][0] <= md <= w['md'][1]): continue
        if 'dow' in w and dow not in w['dow']: continue
        if w.get('not_ember') and ember: continue
        hs = list(H) if r['hour'] == '*' else [r['hour']]
        for h in hs:
            if h not in H: res.append((r, h, False, 'Hour missing')); continue
            rows = H[h]; txt = '\n'.join(rows); ok, why = True, ''
            sp = r.get('special')
            if 'require' in r: ok = bool(re.search(r['require'], txt)); why = 'missing /%s/' % r['require']
            elif 'forbid' in r: m = re.search(r['forbid'], txt); ok = not m; why = 'found: ' + (txt[max(0, m.start() - 60):m.end()].replace('\n', ' ') if m else '')
            elif sp == 'preces':
                want = bool(e['preces'][r['flag']]); has = bool(re.search(r'\[Preces\]', txt)) and not re.search(r'nec Preces dicantur|omitt\w*\.? Preces', txt)
                ok = want == has; why = 'engine says preces %s, the Hour %s them' % (want, 'has' if has else 'lacks')
            elif sp == 'tedeum':
                # the printed rubric "Non dicatur Canticum Te Deum laudámus" (Vigil of Christmas, p. 250) is no Te Deum (advent helper)
                has = bool(re.search(r'(?<!Non dicatur Canticum )Te Deum laud', txt)); ok = has == bool(e['teDeum']); why = 'engine Te Deum %s, text %s' % (e['teDeum'], has)
            elif sp == 'prime4':
                if not re.search(r'Psalmus 50\b', '\n'.join(H.get('Laudes', []))): continue
                n = len([x for x in rows if re.search(r'Psalmus \d+', x) and re.search(r'Gl[oó]ria Patri', x)]); ok = n >= 4; why = '%d psalms at Prime (Psalm 50 was said at Lauds): the fourth psalm is only named in the note' % n
            elif sp == 'o_antiphon':
                ok = O_ANT[md].lower() in txt.lower(); why = 'no antiphon %s...' % O_ANT[md]
            elif sp == 'ant_repeat':
                i0 = next((i for i, x in enumerate(rows) if x.lstrip().startswith('[Psalmi]')), None)
                if i0 is None: continue
                seg = []
                for x in rows[i0:]:
                    if seg and re.match(r'\s*(\[(Capitulum|Benedictio|Lectio|Responsorium)|℣\.)', x): break
                    seg.append(x)
                seg = re.sub(r'\s+', ' ', ' '.join(seg))
                ants = set(re.findall(r'Ant\. (.{8,30}?)[\s*]', seg))
                miss = [a for a in ants if seg.count('Ant. ' + a) < 2]
                ok = not miss; why = 'antiphon(s) not said again after the psalm(s): ' + ' | '.join(sorted(miss))
            elif sp == 'same_collect':
                if h not in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera'): continue
                def coll(t):
                    m = re.search(r'\[Oratio\]([\s\S]{0,120}?Or[eé]mus\.)?\s*([^\n]{12,60})', t)
                    return re.sub(r'\s+', ' ', m.group(2)).strip()[:25] if m else None
                c0 = coll('\n'.join(H.get('Laudes', []))); c = coll(txt); ok = c0 is not None and c == c0; why = 'Lauds "%s" / here "%s"' % (c0, c)
            elif sp == 'compline_psalms':
                want = COMPL[0] if e['completorium']['psalms'] == 'dom' else COMPL[dow]
                nums = [int(x) for x in re.findall(r'Psalmus (\d+)', txt)]
                ok = bool(nums) and nums[0] in want; why = 'psalms %s, want %s (%s)' % (nums[:4], want, e['completorium']['psalms'])
            elif sp == 'memoriae':
                n = len(re.findall(r'\[(Commemoratio|Memoria)[^\]]*\]', txt)); want = len(e['laudes']['memoriae'])
                ok = n == want; why = '%d Memoriae in the text, %d by the engine (%s)' % (n, want, '; '.join(x.get('title') or '' for x in e['laudes']['memoriae']))
            elif sp == 'lesson_end':
                bad = [x.strip()[-50:] for x in rows if x.strip().startswith('[Lectio') and 'Regula' not in x and not re.search(r'Deo gr[aá]tias\.?\s*$', x.strip())]
                ok = not bad; why = 'lessons not ending "R. Deo gratias": ' + ' | '.join(bad)
            res.append((r, h, ok, why))
    return res
if __name__ == '__main__':
    args = sys.argv[1:]; f = None
    if '--file' in args: i = args.index('--file'); f = args[i + 1]; del args[i:i + 2]
    err = 0
    for date in args:
        res = check(date, f)
        bad = [x for x in res if not x[2]]
        print('%s: %d checks, %d failed' % (date, len(res), len(bad)))
        for r, h, ok, why in bad:
            print('  %-8s %-16s %-12s %s  [%s]' % (r['severity'].upper(), r['id'], h, why[:150], r['cite'][:90]))
            if r['severity'] == 'error': err += 1
    sys.exit(1 if err else 0)
