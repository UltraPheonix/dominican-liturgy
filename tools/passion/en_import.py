"""The Passions sung in English (BETA, for practice): the English GABC settings cut into paragraphs for the Holy Week page,
behind the Latin | English switch (js/app.js hwPassEn). Joseph, 26 Dec 2026: "Can you make all the English passions chanted please".
Sources (tools/passion/en_src):
  Matthew: Joseph's setting on the Dominican Passion tones (GABC from Word, 3 Dec 2026);
  Mark, Luke from 22, 14, John: Fr Innocent Smith, O.P., GradualeOP (github.com/innocentop/GradualeOP, graduale-tex/graduale-chants/
        passion_according_to_*_op.gabc), without the closing "The Gospel of the Lord" (not in the 1939 rite);
  Luke 22, 1-13: Joseph's own Luke, which has notes as far as 22, 23 (Fr Smith's begins at 22, 14, the Missal's at 22, 1).
Each Passion begins and ends where the Missal does (Mark 14, 1 - 15, 46; Luke 22, 1 - 23, 53), and has the two verses the modern text
leaves out (Mark 15, 28; Luke 23, 17), in the words of the Douay-Rheims printed on the page, on the tone of the narrator.
The restored Holy Week reads a shorter Passion (Missale O.P. 1965): Matthew 26, 36 - 27, 60; Mark 14, 32 - 15, 46; Luke 22, 39 - 23, 53:
keys mt59, mc59, lc59, which share every paragraph they can with the long ones.
Writes gabc/op-passio-en-{mt,mc,lc,jo}-NN.gabc (and -{mt59,..}-NN) and data/passion_en.js. usage: python3 tools/passion/en_import.py"""
import re, json, os

OP = 'after the Dominican Passion tones'; FIT = '; begun and ended here as in the Missal'
SM = 'Fr Innocent Smith, O.P., GradualeOP'
SRC = {'mt': ('matthew_joseph.gabc.txt', 'Joseph Campione, after the Dominican Passion tones (Processionarium O.P. 1913, pp. 435-440)'),
       'mc': ('mark_smith.gabc', SM + ', ' + OP + FIT + ', and three lines given to the singers of the Missal'),
       'lc': ('luke_smith.gabc', SM + ' (22, 1-13: Joseph Campione), ' + OP + FIT),
       'jo': ('john_smith.gabc', SM + ' (2019), ' + OP)}
NAME = {'mt': 'Matthew', 'mc': 'Mark', 'lc': 'Luke', 'jo': 'John'}
LABEL = {'N': 'c.', 'S': 's.', 'C': 'c.', 'J': None, 'Cr': 's.'}   # Cr (Smith: the crowd) = s., as the Latin       # J (Jesus) and the cross: ✠, as in the Latin
MAX = 3000

