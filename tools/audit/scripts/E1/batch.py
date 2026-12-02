#!/usr/bin/env python3
"""batch.py N [--keys k1,k2] : write the next N ready DM prayers (in data order) as entries in tools/audit/fixes/E1.json.
Ready = review.json with no flag left after the OCR fix table, whitelist and the page-distance test for 'alts'.
'old' = the simulated state with every fixes file incl. E1.json (state.py ZZZ -> /tmp/E1/stateZ)."""
import json, re, sys, os, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import FULL, ltype
REPO = '/home/claude/dominican-liturgy'; FX = REPO + '/tools/audit/fixes/E1.json'; SZ = '/tmp/E1/stateZ/'
# OCR damage (or the 1959 Missal's own misprints: RULINGS 'correct obvious spelling typos'), each seen in context or on the scan
FIX0 = [(r'\bhaying\b', 'having'), (r'\bdeferice\b', 'defense'), (r'\bdjvine\b', 'divine'), (r'\bioys\b', 'joys'),
       (r'\bnranifold\b', 'manifold'), (r'\bRe- deemer\b', 'Redeemer'), (r'\bbespeech\b', 'beseech'), (r'\bbesech\b', 'beseech'),
       (r'\bbeesech\b', 'beseech'), (r'\bccnfirm\b', 'confirm'), (r'\bSancify\b', 'Sanctify'), (r'\bselfdenial\b', 'self-denial'),
       (r'\beficourages\b', 'encourages'), (r'\bOnlybegotten\b', 'Only-begotten'), (r'\bmarytrdom\b', 'martyrdom'),
       (r'\bi mmeasurable\b', 'immeasurable'), (r'\bshali\b', 'shall'), (r'\bLerd\b', 'Lord'), (r'\bwonderfuly\b', 'wonderfully'),
       (r'\bwisdgm\b', 'wisdom'), (r'\bCpril\b', 'Cyril'), (r'\bstrenghened\b', 'strengthened'), (r'show: fortli\b', 'show forth'),
       (r'\bspirtual\b', 'spiritual'), (r'\bsactifices\b', 'sacrifices'), (r'\bneverfailing\b', 'never-failing'),
       (r'\bfreshblown\b', 'fresh-blown'), (r'\bourLord\b', 'our Lord'), (r'\bO\.(?= [A-Z])', 'O'), (r'\bO\.(?=[A-Z])', 'O '),
       (r'\b(by|in|of|the|to|and|with|for|our|a|an|on|at|almighty)\.(?= )', r'\1'),
       (r'\b(the|of|our|in|to|be|this|on|that)[:;](?= [a-zA-Z])', r'\1'), (r'\bthe,(?= [a-z])', 'the'),
       (r"\btreading' steadfastly", 'treading steadfastly'), (r'\bN\. (?=Your\b)', 'N., '), (r"'N\b", 'N'), (r'\bN and N\b\.?', 'N. and N.'), (r'\bworld: is the author', 'world is the author'), (r'\bcelebration: of this', 'celebration of this'), (r'\bwe: humbly', 'we humbly'),
       (r'\boffer: ings\b', 'offerings'), (r'\bobtain: the\b', 'obtain the'), (r'\blook: down\b', 'look down'), (r'\bestablish: peace', 'establish peace'),
       (r'\bpledge: of\b', 'pledge of'), (r'\bmade: sharers', 'made sharers'), (r'\bwere: pleased', 'were pleased'), (r'\bhopes: of deliverance', 'hopes of deliverance'),
       (r'\bmy: prayer', 'my prayer'), (r'\benable: us\b', 'enable us'), (r'\bperfect: us\b', 'perfect us'), (r'\bGod-; head,', 'Godhead,'),
       (r'\bheaven: the soul', 'heaven the soul'), (r'\bGraciously: hear', 'Graciously hear'), (r'\bblessed: Louis', 'blessed Louis'),
       (r'\bO- Lord\b', 'O Lord'), (r'\bever- lasting\b', 'everlasting'), (r'\bbe- seech\b', 'beseech'), (r'\bpray- You\b', 'pray You'),
       (r'\bcondi- tion\b', 'condition'), (r'\bthe- spotless\b', 'the spotless'), (r'\binterceding- merits\b', 'interceding merits'), (r'\biis:', 'ills:'), (r'\bmartyrs N\. and N\. may\b', 'martyrs N. and N.; may'),
       (r'\bblessed N as\b', 'blessed N., as'), (r'\bservant N (whom|for|which)\b', r'servant N. \1'), (r'\babbot N (commend|so|we)\b', r'abbot N., \1'), (r"\bprayers' of\b", 'prayers of'), (r"\s'(?=[A-Z])", ' '), (r'\s+([,;:.!?])', r'\1')]
