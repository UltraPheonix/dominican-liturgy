"""Every hymn of the chant library sung whole: the melody of the first stanza (as the Dominican books print it, GregoBase or
transcribed for this site) set to the words of every stanza, line by line and syllable by syllable, the stanzas running
on (Joseph, 3 Dec 2026: "Notes for every stanza, run on"). Words: tools/hymns/texts.json (tools/hymns/collect_texts.py).
Where a line of a later stanza has more syllables than the melody's line, the elided syllables (a vowel or -m before a
vowel or h) share a note, as the hymn's metre requires. A hymn whose words cannot be fitted is left as it was, and listed.
The Amen: as the book prints it with the melody, or else by the rule the Antiphonarium O.P. (1933) follows on 76 of the
78 hymns on GregoBase that print it: A(final, the note above, final) men(the note below, final).
usage: python3 tools/hymns/build_full.py  ->  gabc/op-hyf-<chant id>.gabc, tools/hymns/report.txt"""
import json, re, os, subprocess, unicodedata, difflib, sys

LIB = open('data/library.js', encoding='utf-8').read()
L = json.loads(LIB[LIB.index('{'):LIB.rindex('}') + 1])['chants']
# the library may already show a hymn from its whole file: its own file is the chant's
for c in L:
    if c[6].startswith('gabc/op-hyf-'):
        cid = c[0]
        c[6] = 'data/chant/op/%s.gabc' % cid[1:] if cid.startswith('o') and os.path.exists('data/chant/op/%s.gabc' % cid[1:]) else 'gabc/%s.gabc' % cid
TX = json.load(open('tools/hymns/texts.json', encoding='utf-8'))
OFF = json.load(open('tools/hymns/office_texts.json', encoding='utf-8'))   # the words of the Order's Breviaries (tools/hymns/office_texts.py): first of all, and the only ones where the Office has the hymn (22 Dec 2026)
# not strophic hymns: canticle verses, a refrain hymn, an antiphon
SKIP = {'o7240', 'oTa1-5', 'op13-tedeum', '6986', '7136', 'op13-glorialaus', 'o5238', 'o6705', 'o4945'}
# the words where tools/hymns/texts.json has none that fits: the old (unrevised) texts the Dominican books keep, as the
# monastic breviary prints them (Divinum Officium, horas/Latin: HymnusM), or the Dominican office with its doxology resolved
DOM = 'Divinum Officium (the old text, as the monastic breviary keeps it)'
OLDTX = {
  'o4935': (DOM + ' Psalterium/Special/Major Special [HymnusM Day0 Laudes]', [
    ["Ecce jam noctis tenuátur umbra,", "Lucis auróra rútilans corúscat:", "Nísibus totis rogitémus omnes", "Cunctipoténtem:"],
    ["Ut Deus nostri miserátus, omnem", "Pellat languórem, tríbuat salútem,", "Donet et nobis pietáte Patris", "Regna polórum."],
    ["Præstet hoc nobis Déitas beáta", "Patris, ac Nati, paritérque Sancti", "Spíritus, cujus réboat in omni", "Glória mundo."]]),
  'o4997': (DOM + ' Commune/C2 [HymnusM Laudes]', [
    ["Martyr Dei qui únicum", "Patris sequéndo Fílium,", "Victis triúmphas hóstibus,", "Victor fruens cæléstibus."],
    ["Tui precátus múnere", "Nostrum reátum dílue,", "Arcens mali contágium,", "Vitæ rémovens tǽdium."],
    ["Solúta sunt jam víncula", "Tui sacráti córporis:", "Nos solve vinclis sǽculi,", "Amóre Fílii Dei."],
    ["Deo Patri sit glória,", "Ejúsque soli Fílio,", "Cum Spíritu Paráclito,", "Et nunc, et in perpétuum."]]),
  'o4739': (DOM + ' Tempora/Pasc7-0 [HymnusM Matutinum], from its fourth stanza', [
    ["Impléta gaudent víscera,", "Affláta Sancto Spíritu,", "Voces divérsas íntonant,", "Fantur Dei magnália."],
    ["Ex omni gente cógniti,", "Græcis, Latínis, Bárbaris,", "Cunctísque admirántibus,", "Linguis loquúntur ómnium."],
    ["Judǽa tunc incrédula,", "Vesána torvo spíritu,", "Ructáre musti crápulam,", "Alúmnos Christi cóncrepat."],
    ["Sed signis et virtútibus", "Occúrrit, et docet Petrus,", "Falsa profári pérfidos,", "Joéle teste cómprobans."],
    ["Glória Patri Dómino,", "Natóque, qui a mórtuis", "Surréxit, ac Paráclito,", "In sæculórum sǽcula."]]),
  'o4866': ('Divinum Officium Sancti/10-15 [Hymnus Laudes]', [
    ["Hæc est dies qua, cándidæ", "Instar colúmbæ, cǽlitum", "Ad sacra templa spíritus", "Se tránstulit Terésiæ."],
    ["Sponsíque voces áudiit:", "Veni, soror, de vértice", "Carméli ad Agni núptias;", "Veni ad corónam glóriæ."],
    ["Te, Sponse Jesu Vírginum,", "Beáti adórent órdines,", "Et nuptiáli cántico", "Laudent per omne sǽculum."]]),
  'o7147': ('Divinum Officium (Ordo Praedicatorum) SanctiOP/12-28r [HymnusM Laudes], its doxology Psalterium/Doxologies [NatT]', [
    ["Catérva matrum pérsonat", "Collísa deflens pígnora,", "Quorum tyránnus mília", "Christo sacrávit víctimas."],
    ["Glória tibi, Dómine,", "Qui natus es de Vírgine,", "Cum Patr[e], et Sancto Spíritu,", "In sempitérna sǽcula."]]),
}
TOK = re.compile(r'([^()]*)\(([^)]*)\)')
LET = 'abcdefghijklm'

