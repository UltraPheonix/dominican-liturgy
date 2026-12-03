"""The hymns of St Thomas Aquinas O.P. for the chant library, every stanza notated: the melody of the first stanza (GregoBase,
the Dominican version where GregoBase has one, else the Roman) set to the words of every stanza, syllable by syllable, as
the books mean them to be sung. The words of the later stanzas come from a GregoBase edition that prints the whole hymn
(its own syllable division is kept). The Amen in notes, as the Antiphonarium O.P. (1933) gives it.
usage: python3 tools/hymns/build_aquinas.py   ->  gabc/op-hy-<slug>.gabc (read by tools/library/build_library.py)"""
import json, re, sqlite3, unicodedata
DB = sqlite3.connect('tools/gregobase/gb.sqlite')
def gabc(i):
    s = DB.execute('select gabc from gregobase_chants where id=?', (i,)).fetchone()[0]
    s = json.loads(s)
    if isinstance(s, list): s = [x[1] for x in s if x[0] == 'gabc'][0]
    return s.replace('\r', '')
TOK = re.compile(r'([^()]*)\(([^)]*)\)')
def tokens(s):
    return [(t, n) for t, n in TOK.findall(s)]
def clean_text(t):
    t = re.sub(r'<[^>]+>', '', t); t = t.replace('+', '').replace('*', '')
    return t
def diph(t):
    # the digraphs as the Dominican books print them (vitae > vitæ, aémulis > ǽmulis)
    return t.replace('aé', 'ǽ').replace('ae', 'æ').replace('Ae', 'Æ').replace('oe', 'œ')
def stanzas(full, n_first, refrain=None):
    """the syllables of every stanza of a fully printed hymn: [[syllable, ...], ...] (a syllable keeps its trailing space);
    refrain: the first syllables of a refrain sung after a stanza in that edition (not in the hymn), left out"""
    out, cur, skipping = [], [], False
    tk = [(clean_text(t), n) for t, n in tokens(full) if not re.match(r'^[cf]b?\d$', n)]
    tk = [x for x in tk if x[0].strip()]
    for i, (t, n) in enumerate(tk):
        m = re.match(r'^\s*(\d+)\.\s*(.*)$', t)
        if m:
            if cur: out.append(cur)
            cur = []; t = m.group(2); skipping = False
            if not t.strip(): continue
        nxt = tk[i + 1][0].strip() if i + 1 < len(tk) else ''
        if re.match(r'^\s*A$', t) and re.match(r'^men', nxt): break
        if refrain and (t.strip() + nxt).startswith(refrain): skipping = True
        if skipping: continue
        cur.append(diph(t))
    if cur: out.append(cur)
    return out
def syll_join(sy):
    # the words of a stanza, for checks: syllables with a trailing space end a word
    return ''.join(sy).strip()
