#!/usr/bin/env python3
"""Day-by-day check of the 1954 Office engine (js/orank.js) for 2026-11-01 .. 2027-12-31 against the Ordo Divini Officii O.P. 1944
(tools/ordo44/ordo1944b.json, parsed from the PDF text layer; the last printed Ordo before 1955), for the same liturgical day.

The same liturgical day: the 1944 date on which the engine (run for 1944) has the same Office (the same feast by title, or the same
Sunday / feria by the key of the Proper of the Time and the same rank class). The 1944 Ordo is that of the Polish Province (some
feasts higher there) and of another year: a check is made only where the context is the same in both years -
  rank      : always (the Office and its rank, from the head of the Ordo's day);
  vespers   : only if the following day has the same Office in both years (Vespers of the day / of the following, a capitulo);
  lauds_mem : only if the engine commemorates the same Offices in both years (number of Memoriae at Lauds);
  vesp_mem  : only if both of the above hold (number of Memoriae at Vespers; "nulla mem." = 0);
  preces    : where the Ordo names the preces at Prime ("In Prima Preces" / "omitt. Preces");
  tedeum    : where the Ordo names the Te Deum ("Omitt. Te Deum" / "Dic. Te Deum");
  compline  : the Compline psalms (Dom. / fer. / Sabb.), only if the following day is the same;
  creed     : where the Ordo names the Athanasian Creed ("Quicumque").
Counting the Memoriae in the Ordo's text is approximate (OCR); each disagreement keeps the Ordo's words for checking by eye.
usage: python3 tools/check/office54_days.py   -> tools/check/out/office54_days.json and a summary on stdout"""
import json, re, subprocess, os, collections, datetime
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def engine(y):
    return {r['date']: r for r in json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True, cwd=REPO).stdout)}
E = {}
for y in (2026, 2027): E.update(engine(y))
E44 = engine(1944)
O44 = {o['date']: o for o in json.load(open(os.path.join(REPO, 'tools/ordo44/ordo1944b.json')))}
def norm(t): return re.sub(r'\s+', ' ', (t or '').replace('В', 'B').replace('М', 'M').replace('О', 'O').replace('Р', 'P').replace('^', ''))
def ident(r):
    if not r: return None
    if r.get('title') and r['cls'] not in ('INOCT',): return ('T', re.sub(r'[^A-Za-z]', '', r['title'])[:40])
    return ('K', r.get('key'), r['cls'], r['date'][5:] if r['cls'] in ('FERM',) and r.get('season') == 'adv' and r['date'][5:] >= '12-17' else '')
def nxt(date, src):
    d = datetime.date.fromisoformat(date) + datetime.timedelta(days=1); return src.get(d.isoformat())
IDX = collections.defaultdict(list)
for d, r in sorted(E44.items()): IDX[ident(r)].append(d)
def ordo_rank(h):
    h = re.sub(r'\s+', ' ', h)
    if re.search(r'Tot\.\s*Dupl\.?[^—]{0,14}?\b[1il]\s*\.?\s*cl', h): return 'TD1'   # OCR: "Tot. Dupl. Alb. 2 . cl", "i. cl"
    if re.search(r'Tot\.\s*Dupl\.?[^—]{0,14}?\b2\s*\.?\s*cl', h): return 'TD2'
    if re.search(r'Tot\.\s*Dupl', h): return 'TD'
    if re.search(r'Semid', h): return 'SD'
    if re.search(r'\bDupl', h): return 'D'
    if re.search(r'Simpl', h): return 'S'
    if re.search(r'3\s*Lect|III\s*Lect', h): return '3L'
    if re.search(r'Dies oct', h): return 'OCTD'
    if re.search(r'De oct', h): return 'INOCT'
    if re.search(r'Officium B\.?\s*M\.?\s*V|Offic\. B\.M\.V\. in S', h): return 'BVM'
    if re.search(r'De ea', h): return 'TEMP'
    return '?'
def eng_rank(r):
    c = r['cls']
    if c in ('SUN', 'SUN1', 'SUN2', 'FER', 'FERM', 'FERP', 'VIG'): return 'TEMP'
    return c
def count_m(s):
    s = re.sub(r'\([^)]*\)', '', s)
    return len([x for x in re.split(r',| et ', s) if re.search(r'[A-Za-z]{2}', x)])
