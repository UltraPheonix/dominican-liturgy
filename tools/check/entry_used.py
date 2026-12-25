#!/usr/bin/env python3
"""Every antiphon, versicle, responsory, lesson, chapter, hymn and prayer that a Saint's entry of the Breviary of 1924 prints must stand in the built day (or be
named below). Prints the pieces of the entry that the day does not say: each is either a rubric's alternative or something lost.
    python3 tools/check/entry_used.py 2027-07-05 FILE | --all DIR
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office', 'b24'))
import sancti24 as S
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office')); from whole import day as whole
def pl(t): return re.sub(r'[^a-z]', '', S.src24.plain(t).lower().replace('j', 'i').replace('y', 'i').replace('æ', 'ae').replace('œ', 'oe'))
def day_text(d, eve=None):
    T = []
    for x in (d, eve):
        if x: T += [x['b'].get(r[0], '') for rows in x['h'].values() for r in rows]
    return pl(re.sub(r'<[^>]+>', ' ', ' '.join(T)))
def unused(date, d, eve=None):
    e = S.eng(date)
    if e['kind'] not in ('feast', 'tfeast'): return None
    lab = S.label_of(e['key'], e['title'] or '')
    if not lab: return None
    al = S.ALTFEAST.get(e['key']) or S.ALTFEAST.get(e['key'] + '@' + date[5:])
    try: bl = S.merge_unit(*al) if al else S.unit_blocks(lab)
    except BaseException: return None
    T = day_text(d, eve); out = []
    for b in bl:
        t = re.sub(r'\s+', ' ', b['t']).strip()
        if len(t) < 25 or re.match(r'^(¶|†|Die \d|Omnia|Utrumque|Sicubi|Antiphonæ|Psalmi|Capitula,|Completorium|Post Cin|In Quadr|Ante Dom|[A-ZÆŒ. ]+$|\(|Homilia in|Sermo|Homil|De |Ex |Incipit|Léctio|In (utrisque|Laudibus|j) |AD |IN |Lectiones|R\. (iij|ix|vj) vel)', t) and not re.match(r'^In utrisque Vesperis et ante Laudes', t): continue
        t = re.sub(r'^(In utrisque Vesperis et ante Laudes,? ?|Ad (Benedictus|Magnificat|Memoriam)[^.]{0,30}Ant\. |Ant\. |V\. |R\. ?[ijvx]*\.? ?|\d\. |Super Psalmos Ant\. |Invitatorium |Benedictio )+', '', t)
        if re.search(r'\bpag?\. ?\d|\but (in|supra|infra)\b|de (eodem )?Communi|de Feria curr|de Dominica|de Scriptura curr', t): continue          # a cue
        t = re.sub(r'^Ante Laudes,? ', '', t); t = re.sub(r'(^|(?<=[.?!] ))[VR]\.? ?[ijvx]*\.? ', '', t); t = re.sub(r'— .*$', '', t)
        x = pl(t)
        if len(x) < 18 or '*' in t and not re.match(r'^(R\.|Invit)', re.sub(r'\s+', ' ', b['t']).strip()): continue          # a psalm verse stands in the day as a reference
        k = [x[:24], x[len(x) // 2:len(x) // 2 + 24]]
        if not any(q in T for q in k if len(q) >= 12): out.append((b['pg'], re.sub(r'\s+', ' ', b['t'])[:110]))
    return out
if __name__ == '__main__':
    import glob
    n = 0
    if sys.argv[1] == '--all': L = [(re.search(r'(\d{4})/(\d\d-\d\d)\.json$', f), f) for a in sys.argv[2:] for f in sorted(glob.glob(os.path.join(a, '*.json')))]; L = [('%s-%s' % m.groups(), f) for m, f in L if m]
    else: L = [(sys.argv[1], sys.argv[2])]
    for date, f in L:
        pf = S.datetime.date.fromisoformat(date) - S.datetime.timedelta(days=1); ev = os.path.join(os.path.dirname(f), pf.isoformat()[5:] + '.json')
        u = unused(date, whole(f), json.load(open(ev, encoding='utf-8')) if os.path.exists(ev) else None)
        for x in u or []: print(date[5:], *x); n += 1
    print('entry_used: %d' % n)