def build(slug, name, mode, mel_id, full_id, src, commentary, refrain=None, first_text_from_melody=True, drop=None, short_drop=None):
    mel = gabc(mel_id).strip()
    clef = re.match(r'^\s*\(([cf]b?\d)\)', mel).group(1)
    seq = []
    for t, n in tokens(mel):
        if re.match(r'^[cf]b?\d$', n) and not seq: continue
        n = n.replace("'", '').replace('..', '').replace('.', '') if False else n
        tt = t.strip()
        if tt and re.search(r'[A-Za-zÀ-ÿæœǽ]', tt): seq.append(('s', n, t))
        else: seq.append(('b', n, t))
    nsy = sum(1 for k, n, t in seq if k == 's')
    st = stanzas(gabc(full_id), nsy, refrain)
    if drop: st = [s for i, s in enumerate(st) if i not in drop]
    # two stanzas printed without the number of the second (Adoro te 6-7): split
    st2 = []
    for x in st:
        if short_drop is not None and len(x) == 2 * (nsy - 1): st2 += [x[:nsy - 1], x[nsy - 1:]]
        else: st2.append(x)
    st = st2
    lines = ['(%s)' % clef]
    # stanza 1 as the melody's own edition prints it: a syllable that begins with a space (or a new line) begins a word
    s1 = ''
    for k, n, t in seq:
        if k == 's':
            x = t.replace('\n', ' ')
            w = diph(x.strip()).replace('lin(k)guens', 'linquens')
            if len(w) > 1 and w.isupper(): w = w.lower()          # the capitals of the first word (SACRIS) as a word
            if w == 'guens': w = 'quens'                          # GregoBase 5303 lin-guens: linquens (Verbum supernum)
            if not s1: w = w[:1].upper() + w[1:]
            s1 += (' ' if (x[:1].isspace() and s1) else '') + w + '(' + n + ')'
        else: s1 += ' (' + n + ') '
    lines.append(re.sub(r'\s+', ' ', s1).strip())
    bad = []
    for si, sy in enumerate(st[1:], 2):
        sq = seq
        if short_drop is not None and len(sy) == nsy - 1:
            # a stanza one syllable short of the first (Adoro te: its first line has twelve, the others eleven): the note
            # short_drop (a repeated pitch) is left out, as the Roman books print these stanzas (GregoBase 7655)
            si_ = -1; sq = []
            for k, n, t in seq:
                if k == 's': si_ += 1
                if k == 's' and si_ == short_drop: continue
                sq.append((k, n, t))
        elif len(sy) != nsy: bad.append((si, len(sy), nsy, syll_join(sy)[:50])); continue
        it = iter(sy); out = ''
        first = True
        for k, n, t in sq:
            if k == 's':
                x = next(it)
                if first: x = '%d. ' % si + x.lstrip(); first = False
                out += x.rstrip(' ') + '(' + n + ')' + (' ' if x.endswith(' ') else '')
            else: out += ' (' + n + ') '
        lines.append(re.sub(r'\s+', ' ', out).strip())   # the stanzas run on (Joseph: not each on its own line)
    if bad: print(slug, 'stanzas whose syllables differ from the melody:', bad)
    # the Amen in notes, as the Antiphonarium O.P. (1933) gives it to its hymns: the final, the note above, the final;
    # the note below, the final (tools/hymns/build_full.py)
    fin = [ch for ch in re.findall(r'\(([^)]*)\)', lines[1])[-2] if ch in 'abcdefghijklm'][-1]
    L_ = 'abcdefghijklm'; i_ = L_.index(fin)
    g = ' '.join(lines) + ' A(%s%s%s)men.(%s%s) (::)' % (fin, L_[i_ + 1], fin, L_[i_ - 1], fin)
    hdr = 'name:%s;\noffice-part:Hymnus;\nmode:%s;\nbook:%s;\ngregobase:%s;\ncommentary:%s;\n%%%%\n' % (name, mode, src, mel_id, commentary)
    open('gabc/op-hy-%s.gabc' % slug, 'w', encoding='utf-8').write(hdr + g + '\n')
    print(slug, 'stanzas', 1 + len(st) - 1 - len(bad), 'of', len(st), 'syllables per stanza', nsy)

AQ = 'St Thomas Aquinas, O.P. (Office of Corpus Christi)'
build('verbum-supernum', 'Verbum supernum prodiens', '8', 5303, 53, 'Antiphonarium O.P. (1933), p. 544 (GregoBase 5303): the Dominican melody',
      AQ + '; the words of stanzas 2-6 from the Liber Usualis (GregoBase 53)')
build('sacris-solemniis', 'Sacris solemniis', '4', 3475, 1917, 'Graduale Romanum, p. 124* (GregoBase 3475): the Roman melody, the Dominican one not being on GregoBase',
      AQ + '; the words of stanzas 2-7 from GregoBase 1917')
build('adoro-te', 'Adoro te devote', '5', 4216, 7655, 'GregoBase 4216, the Dominican version',
      'St Thomas Aquinas, O.P.; the words of stanzas 2-7 from GregoBase 7655 (without its refrain Ave Jesu). Stanzas 2-7 have eleven syllables in their first line, stanza 1 twelve: the repeated note of Déitas is sung once, as the Roman books do', refrain='Ave', short_drop=10)