def norm(body):
    b = body.replace('\r', '')
    b = re.sub(r'\[oll:(?:[^\[\]]|0\{0)*\]', '', b)               # (the lines Smith draws over a group of notes)
    b = re.sub(r'<b>\s*<c>\s*<v>\\grecross</v>\s*</c>\s*</b>', '✠', b)
    b = re.sub(r'<v>\\grecross</v>', '✠', b)
    b = b.replace('<sc>AM</sc>', 'AM')
    b = re.sub(r'<b>\s*<c>\s*([A-Z])\s*:\s*</c>\s*</b>', lambda m: '<sc>%s</sc>' % LABEL.get(m.group(1), m.group(1).lower() + '.') if LABEL.get(m.group(1), 1) else '✠', b)
    b = re.sub(r'<i>\s*([A-Z][a-z]?)\s*:\s*</i>', lambda m: '<sc>%s</sc>' % LABEL.get(m.group(1), m.group(1).lower() + '.') if LABEL.get(m.group(1), 1) else '✠', b)
    # rubrics: [<i><c>Here he pauses…</c></i>] and <alt>Here all kneel…</alt> become their own lines
    b = re.sub(r'\[\s*(?:<[^>]+>\s*)*([^\[\]<]+?)(?:\s*<[^>]+>)*\s*\]', lambda m: '\n@@RUB ' + m.group(1).strip() + '\n', b)
    b = re.sub(r'(\S*?)<alt>([^<]*)</alt>', lambda m: '\n@@RUB ' + m.group(2).strip() + '\n' + m.group(1), b)   # before its word
    b = re.sub(r'</?(?:b|c|i|v)>', '', b)                     # emphasis and colour tags of the Word export
    b = b.replace('``', '“').replace("''", '”').replace('{', '').replace('}', '')
    # Smith's line breaks that carry a bar and the next clef: "(z0::c2)" = double bar, then the crowd's clef; "(z0:c4)" = the clef of the Lamentation
    # ending. Without this the cries "Crucify him" and the ending stood in the clef c3, on wrong pitches (found 26 Dec 2026)
    b = re.sub(r'%%.*', '', b); b = re.sub(r'\(z0::([cf]\d)\)', r'(::) (\1)', b); b = re.sub(r'\(z0:([cf]\d)\)', r'(:) (\1)', b); b = re.sub(r'(\(::?\))(\s*)\(:\)', r'\1\2', b)
    b = re.sub(r'\(Z-?\)', '\n@@PAR\n', b); b = re.sub(r'\((?://|z)\)', '', b)
    b = re.sub(r' +\)', ')', b)
    b = b.replace('this((f)', 'this(f)')                      # (Mt 26:8: the doubled bracket had swallowed the word)
    b = b.replace('fvEWDCe', 'fvEDCe')                        # (a letter too many in the Word export, Mt 26:39 "pass")
    b = re.sub(r'(?<=[ (“])`(?=[A-Z])', '‘', b)
    b = re.sub(r'(?<=[a-z.,!?;:’\'])"', '”', b); b = re.sub(r'"(?=[A-Z])', '“', b); b = b.replace('““', '“')      # (straight marks)
    b = re.sub(r"(?<=[a-zA-Z.,!?;:”])'", '’', b)
    b = re.sub(r'\(([,;])\d\)', r'(\1)', b)                   # Dominican numbered bars -> the plain bar exsurge draws
    b = re.sub(r'\((::?)[zZ]\)', r'(\1)', b)
    b = re.sub(r'\([zZ]\)', '', b)
    return b

def split_lines(body, turns):
    """the pieces in order: ('G', text) | ('R', text). turns: Fr Smith writes each voice in a paragraph of its own and marks the paragraphs of the
    Gospel with (Z): the voices of one paragraph are joined again, as in Joseph's Matthew and in the Latin"""
    out, cur = [], []
    def flush():
        t = ' '.join(x.strip() for x in cur if x.strip())
        if t: out.append(('G', t))
        cur.clear()
    for ln in body.split('\n'):
        s = ln.strip()
        if s == '@@PAR': flush(); continue
        if s.startswith('@@RUB '): flush(); out.append(('R', s[6:])); continue
        if not s:
            if not turns: flush()
            continue
        if '(' not in s and re.search(r'[A-Za-z]', re.sub(r'<sc>[^<]*</sc>|✠', '', s)): flush(); out.append(('R', s)); continue   # a line of words only = a rubric
        cur.append(s)
    flush()
    return out

def chunks(text):
    """a long paragraph is cut after a double bar (::), else after (:), into pieces of at most MAX characters"""
    if len(text) <= MAX: return [text]
    n = len(text) // MAX + 1; want = len(text) / n; parts, cur = [], ''
    for piece in re.split(r'(?<=\(::\) )(?!$)' if text.count('(::) ') >= n else r'(?<=\(::\) )|(?<=\(:\) )', text):
        if cur and len(cur) + len(piece) / 2 > want and len(parts) < n - 1: parts.append(cur.strip()); cur = ''
        cur += piece
    if cur.strip(): parts.append(cur.strip())
    return parts