def norm(s):
    s = re.sub(r'<[^>]+>', '', s).lower()
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace("'", '')
def key(s): return ' '.join(re.findall(r'[a-z]+', norm(s))[:4])
def syllabify(lines):
    r = subprocess.run(['node', 'tools/hymns/syl.js'], input=json.dumps(lines), capture_output=True, text=True)
    out = json.loads(r.stdout)
    # cui is one syllable, and so is the Ray- of Raymúndus (Cælitum Joseph: "Turba, cui pronus famulátur æther"; Sacra Raymúndi)
    for l in out:
        for w in l:
            for j in range(len(w) - 1):
                if (re.match(r'^[Cc]u$', w[j]) and re.match(r'^i\W*$', w[j + 1]) and j == 0 and len(w) == 2) or (w[j] == 'Ra' and w[j + 1] == 'y'): w[j:j + 2] = [w[j] + w[j + 1]]; break
    # Hyacínthus: Hya- one syllable, as the Dominican melody sings it (Vox pura: "Et cor Hya-cín-thi mé-ri-tum")
    for l in out:
        for w in l:
            for j in range(len(w) - 1):
                if re.match(r'^Hy$', w[j]) and re.match(r'^a', w[j + 1]): w[j:j + 2] = [w[j] + w[j + 1]]; break
            for j in range(len(w)):
                m = re.match(r'^([Jj]o)([éè].*)$', w[j])   # Jo-é-le (Joel), not one syllable
                if m: w[j:j + 1] = [m.group(1), m.group(2)]; break
    return out
def clean_lyric(t):
    t = t.replace('\n', ' ').replace('\r', ' ')
    t = re.sub(r"<sp>'(ae|æ)</sp>", 'ǽ', t); t = re.sub(r'<sp>(ae|æ)</sp>', 'æ', t); t = re.sub(r"<sp>'(oe|œ)</sp>", 'œ́', t); t = re.sub(r'<sp>(oe|œ)</sp>', 'œ', t)
    return t

def adapt(toks, diff):
    """the melody's line for a line of words one syllable longer (diff 1) or shorter (diff -1): None where it cannot be done"""
    sy = [i for i, x in enumerate(toks) if x['k'] == 's']
    if diff == 1:
        for i in sy[:-1]:
            n = toks[i]['n']
            if re.match(r'^[a-m]{2,}$', n):
                return toks[:i] + [dict(toks[i], n=n[0]), dict(toks[i], n=n[1:], new=False)] + toks[i + 1:]
    if diff == -1:
        for a, b in zip(sy, sy[1:]):
            if b == a + 1 and re.match(r'^[a-m]$', toks[a]['n']) and re.match(r'^[a-m]$', toks[b]['n']) and toks[a]['n'] != toks[b]['n']:
                return toks[:a] + [dict(toks[a], n=toks[a]['n'] + toks[b]['n'])] + toks[b + 1:]
    return None

