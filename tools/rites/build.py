#!/usr/bin/env python3
"""Builds data/rites/*.json (the page rites.html, js/rites.js) from tools/rites/*.py and the penitential psalms.
   python3 tools/rites/build.py          writes the files; every line must have Latin, English and its page, and its marks must be sound
   python3 tools/rites/build.py tokens   lists the variable words (Latin and English) for checking
   python3 tools/rites/build.py diff     lists the differences between the two editions of the anointing, line by line"""
import json, os, re, sys, difflib
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(D)); sys.path.insert(0, D)
import penance, anointing, viaticum, commendation, burial, habit, veil, third, confrat, blessings, caer, receptions, elections, benediction, penitential, officiola, daily, chant, chant_rec, need
RITES = [penance.RITE, anointing.RITE, viaticum.RITE, commendation.RITE, burial.RITE, habit.HABIT, habit.PROFESSION, veil.RITE, third.THIRD, third.CHILD, third.TERT, confrat.ROSARY, confrat.ANY, confrat.IMELDA, confrat.BENEF, blessings.RITE, benediction.RITE] + penitential.RITES + officiola.RITES + daily.RITES + caer.RITES + receptions.RITES + elections.RITES
TOK = re.compile(r'\{([^{}]*)\}'); CASE = re.compile(r'\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]')
KINDS = {'H', 'H2', 'R', 'V', 'A', 'P', 'O', 'F', 'T', 'S'}
def check(r):
    n = 0; ids = set()
    for ed, e in r['editions'].items():
        for p in e['parts']:
            assert (ed, p['id']) not in ids, p['id']; ids.add((ed, p['id']))
            for l in p['lines']:
                n += 1; w = '%s %s %s: %s' % (r['id'], ed, p['id'], l.get('la', '')[:50])
                assert l['k'] in KINDS and l['src'], w
                if l['k'] == 'S': continue
                assert l['la'].strip() and l['en'].strip(), w
                if l.get('x') == 'short' and l['la'] == '-': assert l['k'] == 'R' and l['sh'], w; continue
                if l['k'] == 'R': assert 'sh' in l, 'no short rubric: ' + w
                assert l.get('x') in (None, 'short', 'full'), w
                for t in TOK.findall(l.get('sh', '')): assert t.count('|') == 3, w + ' ' + t
                for f in ('la', 'en'):
                    for t in TOK.findall(l[f]): assert re.fullmatch('N[a-z]?', t) or t.count('|') == 3, w + ' ' + t
                    assert l[f].count('*') % 2 == 0, 'stars: ' + w
                    assert l[f].count('[[') == len(CASE.findall(l[f])) and l[f].count('{') == l[f].count('}'), 'marks: ' + w
                    assert '  ' not in l[f] and ' ,' not in l[f] and ' :' not in l[f] and ' ;' not in l[f], 'spaces: ' + w
                    for s, v, _ in CASE.findall(l[f]):
                        sw = [x for x in r['sw'] if x['id'] == s]; assert sw and set(v.split(',')) <= {q[0] for q in sw[0]['vals']}, w
                if re.search(r'\{[^N]', l['en']) and not re.search(r'\{[^N]', l['la']) and 'fámul' not in l['la']: assert False, 'English token without a Latin one: ' + w
    return n