# Slips of the pen in Joseph's Matthew, each put to the form the same ending has everywhere else in it (the source file stays as he gave it; told to him 26 Dec 2026)
SLIPS = [
  ('“E(i)ven(i) though(i)', '(c2) “E(i)ven(i) though(i)'), ('“It(i) is(i) not(i) law(i)ful', '(c2) “It(i) is(i) not(i) law(i)ful'),   # the crowd's clef was missing: the words stood a sixth too low
  ('af(h)ter(gxg)noon.(fe)', 'af(gxg)ter(f)noon.(ed)'), ('rock.(gxhvGFE)', 'rock.(gxgvFED)'), ('tomb.(gxhvGFE)', 'tomb.(gxgvFED)'), ('head.(gxgFDE)', 'head.(gxgvFED)'),
  ('to(e) them:(ed)', 'to(e) them:(ef)'), ('a(i) ri(k)ot(h)', 'a(i) ri(j)ot(h)'), ('ness(g)es?(ih)', 'ness(g)es?(ji)'), ('a(f)gainst(g) you?”(ih)', 'a(f)gainst(g) you?”(ji)'),
  ('o(f)pi(g)nion?”(ih)', 'o(f)pi(g)nion?”(ji)'), ('save(ih) him.”(gxgf)', 'save(ih) him.”(gf)'),   # (27 Dec: a question of the others ends j i, as his other 21; a flat of the clef c3 had stayed before a note of c2)
  ('to(e) man(d)y(d) (:)', 'to(e) man(d)y.(d) (:)'), ('lin(gxgf)en(ed) (;)', 'lin(gxgf)en.(ed) (;)'),   # (full stops)
  ('boke(h) it', 'broke(h) it'), ('per(e)efumed(e)', 'per(e)fumed(e)')]
def one(body, a, b):
    assert body.count(a) == 1, (body.count(a), a); return body.replace(a, b)