def ordo_vesp(t):
    m = re.search(r'(VF\.|V[eE]sp\.)\s*((?:\([^)]*\)\s*)*)(.{0,140})', t)
    if not m: return None
    s = m.group(3)
    of = 'next' if re.match(r'(Dom\.?\s*(\([^)]*\)\s*)?)?(a\.?\s?cap\.?\s*(\([^)]*\)\s*)?)?seq', s) else 'cur'
    cap = bool(re.search(r'a\.?\s?cap', s[:20]))
    mm = re.search(r'nulla\s*mem', s)
    mem = 0 if mm else None
    m2 = re.search(r'\bm\.\s*([^—]*)', s)
    if m2 and mem is None: mem = count_m(re.split(r'—|Compl', m2.group(1))[0])
    if mem is None: mem = 0
    return {'of': of, 'capitulo': cap, 'mem': mem, 'words': (m.group(0))[:110]}
def ordo_lauds_m(head):
    m = re.search(r'—\s*m\.\s*([^—]*)', head)
    return (count_m(m.group(1)), m.group(0)[:90]) if m else (0, '')
out, stats = [], collections.defaultdict(lambda: [0, 0])
for date in sorted(E):
    r = E[date]
    if not ('2026-11-01' <= date <= '2027-12-31'): continue
    rec = {'date': date, 'office': r.get('title') or r.get('key'), 'cls': r['cls'], 'rank': r['rank'], 'checks': {}}
    cands = IDX.get(ident(r), [])
    if not cands:
        rec['match1944'] = None; rec['note'] = 'no day of 1944 with the same Office (feast not in 1944, or another date / rank)'; out.append(rec); continue
    # prefer the same month-day
    d44 = min(cands, key=lambda x: abs((datetime.date.fromisoformat(x) - datetime.date(1944, int(date[5:7]), min(int(date[8:]), 28))).days))
    rec['match1944'] = d44
    o = O44.get(d44)
    if not o or not o.get('text'):
        rec['note'] = 'Ordo 1944 text missing for ' + d44; out.append(rec); continue
    t, head = norm(o['text']), norm(o.get('head') or '')
    r44 = E44[d44]
    same_next = ident(nxt(date, E)) == ident(nxt(d44, E44))
    same_lauds = sorted(x.get('title') or '' for x in r['laudes']['memoriae']) == sorted(x.get('title') or '' for x in r44['laudes']['memoriae'])
    rec['context'] = {'same_next': same_next, 'same_commemorations': same_lauds}
    def chk(kind, eng, ordo, words):
        ok = eng == ordo; stats[kind][0] += 1; stats[kind][1] += (0 if ok else 1)
        rec['checks'][kind] = {'engine': eng, 'ordo1944': ordo, 'agree': ok, 'ordo_words': words}
    orank = ordo_rank(head[:160])
    if orank != '?': chk('rank', eng_rank(r), orank, head[:100])
    ov = ordo_vesp(t)
    if ov and same_next:
        chk('vespers', r['vesperae']['of'] if r['vesperae']['of'] != 'none' else 'cur', ov['of'], ov['words'])
        if same_lauds: chk('vesp_mem', len(r['vesperae']['memoriae']), ov['mem'], ov['words'])
    if same_lauds and orank != '?':
        n, w = ordo_lauds_m(head)
        if n or re.search(r'nulla\s*mem', head[:200]) or re.search(r'Offic\.?\s*festiv', head): chk('lauds_mem', len([x for x in r['laudes']['memoriae']]), n, w)
    if re.search(r'In Prima Preces|Prima Preces', t): chk('preces', bool(r['preces']['prima']), True, 'In Prima Preces')
    elif re.search(r'In Prima omitt\. Preces|omitt\. Preces', t): chk('preces', bool(r['preces']['prima']), False, 'omitt. Preces')
    mt = re.search(r'(Omitt\.|Dic\.)\s*Te\s*Deum', t)   # the first mention (the text may run into the next day)
    if mt: chk('tedeum', bool(r['teDeum']), mt.group(1) == 'Dic.', mt.group(0))
    mc = re.search(r'Compl\.\s*(fer|Dom|Sabb|B\.\s?M\.\s?V\.\s*\(Ps\.\s*Dom)', t)
    if mc and same_next: chk('compline', r['completorium']['psalms'], 'feria' if mc.group(1) in ('fer', 'Sabb') else 'dom', mc.group(0))
    if re.search(r'Quicumque', t): chk('creed', bool(r['athanasian']), True, 'dicitur Quicumque')
    out.append(rec)
json.dump(out, open(os.path.join(REPO, 'tools/check/out/office54_days.json'), 'w'), ensure_ascii=False, indent=0)
print('days', len(out), 'matched to a 1944 day', sum(1 for x in out if x.get('match1944')))
for k, (n, bad) in sorted(stats.items()): print('%-10s checked %3d  disagree %3d' % (k, n, bad))
