"""chant_rec.py: the chant of the receptions and elections (receptions.py, elections.py), added to the scores of chant.py. 22 Dec 2026.
The scores the books print are in chant_rec.txt. The versicles and prayers of a solemn reception have no notes on their own pages: they are set here to the tones the Processionarium prints for them, by the same rules as the
processions (tools/proc/gen_tones.js): the versicle (1913, pp. 395-396): tenor, the syllables after the last accent a third lower; one that ends in a one-syllable word (the book marks it with a colon: "sperántem in te :") goes as the
example "Angelis suis Deus mandávit de te" (p. 396); the prayer (1913, pp. 407-408): at the flexa (†) the syllables after the last accent a third lower, at the colon two syllables before the last accent (three if the third belongs to
a dactyl) step down to it, the ending with its flexa, Amen g h.
A line with tone='v' or 'p' gets its notes here (key rect...). The syllables come from tones_rec.json (written by "python3 tools/rites/chant_rec.py", which needs node; build.py does not)."""
import json, os, re, subprocess
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, 'tones_rec.json')
CH = {}
for _l in open(os.path.join(D, 'chant_rec.txt'), encoding='utf-8'):
    _l = _l.rstrip('\n')
    if not _l or _l[0] == '#': continue
    if _l[0] == '=': _k, _m, _s = [x.strip() for x in _l[1:].split('|')]; CH[_k] = dict(mode=_m, src=_s, v=[])
    else: CH[_k]['v'].append(_l)
VT = 'The tone for versicles in the Processionarium of 1913, pp. 395–396, set to these words'
PT = 'The tone for prayers in the Processionarium of 1913, pp. 407–408, set to these words'
SYL = json.load(open(J, encoding='utf-8')) if os.path.exists(J) else {}
KEYS = {}; NEED = []
def plain(s): return re.sub(r'\s+', ' ', re.sub(r'\[\+|\]', '', s)).strip()
def syl(t):
    if t not in SYL: NEED.append(t); return [['x', 1, 1, 0]]
    return SYL[t]
def render(s, n): return ''.join('%s(%s)%s' % (x[0], n[i], ' ' if x[2] else '') for i, x in enumerate(s)).strip()
def acc(s): a = [i for i, x in enumerate(s) if x[1]]; return a[-1] if a else max(0, len(s) - 2)
def flex(t): s = syl(t); a = acc(s); return render(s, ['f' if i > a else 'h' for i in range(len(s))])
def metrum(t, a=None):
    s = syl(t); A = acc(s) if a is None else len(s) - 1; k = 2
    if a is None and A >= 4 and not s[A - 3][1] and s[A - 4][1] and s[A - 4][3] == s[A - 3][3] == s[A - 2][3]: k = 3
    return render(s, ['h' if i >= A else 'f' if i == A - 1 else 'g' if i >= A - k else 'h' for i in range(len(s))])
def versicle(t, r):
    if t == 'Et cum spíritu tuo.': return '(f3) <sp>R/</sp>. Et(g) cum(g) spí(g)ri(g)tu(g) tu(g)o.(h) (::)'
    s = syl(t); return '(f3) <sp>%s/</sp>. ' % r + (metrum(t, 1) if len(s) > 2 and s[-1][3] != s[-2][3] else flex(t)) + ' (::)'
def prayer(t):
    out = '(f3) '; m = re.match(r'^(.*?)(:|\.) (Per (?:eúmdem )?Christum Dóminum nostrum\.)$', t); assert m, t
    body = m.group(1) + m.group(2)
    for q in re.findall(r'[^†:]+(?:†|:|\.$)', body):
        q = q.strip(); out += (flex(q[:-1].strip()) if q[-1] == '†' else metrum(q)) + ' (:) '
    return out + flex(m.group(3)) + ' (::)'
def key(t, kind):
    if (t, kind) not in KEYS:
        n = 'rect%d' % (len(KEYS) + 1); KEYS[(t, kind)] = n
        CH[n] = dict(mode='', src=VT if kind in 'VR' else PT, plain=1, v=[versicle(t, kind) if kind in 'VR' else prayer(t) if kind == 'p' else '(f3) O(h)ré(h)mus.(f) (::)' if kind == 'o' else '(f3) <sp>R/</sp>. A(g)men.(h) (::)'])
    return KEYS[(t, kind)] + '.0'
CASE = re.compile(r'\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]')
def cases(l, sw):
    """a line to be sung whose words change with a setting: one line for each wording"""
    ids = {m[0] for m in CASE.findall(l['la'])}
    if not ids: return [l]
    assert len(ids) == 1; s = ids.pop(); by = {}
    for v in [x[0] for x in [q for q in sw if q['id'] == s][0]['vals']]:
        f = lambda t: CASE.sub(lambda m: m.group(3) if m.group(1) != s or v in m.group(2).split(',') else '', t); by.setdefault((f(l['la']), f(l['en'])), []).append(v)
    out = []
    for (la, en), vs in by.items(): c = '%s=%s' % (s, ','.join(vs)); out.append(dict(l, la=la, en=en, **{'if': l['if'] + '&' + c if l.get('if') else c}))
    return out
def tones(rite):
    for e in rite['editions'].values():
        for p in e['parts']:
            q = []
            for l in p['lines']: q += cases(l, rite['sw']) if l.get('tone') else [l]
            for i, l in enumerate(q):
                t = l.get('tone')
                if not t: continue
                l['g'] = key(plain(l['la']), t if t == 'p' else 'R' if l['k'] == 'A' else 'V')
                if t == 'p':
                    j = i - 1
                    while j >= 0 and q[j].get('tone') == 'p': j -= 1
                    if q[j]['k'] == 'O': q[j]['g'] = key('Orémus.', 'o')
                    j = i + 1
                    while j < len(q) and q[j].get('tone') == 'p': j += 1
                    if j < len(q) and q[j]['la'] == 'Amen.': q[j]['g'] = key('Amen.', 'a')
            for l in q: l.pop('tone', None)
            p['lines'] = q
if __name__ == '__main__':
    import copy, receptions, elections
    R = [copy.deepcopy(r) for r in receptions.RITES + elections.RITES]
    for r in R: tones(r)
    T = sorted(set(NEED)); node = next((x for x in ('/opt/node22/bin/node', '/usr/bin/node') if os.path.exists(x)), 'node')
    if T: SYL.update(json.loads(subprocess.run([node, os.path.join(D, 'tones_rec.js')], input=json.dumps(T), capture_output=True, text=True, check=True).stdout))
    json.dump(SYL, open(J, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(len(T), 'new texts,', len(SYL), 'in all')
