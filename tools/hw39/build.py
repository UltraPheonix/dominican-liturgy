"""Holy Week as printed, transcribed: hw39/<day>.src -> site/data/holyweek_text.js
Each block keeps the book's words and its spelling (j). The Hours of Maundy Thursday from the Triduum O.P. 1927 stand in a file of
their own, data/holyweek_ten.js: the page shows Tenebræ from the Office itself (js/app.js drawTen); the printed books take these."""
from sung import mark
from ends import ends
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.environ.get('SITE', os.path.join(HERE, '..', '..'))

def latin_i(s):          # (the Missal's j stays, as in the Office and under the notes: 26 Dec 2026)
    return s

def curly(s):
    s = re.sub(r'"([^"]*)"', '\u201c\\1\u201d', s)
    s = re.sub(r"(^|[\s\u201c(])'", '\\1\u2018', s)
    return s.replace("'", '\u2019')

def speakers(s):
    # Passion speaker marks: ✠ (Christ), C (Chronista), S (Synagoga), * (the pause before Mane autem facto)
    s = re.sub(r'(?<![{\w])([CS✠*])(?=\s)', r'{\1}', s)
    return s

def readsrc(path):
    out, base, hold = [], 0, None
    for raw in open(path, encoding='utf8').read().split('\n'):
        if raw.startswith('INC: '):
            out += readsrc(os.path.join(HERE, raw[5:].strip() + '.src'))
        # the restored Holy Week, where it is that of 1939: "FROM: <file>" or "FROM: <file> @ <from this line> @ <to this line, not taken>", then, on what
        # has been taken last, "DROP: <regex>" (a line and its English), "SUB: a => b", "BEFORE: <regex>" ... "END" (lines put in before that one)
        elif raw.startswith('FROM: '):
            q = [x.strip() for x in raw[6:].split(' @ ')]; L = open(os.path.join(HERE, q[0] + '.src'), encoding='utf8').read().split('\n'); base = len(out)
            a = next((k for k, x in enumerate(L) if re.search(q[1], x)), None) if len(q) > 1 else 0
            b = next((k for k, x in enumerate(L) if a is not None and k > a and re.search(q[2], x)), None) if len(q) > 2 else len(L)
            if a is None or b is None: raise SystemExit('not found: ' + raw)
            out += L[a:b]
        elif raw.startswith('DROP: '):
            q, n, i = re.compile(raw[6:]), 0, base
            while i < len(out):
                if q.search(out[i]):
                    n += 1; del out[i]
                    while i < len(out) and out[i].startswith(' = '): del out[i]
                else: i += 1
            if not n: raise SystemExit('nothing to drop: ' + raw)
        elif raw.startswith('SUB: '):
            a, b = raw[5:].split(' => '); k = [i for i, x in enumerate(out) if i >= base and a in x]
            if len(k) != 1: raise SystemExit('%d places: %s' % (len(k), raw))
            out[k[0]] = out[k[0]].replace(a, b)
        elif raw.startswith('BEFORE: '):
            k = [i for i, x in enumerate(out) if i >= base and re.search(raw[8:], x)]
            if len(k) != 1: raise SystemExit('%d places: %s' % (len(k), raw))
            hold = (k[0], len(out))
        elif raw == 'END' and hold:
            new = out[hold[1]:]; del out[hold[1]:]; out[hold[0]:hold[0]] = new; hold = None
        else:
            out.append(raw)
    return out

