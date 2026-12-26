"""The Passions sung in English (BETA, for practice): split the English GABC settings into paragraph files for the
Holy Week page, behind the Latin | English switch (js/app.js hwPassEn). Sources (tools/passion/en_src):
  Matthew, Luke: Joseph's settings on the Dominican Passion tones (GABC from Word, 3 Dec 2026);
  Luke (for now) and John: Fr Innocent Smith, O.P., GradualeOP (github.com/innocentop/GradualeOP), passion_according_to_john_op.gabc
        (2019), without its closing "The Gospel of the Lord" (not in the 1939 rite).
Writes gabc/op-passio-en-{mt,lc,jo}-NN.gabc and data/passion_en.js. usage: python3 tools/passion/en_import.py"""
import re, json, os

SRC = {'mt': ('tools/passion/en_src/matthew_joseph.gabc.txt', 'Joseph Campione, after the Dominican Passion tones (Processionarium O.P. 1913, pp. 435-440)'),
       # Joseph's Luke (en_src/luke_joseph.gabc.txt) is notated only at the start; Smith's complete Luke until it is finished (Joseph, 3 Dec)
       'lc': ('tools/passion/en_src/luke_smith.gabc', 'Fr Innocent Smith, O.P., GradualeOP, after the Dominican Passion tones'),
       'jo': ('tools/passion/en_src/john_smith.gabc', 'Fr Innocent Smith, O.P., GradualeOP (2019), after the Dominican Passion tones')}
LABEL = {'N': 'c.', 'S': 's.', 'C': 'c.', 'J': None, 'Cr': 's.'}   # Cr (Smith: the crowd) = s., as the Latin       # J (Jesus) and the cross: ✠, as in the Latin
MAX = 3000

def norm(body):
    b = body.replace('\r', '')
    b = re.sub(r'<b>\s*<c>\s*<v>\\grecross</v>\s*</c>\s*</b>', '✠', b)
    b = re.sub(r'<v>\\grecross</v>', '✠', b)
    b = re.sub(r'<b>\s*<c>\s*([A-Z])\s*:\s*</c>\s*</b>', lambda m: '<sc>%s</sc>' % LABEL.get(m.group(1), m.group(1).lower() + '.') if LABEL.get(m.group(1), 1) else '✠', b)
    b = re.sub(r'<i>\s*([A-Z][a-z]?)\s*:\s*</i>', lambda m: '<sc>%s</sc>' % LABEL.get(m.group(1), m.group(1).lower() + '.') if LABEL.get(m.group(1), 1) else '✠', b)
    # rubrics: [<i><c>Here he pauses…</c></i>] and <alt>Here all kneel…</alt> become their own lines
    b = re.sub(r'\[\s*(?:<[^>]+>\s*)*([^\[\]<]+?)(?:\s*<[^>]+>)*\s*\]', lambda m: '\n@@RUB ' + m.group(1).strip() + '\n', b)
    b = re.sub(r'(\S*?)<alt>([^<]*)</alt>', lambda m: '\n@@RUB ' + m.group(2).strip() + '\n' + m.group(1), b)   # before its word
    b = re.sub(r'</?(?:b|c|i|v)>', '', b)                     # emphasis and colour tags of the Word export
    b = b.replace('``', '“').replace("''", '”').replace('{', '').replace('}', '')
    # Smith's line breaks that carry a bar and the next clef: "(z0::c2)" = double bar, then the crowd's clef; "(z0:c4)" = the clef of the Lamentation
    # ending. Without this the cries "Crucify him" and the ending stood in the clef c3, on wrong pitches (found 26 Dec 2026)
    b = re.sub(r'%%.*', '', b); b = re.sub(r'\(z0::([cf]\d)\)', r'(::) (\1)', b); b = re.sub(r'\(z0:([cf]\d)\)', r'(\1)', b); b = re.sub(r'\((?://|Z-?|z)\)', '', b)
    b = b.replace('this((f)', 'this(f)')                      # (Mt 26:8: the doubled bracket had swallowed the word)
    b = b.replace('fvEWDCe', 'fvEDCe')                        # (a letter too many in the Word export, Mt 26:39 "pass")
    b = re.sub(r'(?<=[ (“])`(?=[A-Z])', '‘', b)
    b = re.sub(r'(?<=[a-z.,!?;:])"', '”', b)                    # (straight closing marks)
    b = re.sub(r'\(([,;])\d\)', r'(\1)', b)                   # Dominican numbered bars -> the plain bar exsurge draws
    b = re.sub(r'\((::?)[zZ]\)', r'(\1)', b)
    b = re.sub(r'\([zZ]\)', '', b)
    return b

def split_lines(body):
    """paragraphs of chant and rubric lines, in order: [('G', text) | ('R', text)]"""
    out, cur = [], []
    def flush():
        t = ' '.join(x.strip() for x in cur if x.strip())
        if t: out.append(('G', t))
        cur.clear()
    for ln in body.split('\n'):
        s = ln.strip()
        if s.startswith('@@RUB '): flush(); out.append(('R', s[6:])); continue
        if not s: flush(); continue
        if '(' not in s and re.search(r'[A-Za-z]', re.sub(r'<sc>[^<]*</sc>|✠', '', s)): flush(); out.append(('R', s)); continue   # a line of words only = a rubric
        cur.append(s)
    flush()
    return out

def chunks(text):
    """a long paragraph is cut after a full bar (::) or (:), into pieces of at most MAX characters"""
    if len(text) <= MAX: return [text]
    parts, cur = [], ''
    for piece in re.split(r'(?<=\(::\)|\(:\) )', text):
        if cur and len(cur) + len(piece) > MAX: parts.append(cur.strip()); cur = ''
        cur += piece
    if cur.strip(): parts.append(cur.strip())
    return parts

