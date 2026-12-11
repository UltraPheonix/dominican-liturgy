"""The missing initial letters of the chants, from the Breviary's text (Joseph, 11 Dec 2026).

A chant whose large initial was not read begins with a cut word ("mnes sitientes venite" for Omnes). Its words from the
second on are looked up in the 1909 Breviary's text: the site's 1909 Office (office1909_text.txt) and the Breviary as
the laptop's OCR read it (../results/breviarium_1909_v1, _v2). Where they are found, the word before them in the
Breviary, ending in the chant's cut word with one letter more in front, gives the letter. Only the letter is taken:
the chant keeps its own words as the 1862 book prints them (no accents added).
Then every piece is looked up in GregoBase again, the GABC drafts and report.html are written again (no page is read
again). Writes chants/<tome>/pieces.json, chants/<tome>/new/*.gabc, chants/report.html.
"""
import json, os, re, glob, unicodedata, collections
import chantreader as CR

HERE = os.path.dirname(os.path.abspath(__file__))


def nw(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', w.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('v', 'u'))


lines = open(os.path.join(HERE, 'office1909_text.txt')).read().split('\n')
for f in glob.glob(os.path.join(HERE, '..', 'results', 'breviarium_1909_v*', '*.json')):
    try:
        for b in json.load(open(f)):
            if isinstance(b, dict) and b.get('text'): lines.append(b['text'])
    except Exception:
        pass
# the Breviary's text without spaces (so that a word the recogniser split, "ve niet", still matches), with for each
# letter whether a word begins there
def ns(t):
    return ''.join(nw(w) for w in t.split())
big, starts = [], []
for ln in lines:
    ws = [nw(w) for w in ln.split()]
    for w in ws:
        if not w: continue
        big.append(w); starts.append(True); starts.extend([False] * (len(w) - 1))
    big.append('|'); starts.append(False)
BIG = ''.join(big)
print('Breviary lines', len(lines), 'letters', len(BIG))


def initial_from_breviary(text):
    """The letter before the chant's words (cut of their initial) in the Breviary, if that is where a word begins
    and every place they are found gives the same letter."""
    key = ns(text)[:16]
    if len(key) < 12: return None, 'too short'
    found = set(); i = BIG.find(key)
    while i != -1 and len(found) < 4:
        if i > 0 and BIG[i - 1].isalpha() and starts[i - 1]: found.add(BIG[i - 1])
        i = BIG.find(key, i + 1)
    if len(found) == 1: return found.pop().upper(), 'found'
    return None, ('not found' if not found else 'two letters possible')


stat = collections.Counter()
for tome in ('t1', 't2'):
    f = os.path.join(CR.OUT, tome, 'pieces.json')
    if not os.path.exists(f): continue
    pieces = json.load(open(f))
    for p in pieces:
        if 'initial letter not read' not in p.get('check', []): continue
        L, how = initial_from_breviary(p['text'])
        if not L: stat[how] += 1; continue
        # the search ran on letters with v as u and j as i: a capital before a vowel is V or J (Verbum, Juste)
        nxt = (p['text'].strip()[:1] or 'x').lower()
        if L == 'U' and nxt in 'aeiouæœ': L = 'V'
        if L == 'I' and nxt in 'aeiouæœ': L = 'J'
        # the letter goes in front of the first syllable of the GABC: "(c4) ervi(fg)" -> "(c4) Servi(fg)"
        g = p['gabc']
        m = re.match(r'^(\([cf]b?[1-4]\)\s*)(\S)', g)
        if not m: stat['gabc odd'] += 1; continue
        first_ch = m.group(2)
        g = m.group(1) + L + (first_ch.lower() if first_ch.isupper() else first_ch) + g[m.end():]
        p['gabc'] = g; p['check'] = [c for c in p['check'] if c != 'initial letter not read'] + ['initial from the Breviary text: ' + L]
        p['text'] = (L.lower() + p['text']).strip(); p['initial'] = L
        stat['initial found'] += 1
    # look up in GregoBase again, now with the whole first word
    for n, p in enumerate(pieces):
        if p['status'] == 'no chant': continue
        text, notes = CR.gabc_text_notes(p['gabc'])
        f2 = CR.find_in_gb(text, notes)
        if f2:
            if p['status'] == 'new': stat['now found in GregoBase'] += 1
            p['status'] = 'in GregoBase'; p['gregobase'] = {'id': f2[1]['id'], 'book': f2[1]['book'], 'page': f2[1]['page'], 'incipit': f2[1]['inc'],
                                                             'words': round(f2[2], 2), 'notes': round(f2[3], 2)}
            p.pop('file', None)
        elif p['status'] == 'new' and p.get('file'):
            hdr = ['name:' + ' '.join(text.split()[:4]).capitalize() + ';',
                   'book:Antiphonarium Sacri Ordinis Praedicatorum (Jandel), 1862, %s, pdf page %d;' % ('pars prima' if tome == 't1' else 'pars secunda', p['pdf_page']),
                   'commentary:%s;' % p['heading'].replace(';', ','), 'transcriber:chant reader (draft, not yet checked against the scan);', '%%']
            open(os.path.join(CR.OUT, tome, 'new', p['file'] + '.gabc'), 'w').write('\n'.join(hdr) + '\n' + p['gabc'] + '\n')
    json.dump(pieces, open(f, 'w'), ensure_ascii=False, indent=0)
    c = collections.Counter(p['status'] for p in pieces)
    print(tome, dict(c))
print(dict(stat))
CR.report()