SRCDIR = 'tools/passion/en_src/'
def body_of(k):
    b = open(SRCDIR + SRC[k][0], encoding='utf-8').read().split('%%', 1)[1]
    if k == 'mt':
        for x, y in SLIPS: b = one(b, x, y)
    if k == 'jo':       # Good Friday: "sine ullo prorsus titulo" (Missale O.P. 1939, p. 168)
        b, z = re.subn(r'<i>N:</i>\s*\{?The\}?\(h\) Pas\(h\)sion.*?John\.\([^)]*\)\s*\(::?z?\)\s*(?:\(Z-?\)\s*)?(?:<i>N:</i>\s*)?', '<i>N:</i> ', b, count=1, flags=re.S); assert z == 1
    if k in ('jo', 'lc', 'mc'): b = re.split(r'The\(f\) Gos\s*pel\(f\)', b)[0]
    if k == 'mc':
        b = one(b, '<i>N:</i> {The}(h) Pas(h)sion(h)', '{The}(h) Pas(h)sion(h)')                       # (the title: no voice, as in Matthew)
        b = one(b, 'The(h) Pass(h)o(h)ver(h) and(h) the(h) Feast(h)', '<i>N:</i> At(h) that(h) time,(h) (,3) the(h) Pass(h)o(h)ver(h) and(h) the(h) Feast(h)')   # "In illo témpore" (Missal, p. 147), as in his Matthew
        b = one(b, 'for(b) one(e) hour?(de)', 'for(b) one(d) hour?(ef)')                                 # (a question of Christ ends d ef: p. 438, and so his own printed Mark, p. 8, and all his others)
        b = one(b, 'in(e) the(e) tem(d)ple(e) ar(e)e(e)a,(e)', 'in(e) the(e) tem(e)ple(e) ar(e)e(e)a,(e)')   # (a stray note: d begins a mediation, and none follows; Joseph's Matthew has the same words on e)
        b, z = re.subn(r'(Mark\.\([^)]*\) \(:\))\s*\(Z\)\s*', r'\1 ', b, count=1); assert z == 1             # (the title and the first words in one score, as in Matthew)
        b = one(b, 'treach-(h)er(h)y', 'treach(h)er(h)y'); b = one(b, 'pass(h)er-(h)by', 'pass(h)er(h)-by')
        # the voices as the Missal has them (Missale O.P. 1939; Joseph, 27 Dec 2026, 23:16: "Follow the Missal"). Fr Smith gives 14, 69 and 14, 71 to S and 15, 18 to the narrator.
        # His own shapes for each voice: a word quoted by the narrator as in 14, 72 ("... had said to him; Before the cock crows ..."); "Hail, King of the Jews!" as in his John 19, 3
        b = one(b, 'say(h) to(h) the(i) by(h)stand(d)ers,(d) (::)\n\n<i>S:</i> {``This}(k) man(l) is(j) one(kj) of(i) them."(h) (::) \n\n<i>N:</i> {Once}(h)',
                   'say(h) to(g) the(f) by(h)stand(h)ers,(h) (;) ``This(h) man(he) is(f) one(gxgf) of(e) them."(d) (:) Once(h)')
        b = one(b, 'curse(h) and(h) to(i) swear,(hd) (::)\n\n<i>S:</i> {``I}(k) do(k) not(k) know(k) this(k) man(k) a(k)bout(l) whom(j) you(k) are(j) talk(i)ing."(h) (::) \n\n<i>N:</i> {And}(h)',
                   'curse(h) and(g) to(f) swear,(h) (;) ``I(h) do(h) not(h) know(h) this(h) man(h) a(h)bout(h) whom(h) you(he) are(f) talk(gxgvFE)ing."(d) (:) And(h)')
        b = one(b, 'sa(h)lu(h)te(h) him(h) with,(h) ``Hail,(h) (,3) King(h) of(g) the(f) Jews!"(h) (;) {and}(h)',
                   'sa(i)lute(h) him(d) with,(d) (::)\n\n<i>S:</i> {``Hail,}(klj) King(k) of(j) the(i) Jews!"(h) (::)\n\n<i>N:</i> {and}(h)')
        # Mark 15, 28, not in the modern text
        b = one(b, 'and(h) one(hef) on(gxgf) his(e) left.(d) (:)', 'and(h) one(hef) on(gxgf) his(e) left.(d) (:) And(h) the(h) scrip(h)ture(h) was(g) ful(f)filled,(h) (;) which(h) saith:(h) (,) And(h) with(h) the(h) wick(h)ed(h) he(h) was(he) re(f)put(gxgvFE)ed.(d) (:)')
        # the Missal ends at 15, 46: the notes of the last words of all go to its last words
        i = b.index('Mar(f)y(g) Mag(h)da(h)lene(h) and(h) Mar(h)y(h) the(h) moth(h)er(h) of(h) Jos(h)es(h) watched'); assert 'laid.(gghFED/fggf) (::)' in b[i:]
        b = one(b[:i], 'en(ixhi)trance(g) to(f) the(e) tomb.(gf) (:)', 'en(ixhi)trance(g) to(f) the(e) tomb.(gghFED/fggf) (::)')
        b = one(b, '{And}(h) they(h) all(he) spoke(f) sim(gxg)i(f)lar(e)ly.(d) (:) Then', '{And}(h) they(h) all(he) spoke(f) sim(gxg)i(f)lar(e)ly.(d) (:)\n(Z)\nThen')   # (here the restored Passion begins)
    if k == 'lc':
        J = open(SRCDIR + 'luke_joseph.gabc.txt', encoding='utf-8').read().split('%%', 1)[1]
        J = J[:J.index('When(h) the(h) hour(h) came,(h)')]
        for x, y in (('to(e) them.(f) (:)', 'to(e) them.(d) (:)'), ('says(gxfg) to(e) you,(e) (;)', 'says(gxfg) to(f) you,(f) (;)'), ('an(gvFEgxgvFE)swered', 'an(gvFEgvFE)swered')): J = one(J, x, y)   # slips: the same endings elsewhere in his settings
        J = re.sub(r'\n\s*\n', '\n(Z)\n', J.strip()); J, z = re.subn(r'(Luke\.\([^)]*\) \(::z?\))\s*\(Z\)\s*', r'\1 ', J, count=1); assert z == 1
        b, z = re.subn(r'^.*?Luke\.\([^)]*\)\s*\(::?z?\)', lambda m: '', b, count=1, flags=re.S); assert z == 1
        b = J + '\n(Z)\n' + b
        # Luke 23, 17, not in the modern text
        b = one(b, '<i>N:</i> {But}(h) all(h) to(h)geth(h)er(h) they(h) shout(h)ed(i) out,(hd)', '<i>N:</i> Now(h) of(h) ne(h)ces(h)si(h)ty(h) he(h) was(h) to(h) re(h)lease(h) un(h)to(h) them(h) (,3) one(h) up(h)on(he) the(f) feast(gxgvFE) day.(d) (:) {But}(h) all(h) to(h)geth(h)er(h) they(h) shout(h)ed(i) out,(hd)')
        # the Missal ends at 23, 53
        i = b.index('It(f) was(g) the(h) day(h) of(h) prep(i)a(h)ra(g)tion,(h)'); assert 'com(e)mand(gghFED/fg)ment.(gf) (::)' in b[i:]
        b = one(b[:i], 'no(h) one(ixi) had(h) yet(g) been(f) bur(g)ied.(f) (:)', 'no(h) one(h) had(h) yet(ixhig) been(fe) bur(gghFED/fg)ied.(gf) (::)')
    return b