def parse(path, lang_i=True):
    lines = readsrc(path)
    out, stack = [], []
    cur = None
    def target():
        return stack[-1]['blocks'] if stack else (out[-1]['blocks'] if out else None)
    for raw in lines:
        if not raw.strip() or raw.startswith('#'):
            continue
        if raw.startswith(' = '):
            cur['en'] = curly(raw[3:].strip()); continue
        tag, _, body = raw.partition(': ') if not raw.startswith(('==', 'F/')) else (raw[:2], '', raw[2:].strip())
        if tag == '==':
            la, en = [x.strip() for x in body.split('|')]
            out.append({'la': latin_i(la), 'en': en, 'blocks': []}); cur = None; continue
        if tag == 'S':
            out[-1]['src'] = body.strip(); continue
        if tag == 'F/':
            stack.pop(); continue
        if tag == 'F':
            la, en = [x.strip() for x in body.split('|')]
            f = {'t': 'F', 'la': latin_i(la), 'en': en, 'blocks': []}
            target().append(f); stack.append(f); continue
        if tag == 'X':
            for x in body.split(','): target().append({'t': 'X', 'x': x.strip()})
            continue
        if tag == 'G':
            gid, _, lab = body.partition('|'); gid = gid.strip()
            if os.path.exists(os.path.join(SITE, 'gabc', gid + '.gabc')):
                b = {'t': 'G', 'id': gid}
                if lab.strip(): b['n'] = latin_i(lab.strip())   # the labels quote Latin: site style i, as the text
                target().append(b)
            continue
        if tag == 'C':
            c, _, lab = body.partition('|'); p, i = c.split(); b = {'t': 'C', 'p': p, 'i': int(i)}
            if lab.strip(): b['n'] = lab.strip()
            target().append(b); continue
        if tag == 'P7':            # the psalms named, each in a fold of its own, on the page (js/app.js psalms7; data/rites/psalms.json)
            target().append({'t': 'P7', 'n': [int(x) for x in body.split()]}); continue
        if tag == 'P':
            la = open(os.path.join(HERE, body + '_parts.txt'), encoding='utf8').read().strip().split('\n\n')
            en = open(os.path.join(HERE, body + '_en.txt'), encoding='utf8').read().strip().split('\n\n')
            assert len(la) == len(en), (body, len(la), len(en))
            code = {'passio': 'mt', 'marcus': 'mc', 'lucas': 'lc', 'joannes': 'jo'}.get(body.replace('59', ''))
            off = {'passio59': 6, 'marcus59': 6, 'lucas59': 7}.get(body, 0)      # (the shorter Passions of the restored Holy Week: mk59.py)
            has = lambda i: bool(i) and os.path.exists(os.path.join(SITE, 'gabc', i + '.gabc'))
            # Each Passion block carries "pp": the page shows the chant, the English under it, and the Missal's Latin
            # only on request (js/app.js hwBlocks). The title, sung (op-passio-<code>-00, Proc. pp. 435-436), goes
            # above the Missal's title line; St John (Good Friday) has none ("sine ullo prorsus titulo", M39 p. 168).
            tid = 'op-passio-%s-00' % code if code else None
            if has(tid):
                bl = target()
                for i in range(len(bl) - 1, -1, -1):
                    if bl[i]['t'] == 'T' and 'ssio D' in bl[i]['la']:
                        bl[i]['pp'] = 'title'; bl.insert(i, {'t': 'G', 'id': tid, 'pp': 1}); break
            RUB = re.compile(r'\s*\{?Hic pausatur aliquantulum, et genuflectitur\.\}?\s*')
            lam = False
            for k, (a, b) in enumerate(zip(la, en)):
                a = speakers(a); b = curly(speakers(b))
                if k == 0 or a.startswith('ALTERA'): a = '^' + a
                # the paragraph sung in the Dominican Passion tones (tools/passion/gen_passion.js), above its text;
                # the rubric "Hic pausatur ..." in red between the two chants it divides (NN and NN-b)
                gid = 'op-passio-%s-%02d' % (code, k + 1 + off) if code else None
                g59 = 'op-passio-%s59-%02d' % (code, k + 1) if off else None
                pla = RUB.split(a)
                if len(pla) == 2:
                    b = re.sub(r'\s*\{Here a short pause is made, and all genuflect\.\}', '', b)
                    m = re.search(r'gave up (the ghost|His spirit)\.', b)
                    pen = [b[:m.end()].strip(), b[m.end():].strip()]
                else:
                    pla, pen = [a], [b]
                for j, (pa, pe) in enumerate(zip(pla, pen)):
                    if j: target().append({'t': 'R', 'la': 'Hic genuflectitur et pausatur aliquantulum.' if off or '_59' in path else 'Hic pausatur aliquantulum, et genuflectitur.',
                                           'en': 'Here a short pause is made, and all genuflect.'})
                    if not pa.strip(): continue
                    if j and not pe.startswith('{'): pe = '{C} ' + pe      # after the pause the Chronista goes on
                    cid = (gid + '-b') if (j and gid) else gid
                    if g59 and has(g59 + ('-b' if j else '')): cid = g59 + ('-b' if j else '')
                    if has(cid):
                        g = {'t': 'G', 'id': cid, 'pp': 1}
                        # the paragraph with the book's second printed form of Eli / Eloi ("Vel", Proc. p. 438; Q12)
                        if has(cid + '-vel'): g['alt'] = cid + '-vel'
                        # where the ending in the Lamentation tone begins (Proc. p. 440)
                        if not lam and '(c4)' in open(os.path.join(SITE, 'gabc', cid + '.gabc'), encoding='utf8').read():
                            lam = True
                            first = re.search(r'\b([A-ZÆ]{2,})(\s+\S+){0,3}', pa)
                            w = first.group(0).capitalize() if first else ''
                            g['n'] = ('In tono Lamentationis (Proc. p. 440)' if body == 'passio' else
                                      'From \u201c%s\u201d: in tono Lamentationis (Proc. p. 440), adapted' % latin_i(w))
                        target().append(g)
                    target().append({'t': 'T', 'la': latin_i(pa.strip()), 'en': pe, 'pp': 1})
            continue
        if tag in ('H', 'I', 'L', 'R', 'T'):
            cur = {'t': tag, 'la': latin_i(body.strip())}
            target().append(cur); continue
        raise SystemExit('bad line: ' + raw)
    return out