def melody(path):
    raw = open(path, encoding='utf-8').read()
    body = raw.split('%%', 1)[1] if '%%' in raw else raw
    toks = [(clean_lyric(t), n) for t, n in TOK.findall(body)]
    clef = None; seq = []
    amen = None
    i = 0
    while i < len(toks):
        t, n = toks[i]
        if re.match(r'^[cf]b?\d$', n.strip()) and clef is None and not seq: clef = n.strip(); i += 1; continue
        tt = re.sub(r'<[^>]+>', '', t).strip()
        # the book's variants for the lines of later stanzas (O gente felix: "Str. 2. Hac vidit æde aut."): not the melody
        if re.match(r'^Str\.', tt): break
        if tt == '2.' and n.strip() == '::' and seq and '...' in ''.join(x for x, _ in toks[i:]): break      # the page goes on with the first words of the second stanza (Iste Conféssor)
        # the Amen and anything after it
        if re.match(r'^A$', tt) and i + 1 < len(toks) and re.match(r'^men', re.sub(r'<[^>]+>', '', toks[i + 1][0]).strip()):
            amen = (n, toks[i + 1][1]); break
        if re.match(r'^<i>[^<]*</i>$', t.strip()) and not n.strip(): i += 1; continue      # a printed number or label
        # a syllable printed with no note (Quæ fovit alm‿a Ec()clé-si-æ): sung with the next, as one syllable
        if tt and not n.strip() and i + 1 < len(toks) and not toks[i + 1][0][:1].isspace() and re.search(r'[A-Za-zÀ-ÿæœǽ]', tt) and re.search(r'[A-Za-zÀ-ÿæœǽ]', re.sub(r'<[^>]+>', '', toks[i + 1][0])):
            toks[i + 1] = (t + toks[i + 1][0], toks[i + 1][1]); i += 1; continue
        if tt and re.search(r'[A-Za-zÀ-ÿæœǽ]', tt):
            seq.append({'k': 's', 't': t, 'n': n, 'new': (t[:1].isspace() or not seq)})
        else:
            seq.append({'k': 'b', 't': t, 'n': n})
        i += 1
    # words: a syllable that begins with a space begins a word
    words = []
    for x in seq:
        if x['k'] != 's': continue
        txt = re.sub(r'<[^>]+>', '', x['t']).strip()
        txt = re.sub(r'^\d+\.\s*', '', txt)
        if x['new'] or not words: words.append([txt])
        else: words[-1].append(txt)
    return clef, seq, words, amen

def final_letter(seq):
    for x in reversed(seq):
        if x['k'] == 's':
            ls = [c for c in x['n'] if c.lower() in LET]
            return ls[-1].lower() if ls else None
    return None
def amen_of(seq, amen):
    if amen and amen[0].strip(): return 'A(%s)men.(%s)' % amen
    f = final_letter(seq)
    if not f: return 'A()men.()'
    i = LET.index(f)
    up = LET[min(i + 1, len(LET) - 1)]; dn = LET[max(i - 1, 0)]
    return 'A(%s%s%s)men.(%s%s)' % (f, up, f, dn, f)

def elide(words, target, partial=False):
    """merge syllables at word boundaries (vowel or m, then vowel or h) from the left until the line has target syllables;
    a vowel the text prints in brackets (Usquequáqu[e] altíssimo, Divinum Officium) is elided first"""
    flat = [list(w) for w in words]
    def count(): return sum(len(w) for w in flat)
    i = 0
    while i < len(flat) - 1:
        if flat[i][-1].endswith('\u203F'):
            a, b = flat[i], flat[i + 1]
            # the two words written as one, the elided syllables joined (Usquequáque‿altíssimo): set apart, the second word's
            # first syllable stood alone after a space (Usquequá que‿Al tíssimo)
            flat[i] = a[:-1] + [a[-1][:-1] + '\u203F' + b[0]] + b[1:]; flat.pop(i + 1); continue
        i += 1
    for w in flat:
        for j in range(len(w)): w[j] = w[j].replace('[', '').replace(']', '')
    i = 0
    while count() > target and i < len(flat) - 1:
        a, b = flat[i], flat[i + 1]
        ea = norm(a[-1]).rstrip(',;:.!?'); sb = norm(b[0])
        if re.search(r'([aeiouy]|m)$', ea) and re.match(r'^h?[aeiouy]', sb) and not re.match(r'^[JjIi][aeiouyáéíóúæœǽ]', re.sub(r'<[^>]+>', '', b[0])) or (False):
            # the last syllable of a and the first of b sung on one note (written with an undertie)
            flat[i] = a[:-1] + [a[-1] + '\u203F' + b[0]] + b[1:]; flat.pop(i + 1); continue
        i += 1
    return flat if count() == target else (flat if partial else None)