FIX = [x for x in FIX0 if x[0] != r'\bN\. (?=Your\b)'] + [(r'\bN\. (?=Your\b)', 'N., ')]
OK_UNK = set('bounties leadership solely worshipful illumine transform betoken unfettered promote thraldom Christendom unwonted insight honors dutiful repel powerless housed consoling proffered benefactor conciliation enheartened schooled welded chances thankfulness harassed enabling solidly revering chiefly bestowing unstinted ravages fealty unworthiness precincts protections bedewed unscathed nourishes clerks smiles sinlessness expounding loftiest guardianship peak conduce guardians beatitude bedeck arena unborn enkindling languid blissful sonship undying predisposing unveiling ensure therefrom lacked efficacious dauntless object ennobled empowered showered loyally omnipotence spurn longings falter fruition prerogative blandishments rightful joyously levies deathbonds enticements participators apostolate marvelously assiduous never-waning solicitously persist peacemaker hailed hailing horrors harass unhurt predestined singled lacks spur unloose lovingkindness accrue encompassing increasingly tranquility emptiness never-failing fresh-blown Only-begotten self-denial'.split())
LAB = re.compile(r'^(?:Collect|Secret|Postcommunion|Prayer(?: over the People)?)\s*[.:,]\s*')
PFIX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pfix.json')))   # marks checked on the scan (semis.py mosaics)
def clean(t, i=None):
    t = LAB.sub('', t)
    for a, b_ in PFIX.get(str(i), []): t = t.replace(a, b_, 1) if t.count(a) == 1 else t
    for a, b in FIX: t = re.sub(a, b, t)
    return re.sub(r'\s+', ' ', t).strip()
def ready(k, r, med):
    fl = []
    for f in r['flags']:
        if f.startswith('unk:'):
            ws = [re.sub(r'[^A-Za-z-]', '', w) for w in f[4:].split(',')]
            bad = [w for w in ws if w and w not in OK_UNK and clean(w) == w and not any(re.fullmatch(a.strip(r'\b'), w) for a, _ in FIX)]
            if bad: fl.append('unk:' + ','.join(bad))
        elif f.startswith('alts'):
            if not med or abs(r['p'] - med) > 6: fl.append(f)
        else: fl.append(f)
    return fl
def load(fn): return json.load(open(FX)) if os.path.exists(FX) else []
def stateZ():
    subprocess.run(['python3', os.path.dirname(os.path.abspath(__file__)) + '/state.py', 'ZZZ'], capture_output=True,
                   env=dict(os.environ, E1STATE=SZ))
def get(fn, path):
    v = json.load(open(SZ + fn + '.json', encoding='utf8'))
    for p in path: v = v[p]
    return v
if __name__ == '__main__':
    N = int(sys.argv[1])
    R = json.load(open('/tmp/E1/review.json'))
    pages = collections.defaultdict(list)
    for k, r in R.items(): pages[k.rsplit('|', 1)[0]].append(r['p'])
    med = {m: sorted(p)[len(p) // 2] for m, p in pages.items()}
    E = load(FX); done = {(e['file'], json.dumps(e['path'])) for e in E}
    os.makedirs(SZ, exist_ok=True); stateZ()
    files = {'orations': 'data/orations.js', 'memoriae': 'data/memoriae.js', 'addiv': 'data/addiv.js'}
    n = 0; out = []; pending = {}
    for k, r in R.items():
        if n >= N: break
        file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1)
        if ready(k, r, med.get(k.rsplit('|', 1)[0])): continue
        new = clean(r['new'], r['i']); fn = files[file]
        src = f"St Dominic Missal 1959, pdf p. {r['p'] + 1}"
        why = "1959 English verbatim (Latin printed beside it = this prayer's Latin, word for word); conclusion written out in the site's form"
        if file == 'addiv':
            base = ['sets', mk, f]; x = get('addiv', base)
            t, same, _ = ltype(x['la'] + ' ' + x['lc'])
            m = None
            for mm in re.finditer(r'(?P<mark>[;:,.]?)\s*(?:[Tt]hrough|[Ww]ho (?:live|lives))\b', new): m = mm
            body = new[:m.start()].rstrip(' ;:,.') if m else new
            ec = FULL.get(t); ec = ec[0].upper() + ec[1:] if ec else x.get('ec')
            if same and ec: ec = ec.replace('unity of the Holy', 'unity of the same Holy')
            items = [(base + ['en'], body, x['en']), (base + ['ec'], ec, x.get('ec')), (base + ['s'], 'dm', x.get('s'))]
        else:
            v = get(file, [mk]); items = [([mk, f, 1], new, v[f][1])]
            es = v.get('en_src')
            if es is None and (fn, mk) in pending:
                pending[(fn, mk)]['new'][f] = 'dm'
            elif es is None: items.append(([mk, 'en_src'], {f: 'dm'}, None))
            else: items.append(([mk, 'en_src', f], 'dm', es.get(f, None)))
        wrote = False
        for path, val, old in items:
            if (fn, json.dumps(path)) in done or val == old: continue
            e = {'file': fn, 'path': path, 'old': old, 'new': val, 'src': src, 'why': why if path[-1] in (1, 'en') else 'label: St Dominic Missal 1959'}
            if old is None: e['op'] = 'add'
            out.append(e); wrote = True
            # a new en_src dict must chain: later fields of the same Mass are added to it
            if path[-1] == 'en_src': pending[(fn, mk)] = e
        if wrote: n += 1
        # mark this prayer done so a second run skips it
    E += out
    json.dump(E, open(FX, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('prayers', n, 'entries', len(out), 'total entries', len(E))