# Slips of the pen in Joseph's Matthew, each put to the form the same ending has everywhere else in it (the source file stays as he gave it; told to him 26 Dec 2026)
SLIPS = [
  ('“E(i)ven(i) though(i)', '(c2) “E(i)ven(i) though(i)'), ('“It(i) is(i) not(i) law(i)ful', '(c2) “It(i) is(i) not(i) law(i)ful'),   # the crowd's clef was missing: the words stood a sixth too low
  ('af(h)ter(gxg)noon.(fe)', 'af(gxg)ter(f)noon.(ed)'), ('rock.(gxhvGFE)', 'rock.(gxgvFED)'), ('tomb.(gxhvGFE)', 'tomb.(gxgvFED)'), ('head.(gxgFDE)', 'head.(gxgvFED)'),
  ('to(e) them:(ed)', 'to(e) them:(ef)'), ('a(i) ri(k)ot(h)', 'a(i) ri(j)ot(h)'), ('ness(g)es?(ih)', 'ness(g)es?(ji)'), ('a(f)gainst(g) you?”(ih)', 'a(f)gainst(g) you?”(ji)'),
  ('boke(h) it', 'broke(h) it'), ('per(e)efumed(e)', 'per(e)fumed(e)')]
data, written = {}, 0
for k, (path, credit) in SRC.items():
    raw = open(path, encoding='utf-8').read()
    body = raw.split('%%', 1)[1]
    if k == 'mt':
        for a, b in SLIPS:
            assert body.count(a) == 1, (body.count(a), a); body = body.replace(a, b)
    if k == 'jo':       # Good Friday: "sine ullo prorsus titulo" (Missale O.P. 1939, p. 168)
        body, z = re.subn(r'<i>N:</i>\s*\{?The\}?\(h\) Pas\(h\)sion.*?John\.\([^)]*\)\s*\(::?z?\)\s*', '<i>N:</i> ', body, count=1, flags=re.S); assert z == 1
    if k in ('jo', 'lc'): body = re.split(r'The\(f\) Gos\s*pel\(f\)', body)[0]
    blocks, clef, n, held = [], '(c3)', 0, ''
    for kind, t in split_lines(norm(body)):
        if kind == 'R': blocks.append({'t': 'R', 'en': t}); continue
        for c in chunks(t):
            if re.fullmatch(r'\s*\(([cf]b?[1-4])\)\s*', c): clef = c.strip(); continue      # a clef alone: of what follows
            if not re.search(r'\([a-m]', c): held = c.strip() + ' '; continue                          # a letter of the voice alone, before a rubric: it goes to the words after it
            c = held + c; held = ''
            m = list(re.finditer(r'\((c[1-4]|cb[1-4]|f[1-4])\)', c))
            if not c.lstrip().startswith('(c') and not c.lstrip().startswith('(f'): c = clef + ' ' + c
            m = list(re.finditer(r'\((c[1-4]|cb[1-4]|f[1-4])\)', c))
            if m: clef = '(' + m[-1].group(1) + ')'
            c = re.sub(r'\s*\([cf]b?[1-4]\)\s*$', '', c)                                            # the clef of the next piece is written there
            if k == 'lc' and n == 1 and '<sc>' not in c: c = c.replace(') ', ') <sc>c.</sc> ', 1)           # Luke's first words after the title: the Chronista's, as in the other two
            gid = 'op-passio-en-%s-%02d' % (k, n); n += 1
            hdr = 'name:The Passion according to %s, %02d (English, beta);\ncommentary:%s;\ninitial-style:0;\n%%%%\n' % (
                {'mt': 'Matthew', 'lc': 'Luke', 'jo': 'John'}[k], n - 1, credit)
            open('gabc/%s.gabc' % gid, 'w', encoding='utf-8').write(hdr + c + '\n'); written += 1
            blocks.append({'t': 'G', 'id': gid})
    data[k] = {'src': credit, 'blocks': blocks}
    print(k, 'chant files', n, 'rubrics', sum(1 for b in blocks if b['t'] == 'R'))
# the Holy Week readings the English setting sings (lessons, Epistles, Gospels of the Mass and of the Good Friday and Holy
# Saturday lessons; not the Tenebrae lessons nor the Lord's discourse of Maundy Thursday): gabc id -> its tone
import glob
HWT = {}
for f in sorted(glob.glob('gabc/op-hw-*.gabc')):
    gid = os.path.basename(f)[:-5]
    if '-ten-' in gid or re.search(r'-s\d\d$', gid) or gid == 'op-hw-quad6h-13': continue
    m = re.search(r'office-part:\s*(Lectio|Epistola|Evangelium);', open(f, encoding='utf-8').read().split('%%')[0])
    if m: HWT[gid] = m.group(1)
print('Holy Week readings', len(HWT))
open('data/passion_en.js', 'w', encoding='utf-8').write(
    '/* The Passions sung in English (BETA, for practice), built by tools/passion/en_import.py: the paragraph files\n'
    '   gabc/op-passio-en-*.gabc in order, with the rubrics between them. Not in the books: the rite sings the Passion in Latin. */\n'
    'window.PASSION_EN = ' + json.dumps(data, ensure_ascii=False, indent=0) + ';\n'
    '/* the Holy Week readings sung in English (js/app.js hwBlocks): their tone */\n'
    'window.HW_READ_TONE = ' + json.dumps(HWT) + ';\n')
print('written', written)