def office_words(k, first):
    out = list(OFF.get(k, []))
    for kk, lst in OFF.items():
        if kk == k: continue
        for v in lst:
            if difflib.SequenceMatcher(None, first, re.findall(r'[a-z]+', norm(' '.join(v[1][0])))[:8]).ratio() >= 0.75: out.append(v)
    return sorted(out, key=lambda v: '1924' not in v[0])
def build(c):
    cid, inc, typ, mode, src, gb, f = c[:7]
    if not os.path.exists(f): return None, 'no file'
    clef, seq, mwords, amen = melody(f)
    if not clef: return None, 'no clef'
    mtext = ' '.join(''.join(w) for w in mwords)
    k = key(mtext)
    first = re.findall(r'[a-z]+', norm(mtext))[:8]
    own = office_words(k, first)
    cands = own or ([list(OLDTX[cid])] if cid in OLDTX else []) + list(TX.get(k, []))
    for kk, lst in ({} if own else TX).items():
        if kk == k: continue
        for v in lst:
            if difflib.SequenceMatcher(None, first, re.findall(r'[a-z]+', norm(' '.join(v[1][0])))[:8]).ratio() >= 0.75: cands.append(v)
    if not cands: return None, 'no text (' + k + ')'
    why = []
    for T in cands:
        r = fit(c, clef, seq, mwords, amen, mtext, T)
        if r[0]: return r
        why.append(r[1])
    return None, ' / '.join(why)[:300]