LINE = {'c2': 0, 'c3': 2, 'c4': 4}      # c2 to c3: the same pitch stands two letters higher
def shift(t, n):
    """the notes of t written n letters higher or lower"""
    def one_group(m):
        g = m.group(1)
        if re.fullmatch(r'[,;:]+\d?|[cf]b?[1-4]', g): return m.group(0)
        out = re.sub(r'[a-mA-M]', lambda q: chr(ord(q.group(0)) + n), g)
        assert all('a' <= c.lower() <= 'm' for c in re.sub(r'[^a-zA-Z]', '', re.sub(r'(?<=[a-z])[xyv]|v(?=[A-Z])', '', out))), (m.group(0), n, t[:200])
        return '(' + out + ')'
    return re.sub(r'\(([^)]*)\)', one_group, t)
def clefs(t):
    """one way of writing for all four, that of the Processionarium 1913, pp. 435-440, and of the Latin Passions on the page (Joseph, 26 Dec 2026: "the clef doesn't
    change properly on some, please standardize them with clef changes"; 27 Dec: "keep their distinctive stuff, but fix clefs"): the narrator in c3; Christ in c3
    with the flat at the clef (cb3; p. 437), so that the clef changes when He begins and when He ends, and no flat stands before the notes; the others and the
    crowd in c2. Fr Smith writes the crowd in c3, above the staff. The words of Christ that the book prints in c2 because they rise higher (Eloi, "Vel";
    Consummatum est; Pater, in manus: pp. 438-439) stand in c2 with its flat (cb2). The ending in the tone of the Lamentations keeps c4. No pitch changes."""
    clef, out, at, voice = None, [], None, 'c'
    for b in re.split(r'(\([cf]b?[1-4]\))|((?:<sc>.\.</sc>|✠))', t):
        if not b: continue
        if re.fullmatch(r'\([cf]b?[1-4]\)', b): clef = b[1:-1]; continue
        m = re.match(r'<sc>(.)\.</sc>|✠', b)
        if m: voice = m.group(1) or 'x'; out.append([voice, b, clef, '']); continue
        if not out: out.append([voice, '', clef, ''])
        # a clef that changes within one voice (the ending, c4) begins a new stretch
        if re.search(r'\([a-m]', out[-1][3]) and out[-1][2] != clef: out.append([voice, '', clef, b])
        else: out[-1][2] = clef; out[-1][3] += b
    res = ''
    for v, lab, cl, body in out:
        notes = re.sub(r'[,;:\d]', '', ''.join(re.findall(r'\(([^)]*)\)', body)))
        want = cl if cl == 'c4' else 'c2' if v == 's' or (v == 'x' and (cl == 'c2' or re.search(r'[lm]', notes))) else 'c3'
        if cl != want: body = shift(body, LINE[want] - LINE[cl])
        if v == 'x':                                                                                 # the flat stands at the clef, not before the notes
            assert want in ('c2', 'c3'), body[:80]
            B = {'c3': 'g', 'c2': 'e'}[want]; assert B + 'y' not in body, body[:200]
            body = re.sub(r'\([^)]*\)', lambda m: m.group(0).replace(B + 'x', ''), body); want = 'cb' + want[1]
        res += ('(%s) ' % want if want != at else '') + lab + body; at = want
    return res
def narrator_flat(t):
    """the narrator's ending and the ending before the words of Christ have B flat (Processionarium 1913, p. 436; Joseph, 27 Nov 2026: "flat in every final and in the
    cadence before Christ; natural in the mediation"). Fr Smith leaves the sign out in 17 of them, each a few words after another flat: in his score it still holds, to
    the end of the line (Processionarium, p. 329); here, where the lines fall otherwise, the note stood natural. The sign is written. Not touched: the mediation
    (g f h), a loud cry and the death (with k), whose B's stand as in the settings."""
    out, voice, clef = [], 'c', 'c3'
    for b in re.split(r'(<sc>.\.</sc>|✠|\([cf]b?[1-4]\)|\([;:]+\))', t):
        m = re.fullmatch(r'<sc>(.)\.</sc>|✠', b)
        if m: voice = m.group(1) or 'x'
        elif re.fullmatch(r'\([cf]b?[1-4]\)', b): clef = b[1:-1]
        elif voice == 'c' and clef == 'c3' and not re.search(r'\([^)]*(?:k|gx)', b):
            q = re.search(r'\(h?g(?!\)[^()]*\(f\)[^()]*\(h\))', b)
            if q: b = b[:q.start() + 1] + 'gx' + b[q.start() + 1:]
        out.append(b)
    return ''.join(out)