# chants that the book gives without a line of text of their own (the antiphons of the washing of the feet and of the altars): their English under the notes (chant_en.json:
# the Office's own, the Douay-Rheims where the words are Scripture)
CHEN = json.load(open(os.path.join(HERE, 'chant_en.json'), encoding='utf8'))
def words(i):
    b = open(os.path.join(SITE, 'gabc', i + '.gabc'), encoding='utf8').read().partition('%%')[2]
    b = re.sub(r"<sp>'?(ae|oe)</sp>", lambda m: {'ae': 'ǽ' if "'" in m[0] else 'æ', 'oe': 'œ'}[m[1]], b)
    b = re.sub(r'\([^)]*\)', '', b).replace('<sp>V/</sp>.', '{℣.}').replace('<sp>R/</sp>.', '{℟.}')
    return re.sub(r'\s+', ' ', re.sub(r'<v>.*?</v>|<[^>]+>', '', b)).strip()
def english(B):
    i = 0
    while i < len(B):
        b = B[i]
        if b.get('blocks'): english(b['blocks'])
        elif b['t'] == 'G' and b['id'] in CHEN and not any(x['t'] == 'T' and words(b['id'])[:18].lower() == x['la'].replace('^', '')[:18].lower() for x in B[max(0, i - 2):i + 3]):
            B.insert(i + 1, {'t': 'T', 'la': words(b['id']), 'en': CHEN[b['id']]}); i += 1
        i += 1
def check(blocks, where=''):
    for b in blocks:
        if b.get('blocks'): check(b['blocks'], where); continue
        if b['t'] in ('H', 'I', 'L', 'R', 'T') and not b.get('en'):
            raise SystemExit('no English: ' + b['la'][:60])
        for k in ('la', 'en'):
            v = b.get(k, '')
            if v.count('{') != v.count('}') or v.count('*') % 2 and b['t'] == 'R':
                raise SystemExit('unbalanced markup: ' + v[:80])