def fit(c, clef, seq, mwords, amen, mtext, T):
    cid, inc, typ, mode, src, gb, f = c[:7]
    tsrc, sts = T[0], [st for st in T[1] if len(st) > 1]      # a one-line "stanza" is a rubric or a reference
    # the first stanza of the text must be the melody's (the Dominican words, not a revised text)
    s1 = norm(' '.join(sts[0])); m1 = norm(mtext)
    sim = difflib.SequenceMatcher(None, re.findall(r'[a-z]+', s1), re.findall(r'[a-z]+', m1)).ratio()
    if sim < 0.6: return None, 'first stanza differs (%.2f)' % sim
    # the melody's syllables per line of the first stanza
    nlines = len(sts[0]); twords = [re.findall(r'\S+', l) for l in sts[0]]
    per_line = []
    if sum(len(w) for w in twords) == len(mwords):
        wi = 0
        for tw in twords:
            per_line.append(sum(len(mwords[wi + j]) for j in range(len(tw)))); wi += len(tw)
    else:
        # the words differ in number (an elision written as one word, a hyphen): the syllables of each line of the text's
        # first stanza, if they come to the melody's syllables
        sy0 = syllabify(sts[0]); per_line = [sum(len(w) for w in l) for l in sy0]
        msy = sum(1 for x in seq if x['k'] == 's')
        if sum(per_line) > msy:
            # the elisions of the first stanza sung as one note (Imménsi‿amóris)
            full = [sum(len(w) for w in elide(l, 0, partial=True)) for l in sy0]
            if sum(full) == msy: per_line = full
        if sum(per_line) != msy:
            return None, 'first stanza: %d words in the text, %d under the melody' % (sum(len(w) for w in twords), len(mwords))
    nsy = sum(per_line)
    if nsy != sum(1 for x in seq if x['k'] == 's'): return None, 'syllable count'
    # the melody cut into its lines (the bars after a line's last syllable belong to it)
    lines_tok, cur, si, li = [], [], 0, 0
    bounds = []; acc = 0
    for p in per_line: acc += p; bounds.append(acc)
    for x in seq:
        if x['k'] == 's':
            if si == bounds[li] and li < len(bounds) - 1:
                lines_tok.append(cur); cur = []; li += 1
            si += 1
        cur.append(x)
    lines_tok.append(cur)
    if len(lines_tok) != nlines: return None, 'lines'
    out = [s for s in []]
    # stanza 1 as the melody prints it
    g1 = ''
    for x in seq:
        if x['k'] == 's': g1 += (' ' if x['new'] and g1 else '') + clean_lyric(x['t']).strip() + '(' + x['n'] + ')'
        else: g1 += ' (' + x['n'] + ') '
    parts = [re.sub(r'\s+', ' ', g1).strip()]
    bad = []; adapted = []
    later = sts[1:]
    syl = syllabify([l for st in later for l in st])
    pos = 0
    for si_, st in enumerate(later, 2):
        if len(st) != nlines: bad.append((si_, 'lines %d' % len(st))); pos += len(st); continue
        gs = ''
        ok = True
        for li, line in enumerate(st):
            words = syl[pos + li]
            toks = lines_tok[li]
            w2 = elide(words, per_line[li])
            if w2 is None:
                # one syllable more or fewer than the melody's line (Dígitus patérnæ déxteræ): as the hymnals do, a neume of
                # two or more plain notes is shared between two syllables, or two single notes are sung on one syllable
                w2 = elide(words, per_line[li], partial=True); diff = sum(len(w) for w in w2) - per_line[li]
                toks = adapt(toks, diff)
                if toks is None: ok = False; bad.append((si_, li + 1, line)); break
                adapted.append('%d.%d' % (si_, li + 1))
            words = w2
            sy = []
            for w in words:
                for j, s in enumerate(w): sy.append((s, j == 0))
            it = iter(sy)
            for x in toks:
                if x['k'] == 's':
                    s, new = next(it)
                    if not gs: s = '%d. ' % si_ + s
                    gs += (' ' if new and gs else '') + s + '(' + x['n'] + ')'
                else: gs += ' (' + x['n'] + ') '
        pos += len(st)
        if ok: parts.append(re.sub(r'\s+', ' ', gs).strip())
    if bad: return None, 'stanzas that do not fit: ' + str(bad[:3])
    note_ad = ('; lines %s have a syllable more or fewer than the first stanza: a neume is shared or two notes joined, as the hymnals do' % ', '.join(adapted)) if adapted else ''
    g = '(%s) ' % clef + ' '.join(parts) + ' ' + amen_of(seq, amen) + ' (::)'
    hdr = ('name:%s;\noffice-part:Hymnus;\nmode:%s;\nbook:%s;\ngregobase:%s;\n'
           'commentary:The melody of the first stanza (%s) set to every stanza; the words of stanzas 2-%d from %s%s;\n%%%%\n') % (
        re.sub(r'[;…]', '', inc)[:60], mode, src, gb, src, len(sts), tsrc, note_ad)
    open('gabc/op-hyf-%s.gabc' % cid, 'w', encoding='utf-8').write(hdr + g + '\n')
    return len(sts), ''

def amen_only(c):
    # a hymn already whole: the same, with its Amen in notes where the file has it without (the rule above)
    cid, inc, typ, mode, src, gb, f = c[:7]
    raw = open(f, encoding='utf-8').read()
    hdr, body = (raw.split('%%', 1) if '%%' in raw else ('', raw))
    clef, seq, mwords, amen = melody(f)
    if amen and amen[0].strip(): return False
    body = re.sub(r'\s*A\(\s*\)\s*men\.?\(\s*\)\s*(\(::\))?\s*$', '', body.strip())
    g = body.rstrip() + ' ' + amen_of(seq, None) + ' (::)'
    h = ('name:%s;\noffice-part:Hymnus;\nmode:%s;\nbook:%s;\ngregobase:%s;\ncommentary:%s;\n%%%%\n') % (
        re.sub(r'[;…]', '', inc)[:60], mode, src, gb, 'The Amen in notes as the Antiphonarium O.P. (1933) gives it to its hymns (the final, the note above it, the final; the note below, the final)')
    open('gabc/op-hyf-%s.gabc' % cid, 'w', encoding='utf-8').write(h + g + '\n')
    return True