def pieces(k, body):
    """[('G', gabc with its clef) | ('R', words)]"""
    out, clef, held = [], '(c3)', ''
    for kind, t in split_lines(norm(body), k != 'mt'):
        if kind == 'R': out.append(('R', t)); continue
        for c in chunks(t):
            if re.fullmatch(r'\s*\(([cf]b?[1-4])\)\s*', c): clef = c.strip(); continue      # a clef alone: of what follows
            if not re.search(r'\([a-m]', re.sub(r'\([cf]b?[1-4]\)', '', c)): held = c.strip() + ' '; continue                          # a letter of the voice alone, before a rubric: it goes to the words after it
            c = held + c; held = ''; c = re.sub(r'^\s*\([,;:]+\)\s*', '', c)                          # (a bar after a rubric, before any word)
            if not c.lstrip().startswith('(c') and not c.lstrip().startswith('(f'): c = clef + ' ' + c
            m = list(re.finditer(r'\((c[1-4]|cb[1-4]|f[1-4])\)', c))
            if m: clef = '(' + m[-1].group(1) + ')'
            # the ending in the tone of the Lamentations: B flat in every cadence (Processionarium 1913, p. 440); Smith writes the sign once in a sentence
            c = re.sub(r'(\(c4\))(.*)', lambda m: m.group(1) + re.sub(r'\((?=[a-m!/]*i)(?![^)]*[xy])', '(ix', m.group(2)), c, flags=re.S) if clef == '(c4)' else c
            c = re.sub(r'\s*\([cf]b?[1-4]\)\s*$', '', c)                                            # the clef of the next piece is written there
            # a clef that says what stands already
            at = ''; bits = re.split(r'(\([cf]b?[1-4]\))', c); c = ''
            for x in bits:
                if re.fullmatch(r'\([cf]b?[1-4]\)', x):
                    if x == at: continue
                    at = x
                c += x
            assert re.search(r'[A-Za-z]\([a-m]', re.sub(r'<sc>.\.</sc>', '', c)), c                            # (never a staff without words)
            c = clefs(c)
            if k != 'mt': c = narrator_flat(c)
            out.append(('G', re.sub(r'\s+', ' ', c).strip()))
    return out

# where the restored Holy Week begins and ends: the first words of the first paragraph as they are and as its Missal begins, and what follows the end
TITLE = lambda k: {'mt': 'The(h) Pa(h)ssion(h) of(h) our(h) Lord(h) Je(g)sus(f) Christ(h) (,) ac(h)cord(h)ing(e) to(f) Mat(gxgf)thew.(ed) (::)',
                   'mc': 'The(h) Pas(h)sion(h) of(h) our(h) Lord(h) Je(g)sus(f) Christ(h) (,) ac(h)cord(h)ing(e) to(f) Mark.(gxgvFED) (:)',
                   'lc': 'The(h) Pas(h)sion(h) of(h) our(h) Lord(h) Je(g)sus(f) Christ(h) (;) ac(h)cor(h)ding(e) to(f) Luke.(gxgvFED) (::)'}[k]
ATT = ' <sc>c.</sc> At(h) that(h) time,(h) (,) '
CUT59 = {'mt': ('Then(h) Je(h)sus(h) came(h) with(h) them(h) to(h) a(h) place(h) called(h) Geth(h)sem(h)a(h)ne,(h)', 'Je(h)sus(h) came(h) with(h) his(h) dis(h)ci(h)ples(h) to(h) a(h) place(h) called(h) Geth(h)sem(h)a(h)ne,(h)'),
         'mc': ('Then(h) they(h) came(h) to(h) a(h) place(h)', 'Je(h)sus(h) and(h) his(h) dis(h)ci(h)ples(h) came(h) to(h) a(h) place(h)'),
         'lc': ('<sc>c.</sc> Then(h) go(h)ing(h) out,(h) he(h) went,(h)', 'Go(h)ing(h) out,(h) Je(h)sus(h) went,(h)')}
