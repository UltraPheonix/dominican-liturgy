#!/usr/bin/env python3
"""Build every day of the 1954 Office that the 1924 builders handle, write data/office (--data), and run check54 on each.

    python3 tools/office/b24/build_year54.py 2027            (the whole year)
    python3 tools/office/b24/build_year54.py 2027-01-14 2027-01-31   (a range)
    python3 tools/office/b24/build_year54.py 2027-02-08 2027-07-14 2027-11-04   (three or more: those dates)
    add --dry to write only tools/office/b24/dry/

Builders: sancti24.py (Proper of the Saints and Commons, sancti24.builds(e)), proper24.py (Christmas and Epiphany, 24 Dec -
13 Jan), assemble24.py (Advent ferias 17-23 Dec). A date no builder handles is listed with the reason.

Paths (environment, with this workspace's defaults):
    B24PAGES   the raw page readings, pNNNN.json   (/home/claude/b24pages/breviarium_1924;
               laptop: ~/Desktop/overnight/results/breviarium_1924)
    B24ALL     the raw readings of the whole book, if B24PAGES lacks the pages beyond pdf 1035 (/home/claude/b1924/breviarium_1924)
    B24LABELS  the laptop's labels (/home/claude/labels; laptop: ~/Desktop/overnight/results, with the labels_* folders)
    EYECHECK   eyecheck_breviarium_1924.jsonl (/mnt/user-data/uploads/Desktop/overnight/results/...; laptop: ~/Desktop/overnight/results/...)
"""
import json, os, re, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ENV = dict(os.environ)
ENV.setdefault('B24PAGES', '/home/claude/b24pages/breviarium_1924')
ENV.setdefault('LABELS', ENV.get('B24LABELS', '/home/claude/labels'))
for k in ('B24PAGES', 'B24ALL', 'LABELS', 'EYECHECK'):
    if k in ENV: ENV[k] = os.path.expanduser(ENV[k])

def dates_of(args):
    ds = [a for a in args if re.match(r'^\d{4}(-\d\d-\d\d)?$', a)]
    if len(ds) == 1 and len(ds[0]) == 4:
        y = int(ds[0]); a, b = datetime.date(y, 1, 1), datetime.date(y, 12, 31)
    elif len(ds) > 2: return sorted(ds)          # a list of single dates
    elif len(ds) == 2:
        a, b = datetime.date.fromisoformat(ds[0]), datetime.date.fromisoformat(ds[1])
    else: raise SystemExit(__doc__)
    out = []
    while a <= b: out.append(a.isoformat()); a += datetime.timedelta(days=1)
    return out

def engine(year):
    r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(year)], capture_output=True, text=True, check=True, cwd=REPO)
    return {d['date']: d for d in json.loads(r.stdout)}

def builder(e):
    sys.path.insert(0, HERE); os.environ.update(ENV)
    import sancti24
    d = datetime.date.fromisoformat(e['date'])
    if sancti24.builds(e): return 'sancti24.py'
    if (d.month == 12 and d.day >= 24) or (d.month == 1 and d.day <= 13): return 'proper24.py'
    if e['kind'] == 'temporal' and e['season'] == 'adv' and e['cls'] == 'FERM' and 17 <= d.day <= 23 and d.month == 12: return 'assemble24.py'
    return None

def main(argv):
    dates = dates_of(argv); data = '--dry' not in argv
    E = {}
    built, clean, flagged, failed, nothandled = [], [], [], [], []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = engine(y)
        e = E[y][date]
        b = builder(e)
        if not b: nothandled.append((date, 'no builder for %s (%s)' % (e['title'] or e['key'], e['rank']))); continue
        r = subprocess.run([sys.executable, os.path.join(HERE, b), date] + (['--data'] if data else []), capture_output=True, text=True, env=ENV, cwd=REPO)
        if r.returncode or 'no builder yet' in r.stdout:
            failed.append((date, b, (r.stderr.strip().split('\n') or [''])[-1][:160] or r.stdout.strip()[:160])); continue
        built.append(date)
        args = [sys.executable, os.path.join(REPO, 'tools/check/check54.py'), date]
        if not data: args += ['--file', os.path.join(HERE, 'dry', date[:4], date[5:] + '.json')]
        c = subprocess.run(args, capture_output=True, text=True, env=ENV, cwd=REPO)
        lines = [l.strip() for l in c.stdout.split('\n')[1:] if l.strip()]
        errs = [l for l in lines if l.startswith('ERROR')]
        if c.returncode or errs: failed.append((date, 'check54', '; '.join(errs)[:200]))
        elif lines: flagged.append((date, '; '.join(' '.join(l.split()[1:3]) for l in lines)[:200]))
        else: clean.append(date)
    print('built %d, clean %d, flagged %d, failed %d, not handled %d' % (len(built), len(clean), len(flagged), len(failed), len(nothandled)))
    for d, w in flagged: print('  flagged    %s  %s' % (d, w))
    for d, b, w in failed: print('  FAILED     %s  %s: %s' % (d, b, w))
    for d, w in nothandled: print('  not handled %s  %s' % (d, w))
    return 1 if failed else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