# the Tantum ergo of Good Friday is the fifth stanza of the Pange lingua; whole, it is the last two (op-pange-iii)
pg = open('gabc/op-pange-iii.gabc', encoding='utf-8').read().split('%%', 1)[1]
te = re.search(r'5\. (Tan.*?)A\(\)men\.\(\)', pg, re.S).group(1).replace('6. Ge', '2. Ge')
clef0 = re.match(r'\s*\(([cf]b?\d)\)', pg).group(1)
open('gabc/op-hyf-op-tantum-iii.gabc', 'w', encoding='utf-8').write(
    'name:Tantum ergo;\noffice-part:Hymnus;\nmode:3;\nbook:Ecclesiasticum Officium O.P. Triduo ante Pascha (1927), pp. 72-74 (the last two stanzas of the Pange lingua);\n'
    'commentary:Whole: the two stanzas, as at Benediction; Good Friday sings the first only (1927, p. 206). The Amen in notes as the Antiphonarium O.P. (1933) gives it;\n%%\n'
    + '(%s) %s A(ded)men.(cd) (::)\n' % (clef0, te.strip()))

# Gloria laus: the refrain and the verses of the two brethren, each answered by the choir (Processionarium O.P. 1913, p. 30;
# gabc/op13-glorialaus.gabc and -v1..v3, as Holy Week sings them), in one
def body_of(f):
    b = open(f, encoding='utf-8').read().split('%%', 1)[-1].strip()
    return re.sub(r'^\s*\([cf]b?\d\)\s*', '', b), (re.match(r'^\s*\(([cf]b?\d)\)', b) or [None, None])[1]
gl = ['gabc/op13-glorialaus.gabc'] + sorted(f for f in os.listdir('gabc') if re.match(r'op13-glorialaus-v\d+\.gabc$', f) and not f.startswith('gabc/'))
parts_, clef_ = [], None
for f in gl:
    f = f if f.startswith('gabc/') else 'gabc/' + f
    b, cl = body_of(f)
    if clef_ is None: clef_ = cl; parts_.append('(%s) ' % cl + b)
    else: parts_.append(('(%s) ' % cl if cl and cl != clef_ else '') + b)
open('gabc/op-hyf-op13-glorialaus.gabc', 'w', encoding='utf-8').write(
    'name:Gloria laus;\noffice-part:Hymnus;\nmode:1;\nbook:Processionarium O.P. (1913), p. 30;\n'
    'commentary:The whole hymn as it is sung on Palm Sunday: the refrain, then each verse sung by two brethren and answered by the choir with Gloria laus;\n%%\n'
    + ' '.join(parts_) + '\n')

done, fail, amen_fixed = [], [], []
EXTRA = {}
for c in L:
    if c[2] != 'Hymnus' or c[0] in SKIP or c[0].startswith('op-hy'): continue
    body = open(c[6], encoding='utf-8').read()
    if c[0] == 'op-tantum-iii': continue
    if re.search(r'(^|[\s(])[2-9]\.\s', body.split('%%')[-1]) or len(melody(c[6])[2]) > 30:   # already whole
        if amen_only(c): amen_fixed.append(c[0])
        continue
    n, why = build(c)
    (done if n else fail).append((c[0], c[1][:40], n or why))
    if not n:
        # the stanzas that could not be set in notes are shown as text below the first (the library), from the same source
        clef, seq, mwords, amen = melody(c[6])
        mtext = ' '.join(''.join(w) for w in mwords); first = re.findall(r'[a-z]+', norm(mtext))[:8]
        for lst in [office_words(key(mtext), first)] + list(TX.values()):
            for v in lst:
                if difflib.SequenceMatcher(None, first, re.findall(r'[a-z]+', norm(' '.join(v[1][0])))[:8]).ratio() >= 0.75 and c[0] not in EXTRA:
                    EXTRA[c[0]] = [v[0], [l for st in v[1][1:] for l in st + ['']]]
json.dump(EXTRA, open('tools/hymns/extra_text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('amen added to', len(amen_fixed), 'whole hymns; text below the notes for', len(EXTRA))
rep = ['whole: %d' % len(done)] + ['  %s %s (%s stanzas)' % x for x in done] + ['not done: %d' % len(fail)] + ['  %s %s: %s' % x for x in fail]
open('tools/hymns/report.txt', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print('whole', len(done), 'not done', len(fail))
for x in fail: print(' ', x)
