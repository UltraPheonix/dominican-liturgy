"""make.py plan | write: the notes of the prayers of the day (tools/rites/daily.py) from the Order's books as they stand on the site.
plan: -> /tmp/loch_plan.json (hymns); then `node ../officiola_chant/set.js` (a server of the site on 127.0.0.1:8791, under the browser lock) -> /tmp/loch_set.json; write: -> tools/rites/daily_notes.json.
A melody is taken only if the words are the same, letter for letter, and the melody ends where they end. Refused: Angeli Archangeli (6082 ends "de caelis, alleluia"), Veni sancte Spiritus reple (6859 ends in three
alleluias), Ave verum (the Order's setting of 1909 has "fluxit aqua et sanguine", "O Jesu dulcis"), Recordare Virgo mater (an Offertory with other words)."""
import os; os.environ['DAY_RAW'] = '1'; os.environ['LO_RAW'] = '1'
import json, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), os.path.join(os.path.dirname(H), 'officiola_chant')]
import gen as G
from match import nz, W
from lay import lay, clean
import daily
LN = {r['id']: {p['id']: p['lines'] for p in r['editions']['1895']['parts']} for r in daily.RITES}
HYM = [('vespere', 'som', 'C49-telucis-fer', '8', 'Te lucis'), ('vespere', 'chr', '6927', '2', 'Christe, qui lux'), ('salutatio', 'sal', '5133', '7', 'Ave maris stella')]
#        rite, part, beginning of the line, score, mode, is the end checked (not where the score goes on with its next strophe)
ONE = [('mane', 'ang', 'Salve Regína', '9961', '1', 1), ('mane', 'ecc', 'Aspérges me', '7347', '7', 0), ('mane', 'mis', 'O salutáris Hóstia', 'op-b09-osalutaris', '8', 0), ('vespere', 'som', 'Salva nos', '6749', '3', 1), ('vespere', 'chr', 'Evígila super nos', '5306', '5', 1),
       ('vespere', 'chr', 'Sub tuum', '4578', '7', 1), ('vespere', 'chr', 'Magne Pater', '6989', '4', 1), ('vespere', 'chr', 'Lux ætérna', '6519', '8', 1), ('salutatio', 'sal', 'María Virgo', '18456', '', 1), ('salutatio', 'sal', 'Alma Redemptóris', '4971', '', 1), ('salutatio', 'sal', 'Ave stella', '6537', '', 1)]
def strophes(r, p, first):
    L = LN[r][p]; i = next(i for i, l in enumerate(L) if l.get('hy') and clean(l['la']).startswith(first)); out = []
    while i < len(L) and L[i].get('hy'): out.append(clean(L[i]['la'])); i += 1
    return out
def respace(v, line):
    """the syllables of a score spaced as the words of the line are (a bar that falls inside a word leaves the word whole)"""
    W1 = [nz(w) for w in line.replace(' / ', ' ').split() if nz(w)]; out = ''; w = pos = 0; bars = ''
    for t, n in G.SY.findall(v):
        t = re.sub(r'\d+\.', '', t); L = nz(t)
        if not L: bars += '(%s)' % n; continue
        if pos == 0: out += ''.join(' ' + b for b in re.findall(r'\([^()]*\)', bars)) + ' '
        else: out += bars
        bars = ''; out += t.strip() + '(%s)' % n; pos += len(L); assert pos <= len(W1[w]), (t, W1[w])
        if pos == len(W1[w]): w += 1; pos = 0
    assert w == len(W1), (w, len(W1)); return out + ''.join(' ' + b for b in re.findall(r'\([^()]*\)', bars))
if sys.argv[1] == 'plan':
    P = []
    for r, p, i, m, f in HYM:
        S = strophes(r, p, f); br = lambda t: re.sub(r'\s*/\s*', '<br>', t); P.append(dict(rite=r, part=p, id=i, mode=m, g=G.body(i), first=br(S[0]), S=[br(x) for x in S]))
    json.dump(P, open('/tmp/loch_plan.json', 'w'), ensure_ascii=False); print([(x['id'], len(x['S'])) for x in P])