# Matthew 27, 57-60 ends the restored Passion: in the tone of the Lamentations, as the long one ends (Processionarium O.P. 1913, p. 440, "Finitur Passio
# cum tono Lamentationis"; no book prints these verses so: ADAPTED, by the rule in TONES.md, as the Latin op-passio-mt59-11), and before it the ending "vel finitur Passio" (pp. 436-437)
MT59 = ("(c4) When(f) it(g) was(h) eve(h)ning,(h) (,) there(h) came(h) a(h) rich(h) man(h) from(h) A(ixi)ri(h)ma(h)the(g)a(h) (;) named(f) Jo(g)seph,(h) (,) who(h) was(h) him(h)self(h) a(h) dis(h)ci(ixhi)ple(g) of(fe) Je(g)sus.(f) (:) "
   "He(f) went(g) to(h) Pi(h)late(h) (,) and(h) asked(h) for(h) the(h) bod(ixhi)y(g) of(fe) Je(g)sus;(f) (:) then(f) Pi(g)late(h) or(h)dered(h) it(h) to(h) be(ixhi) hand(g)ed(fe) o(g)ver.(f) (:) "
   "Tak(f)ing(g) the(h) bod(h)y,(h) (,) Jo(h)seph(h) wrapped(h) it(ixhi) in(g) clean(fe) lin(g)en.(f) (:) And(f) he(g) laid(h) it(h) in(h) his(ixi) new(g) tomb(h) (;) that(f) he(g) had(h) hewn(ixhi) in(g) the(fe) rock.(gf) (:) "
   "Then(f) he(g) rolled(h) a(h) huge(h) stone(h) a(h)cross(h) the(h) en(h)trance(h) to(h) the(h) tomb(ixhi) and(g) de(fe)part(gghFED/fg)ed.(gf) (::)")
import glob
for f in glob.glob('gabc/op-passio-en-*.gabc'): os.remove(f)
data, written, ids = {}, 0, {}
def put(key, credit, L):
    """writes the scores and gives the blocks; a score that another Passion has already is not written twice"""
    global written
    blocks, n = [], 0
    for kind, t in L:
        if kind == 'R': blocks.append({'t': 'R', 'en': t}); continue
        if t in ids: blocks.append({'t': 'G', 'id': ids[t]}); continue
        gid = 'op-passio-en-%s-%02d' % (key, n); n += 1; ids[t] = gid
        ad = '; ADAPTED ending' if key == 'mt59' and t.startswith('(c4)') else ''
        open('gabc/%s.gabc' % gid, 'w', encoding='utf-8').write('name:The Passion according to %s, %02d (English, beta);\ncommentary:%s%s;\ninitial-style:0;\n%%%%\n%s\n' % (NAME[key[:2]], n - 1, credit, ad, t)); written += 1
        blocks.append({'t': 'G', 'id': gid})
    data[key] = {'src': credit, 'blocks': blocks}
    print(key, 'pieces', len(blocks), 'new', n, 'rubrics', sum(1 for b in blocks if b['t'] == 'R'))
for k in SRC:
    L = pieces(k, body_of(k)); put(k, SRC[k][1], L)
    if k not in CUT59: continue
    a, b = CUT59[k]
    i = [q for q, (z, t) in enumerate(L) if z == 'G' and re.sub(r'^\(c\d\) ', '', t).startswith(a)]; assert len(i) == 1, (k, i, a)
    S = L[i[0]:]; first = re.sub(r'^\(c\d\) ', '', S[0][1])
    S[0] = ('G', '(c3) ' + TITLE(k) + ATT + b + first[len(a):])
    if k == 'mt':
        e = [q for q, (z, t) in enumerate(S) if z == 'G' and 'When(h) it(h) was(h) eve(h)ning,(h) (,) there(h) came(h) a(h) rich(h) man(h)' in t]; assert len(e) == 1
        S = S[:e[0]]; t = S[-1][1]; m = re.search(r'sons\([^)]*\) of\([^)]*\) Zeb?\([^)]*\)b?e\([^)]*\)dee\.\([^)]*\) \(::?\)$', t); assert m, t[-300:]
        S[-1] = ('G', t[:m.start()] + 'sons(hi!jk/kvJIH) of(gh) Zeb(i)e(h)dee.(h) (::)'); S.append(('G', MT59))
    put(k + '59', SRC[k][1], S)
# the Holy Week readings the English setting sings (lessons, Epistles, Gospels of the Mass and of the Good Friday and Holy
# Saturday lessons; not the Tenebrae lessons nor the Lord's discourse of Maundy Thursday): gabc id -> its tone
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