def psalms():
    """the seven penitential psalms: 1913 from tools/ashes/psalms_la.txt (read from that book for Ash Wednesday), its accents completed on the page image
       (tools/rites/psalms1913_fix.json); 1930 read from its own pages; the English line for line, Douay-Rheims (tools/ashes/psalms_en.txt)"""
    def rd(p):
        out = []
        for l in open(os.path.join(W, p), encoding='utf-8'):
            l = l.rstrip('\n')
            if not l.strip() or l[0] == '#': continue
            if l[0] == '=': out.append([int(l.split()[1]), int(l.split()[2]), []]); continue
            a, b = l.split('\t'); out[-1][2].append([a, b])
        return out
    fix = json.load(open(os.path.join(D, 'psalms1913_fix.json'), encoding='utf-8'))
    A, B, EN = rd('tools/ashes/psalms_la.txt'), rd('tools/rites/psalms1930_la.txt'), rd('tools/ashes/psalms_en.txt')
    notes = {}
    for f in fix['fix']:
        hit = [v for q in A for v in q[2] if v[0] == f[0] and f[1] in v[1]]
        assert len(hit) == 1, f; assert hit[0][1].count(f[1]) == 1, f
        hit[0][1] = hit[0][1].replace(f[1], f[2])
        if len(f) > 3: notes[f[0]] = f[3]
    norm = lambda s: re.sub(r' ([:;?!])', r'\1', s)
    O = {}
    for ed, S in (('1913', A), ('1930', B)):
        O[ed] = []
        for q, e in zip(S, EN):
            assert q[0] == e[0] and [v[0] for v in q[2]] == [v[0] for v in e[2]], q[0]
            O[ed].append(dict(n=q[0], p=q[1], v=[[a[0], norm(a[1]), b[1]] + ([notes[a[0]]] if ed == '1913' and a[0] in notes else []) for a, b in zip(q[2], e[2])]))
    return O
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    for r in RITES: print(r['id'], check(r), 'lines')
    for r in caer.HELD: print('(' + r['id'] + ', not on the site yet:', check(r), 'lines)')
    if mode == 'tokens':
        for r in RITES:
            seen = {}
            for ed, e in r['editions'].items():
                for p in e['parts']:
                    for l in p['lines']:
                        for t in TOK.findall(l.get('la', '')): seen.setdefault(t, []).append(ed + ':' + p['id'])
            print('==', r['id'])
            for t, w in seen.items(): print('{%s}  %s' % (t, ', '.join(sorted(set(w)))))
        sys.exit()
    if mode == 'diff':
        a, b = [[(p['id'], l) for p in e['parts'] for l in p['lines'] if l['k'] != 'S'] for e in anointing.RITE['editions'].values()]
        clean = lambda s: re.sub(r'\[\[[^|]*\|(.*?)\]\]', r'\1', TOK.sub(lambda m: m.group(1).split('|')[0], s))
        x, y = [clean(l['la']) for _, l in a], [clean(l['la']) for _, l in b]
        for op, i, j, k, m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op == 'equal': continue
            for q in range(max(j - i, m - k)):
                s, t = x[i + q] if i + q < j else '', y[k + q] if k + q < m else ''
                u, v = s.split(), t.split()
                z = [(' '.join(u[c:d]), ' '.join(v[g:h])) for o2, c, d, g, h in difflib.SequenceMatcher(None, u, v, autojunk=False).get_opcodes() if o2 != 'equal']
                print((a[i + q][0] if s else b[k + q][0]), '|', z if s and t and len(' '.join(p + q2 for p, q2 in z)) < 200 else ('1913: ' + s[:120], '1930: ' + t[:120]))
        sys.exit()
    os.makedirs(os.path.join(W, 'data/rites'), exist_ok=True)
    out = lambda n, o: open(os.path.join(W, 'data/rites', n), 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':'), sort_keys=False) + '\n')
    for e in blessings.RITE['editions'].values():
        for p in e['parts']: need.blessing(p)
    out('need.json', need.RITE)
    for r in receptions.RITES + elections.RITES: chant_rec.tones(r)
    chant.CH.update(chant_rec.CH); chant.CH.update(benediction.CH); benediction.files()
    assert not chant_rec.NEED, 'run python3 tools/rites/chant_rec.py first: ' + str(chant_rec.NEED[:3])
    for r in RITES:
        n = chant.tie(r); print(r['id'], 'lines with chant:', n) if n else None
    import plain                                                  # the choices into the settings, and the short directions (tools/rites/plain.py)
    done = [json.loads(json.dumps(r)) for r in RITES]; long, dead = plain.apply(done)
    print('directions still long:', {k: len(v) for k, v in long.items()} or 'none', '| lines of dirs.txt that fit nothing:', dead or 'none')
    import cues; cues.run(done)                                    # only what is done or said at the moment stands in the middle (tools/rites/cues.py)
    if '--long' in sys.argv: [print(k, *x) for k, v in long.items() for x in v]
    for r in done:                                                # (the notes of a Little Office and of the prayers of the day go with their own files: officiola.py, daily.py)
        if r['id'].startswith('lo') or r['id'] in daily.T: r['chant'] = {k: chant.CH[k] for k in sorted({l['g'].split('.')[0] for e in r['editions'].values() for p in e['parts'] for l in p['lines'] if l.get('g')})}
        out(r['id'] + '.json', r)
    for k in list(officiola.CH) + list(daily.CH): chant.CH.pop(k)
    out('psalms.json', psalms()); chant.files()
    import emergency; emergency.main()                             # the twenty questions on emergency.html, from the same text
    print({f: os.path.getsize(os.path.join(W, 'data/rites', f)) for f in sorted(os.listdir(os.path.join(W, 'data/rites')))})