else:
    SC, T, NO, n = {}, {}, [], 0
    from match import O
    MODE = {v[0]: v[1] for v in O.values() if isinstance(v, list) and len(v) > 1}
    def put(key, mode, v):
        x = SC.setdefault(key, dict(mode=str(mode), src='', v=[]))
        if v not in x['v']: x['v'].append(v)
        return '%s.%d' % (key, x['v'].index(v))
    for r, p, f, i, m, end in ONE:
        l = next(l for l in LN[r][p] if clean(l['la']).startswith(f) and l['k'] in 'TP'); g = G.body(i); g = g.replace('cœ(', 'cæ(') if i == '18456' else g; k = nz(G.SP(nz(clean(l['la'])))); q = G.cut(g, k, 0, bool(end))
        if not q: print('NOT THE SAME WORDS', r, p, f, i, '\n  ', k, '\n  ', G.letters(re.sub(r'\([^()]*\)', '', g))[:600]); continue
        h = MODE.get(i, m); T['%s|%s|%s' % (r, p, nz(clean(l['la'])))] = put('lod' + re.sub(r'\W', '', i), h, lay(re.sub(r'(ex\([^()]*\))sí', r'\1í', re.sub(r'\*\s*\(', '(', G.clef(g) + ' ' + q[0])), l['la'])); n += 1
    # the Adoro te: the score has every strophe under its own notes (the lines are not all of one length)
    g = G.body('op-hy-adoro-te').replace('Pel(g)li(', 'Pe(g)li('); am = re.search(r'A\(([^()]*)\)men\.\(([^()]*)\)', g); S = list(G.SY.finditer(g)); at = 0
    for x in strophes('mane', 'mis', 'Adóro te'):
        k = nz(x); q = None; a = re.sub('amen$', '', k)
        for st in range(at, len(S)):
            if G.letters(S[st][1])[:1] == a[:1]:
                q = G.cut(g, a, st, False)
                if q: break
        if not q: print('Adoro te, not the same words:', x[:60]); continue
        at = q[1]
        v = lay(G.clef(g) + respace(q[0], a and re.sub(r' Amen\.$', '', x)), re.sub(r' Amen\.$', '', x))
        if k != a: v = re.sub(r'\s*\(::\)\s*$', '', v) + ' (::) A(%s)men.(%s) (::)' % am.groups()
        T['mane|mis|' + k] = put('lodhyadorote', '5', v); n += 1
    TD = json.load(open(W + 'data/rites/chant.json'))['td13']; cl = re.match(r'\([cf]b?\d\)', TD['v'][0])[0]; strip = lambda v: nz(re.sub(r'<[^>]*>', '', re.sub(r'\([^()]*\)', '', v))); on = False
    for l in LN['mane']['mis']:
        if l['k'] == 'R': on = 'Te Deum' in l.get('sh', '')
        if on and l['k'] == 'T' and l.get('ve'):
            k = nz(clean(l['la'])); v = [x for x in TD['v'] if strip(x) == k]
            if not v: print('td?', l['la']); continue
            v = v[0] if v[0][:2] in ('(c', '(f') else cl + ' ' + v[0]; T['mane|mis|%s' % k] = put('lodtd13', TD['mode'], lay(v, l['la'])); n += 1
    for x in json.load(open('/tmp/loch_set.json')):
        for s, v in zip(x['S'], x['v']):
            am = s.rstrip().endswith('Amen.'); k = nz(s)
            if am and x['amen']: v = re.sub(r'\s*\(::\)\s*$', '', v) + ' (::) A(%s)men.(%s) (::)' % tuple(x['amen'])
            elif am: NO.append('%s|%s' % (x['rite'], x['part'])); k = re.sub('amen$', '', k)
            T['%s|%s|%s' % (x['rite'], x['part'], k)] = put('lodhy' + re.sub(r'\W', '', x['id']), x['mode'], re.sub(r'\s+', ' ', v)); n += 1
    json.dump(dict(scores=SC, lines=T, noamen=NO), open(W + 'tools/rites/daily_notes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(n, 'lines', len(T), 'scores', len(SC), 'no amen', NO, {k: v['mode'] for k, v in SC.items()})