PAGES = {'Quad6': '137–146', 'Quad6m': '146–148', 'Quad6t': '148–154', 'Quad6w': '154–160', 'Quad6h': '160–166', 'Quad6f': '166–179', 'Quad6s': '179–191'}
PAGES59 = {'Quad6': '280–303', 'Quad6h': '332–350', 'Quad6m': '304–307', 'Quad6t': '307–317', 'Quad6w': '317–331'}
PAGES65 = {'Quad6': '103–108', 'Quad6m': '110–111', 'Quad6t': '111–114', 'Quad6w': '114–118', 'Quad6h': '119–124', 'Quad6f': '125–138', 'Quad6s': '139–165'}
LOG = []
_m = open(os.path.join(SITE, 'data/masses.js'), encoding='utf8').read(); _m = json.loads(_m[_m.index('{'):_m.rindex('}') + 1])
PARTS = {k: {p: [str(x['id'] if isinstance(x, dict) else x) for x in v] for p, v in (_m['masses'][k].get('parts') or {}).items()} for k in PAGES}
data = {'1939': {}}
data['1959'] = {}
for rite, suf in (('1939', ''), ('1959', '_59')):
  for day in ['Quad6', 'Quad6m', 'Quad6t', 'Quad6w', 'Quad6h', 'Quad6f', 'Quad6s']:
    p = os.path.join(HERE, day + suf + '.src')
    if os.path.exists(p):
        secs = parse(p)
        for s in secs: check(s['blocks'])
        for s in secs: english(s['blocks'])
        for s in secs: ends(s['blocks'])   # (the endings of the prayers in full: ends.py)
        for s in secs: mark(s['blocks'], os.path.join(SITE, 'gabc'), PARTS.get(day), LOG)   # (nothing twice on the page: sung.py)
        first = next((x for x in secs if not x.get('src')), secs[0])
        if rite == '1939': first['src'] = 'Missale Ordinis Prædicatorum (1939), pp. ' + PAGES[day]
        else: first['src'] = 'St Dominic Missal (1959), pp. ' + PAGES59[day] + '; Missale O.P. (1965), pp. ' + PAGES65[day]
        data[rite][day] = secs
HOURS = re.compile(r'^Ad (Matutinum|Laudes|Horas|Completorium)')
T = data['1939']['Quad6h']; k = [i for i, s in enumerate(T) if not HOURS.match(s['la'])]
pre, mid, post = T[:k[0]], T[k[0]:k[-1] + 1], T[k[-1] + 1:]
assert all(not HOURS.match(s['la']) for s in mid) and pre and post
data['1939']['Quad6h'] = mid
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
open(os.path.join(SITE, 'data/holyweek_text.js'), 'w', encoding='utf8').write(
    '// Holy Week transcribed as printed: Missale O.P. (1939), the endings of the prayers in full (tools/hw39/ends.py). Built by tools/hw39/build.py.\n'
    'window.HW_TEXT = ' + js(data) + ';\n')
open(os.path.join(SITE, 'data/holyweek_ten.js'), 'w', encoding='utf8').write(
    '// Maundy Thursday: Matins, Lauds, the little Hours and Compline as the Ecclesiasticum Officium O.P. Triduo ante Pascha (1927) prints them,\n'
    '// for the printed books (js/booklet.js, js/hwset.js); after data/holyweek_text.js. Built by tools/hw39/build.py.\n'
    'HW_TEXT["1939"].Quad6h = ' + js(pre) + '.concat(HW_TEXT["1939"].Quad6h, ' + js(post) + ');\n')
print({r: {d: sum(len(s['blocks']) for s in v) for d, v in data[r].items()} for r in data})
for g, r in LOG: print('  score', g, 'spells otherwise', r)
