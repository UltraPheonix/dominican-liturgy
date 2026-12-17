"""psalter_fix.py : the machine reading of the 1924 Psalter corrected against the page (17 Dec 2026).

Three witnesses were compared word by word: the machine reading (psalms24.json), the second reading (Vision) of the same page, and Divinum
Officium's psalter; every word that differed was then read on the page image. What the book prints is kept, also where it leaves an accent
out ("percussisti", "opera") or sets one too many ("óves", "vía"); a misprint of the book is corrected only with its note.

fix/psalter_words.json: [[part, verse index, reading, what the page prints, pdf page, (note)]]. The ids of the psalm parts do not change.
fix/psalter_words2.json (17 Dec 2026, second comparison: every verse beside the same verse elsewhere in the book and in the Breviary of 1909;
Joseph, 17 Dec 2026: a word printed wrongly is corrected, with a note): misprints of an accent or a letter, the sign of the flex read as a
star, and the stars worn away on the page, whose place is printed empty.
Run after psalter24.py (it changes nothing when the text is already right)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

def plain(s):
    import unicodedata
    s = ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'<[^>]+>', '', s).lower().replace('æ', 'e').replace('œ', 'e').replace('ae', 'e').replace('j', 'i')) if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s)
def english(P):
    """the English (Douay) of a verse that has none: the same Latin verse elsewhere in this Psalter, in the 1909 Office or in the former one"""
    import glob
    PREP = 'English in preparation'
    ix = {plain(a): e for a, e in (          # verses the other Psalters divide otherwise: the Douay text
        ('Quóniam tu es, qui extraxísti me de ventre: * spes mea ab ubéribus matris meæ.', 'For thou art he that hast drawn me out of the womb: * my hope from the breasts of my mother.'),
        ('In te projéctus sum ex útero: † de ventre matris meæ Deus meus es tu, * ne discésseris a me:', 'I was cast upon thee from the womb: † from my mother\'s womb thou art my God, * depart not from me.'),
        ('Nunc ígitur, Deus noster, confitémur tibi, * et laudámus nomen tuum ínclytum.', 'Now therefore, our God, we give thanks to thee, * and we praise thy glorious name.'),
        ('Adonái, Dómine, magnus es tu, et præclárus in virtúte tua, * et quem superáre nemo potest.', 'O Adonai, Lord, great art thou, and glorious in thy power, * and no one can overcome thee.'),
        ('Innova signa, et immúta mirabília. * Glorífica manum, et bráchium dextrum.', 'Renew thy signs, and work new miracles. * Glorify thy hand, and thy right arm.'),
        ('Et hæreditábis eos, * sicut ab inítio.', 'And thou shalt inherit them * as from the beginning.'))}
    for r in P.values():
        for a, e in zip(r.get('verses') or [], r.get('en') or []):
            if e and PREP not in e: ix.setdefault(plain(a), e)
    for f in sorted(glob.glob(os.path.join(REPO, 'data/office1909/psalter/*.json'))) + sorted(glob.glob(os.path.join(REPO, 'data/office/psalter/[0-4][0-9].json'))):
        J = json.load(open(f, encoding='utf-8'))
        for k in J if isinstance(J, dict) else ():
            k2 = k.replace('.L', '.E', 1)
            if k2 == k or k2 not in J: continue
            a, e = J[k].split('\n'), J[k2].split('\n')
            if len(a) == len(e):
                for x, y in zip(a, e):
                    y = re.sub(r'\([A-Za-z ]+\) ?', '', re.sub(r'^<n>[^<]*</n>\s*', '', y)); x = re.sub(r'\([A-Za-z ]+\) ?', '', re.sub(r'^<n>[^<]*</n>\s*', '', x))
                    if y.strip() and PREP not in y and x != y: ix.setdefault(plain(x), y)
    n = left = 0; import difflib; keys = list(ix)
    for r in P.values():
        if not r.get('verses') or not r.get('en'): continue
        for i, a in enumerate(r['verses']):
            if i < len(r['en']) and r['en'][i] and PREP not in r['en'][i]: continue
            k = plain(a); e = ix.get(k)
            if not e:                                    # the same verse with another spelling (hereditátem / hæreditátem)
                c = difflib.get_close_matches(k, [x for x in keys if abs(len(x) - len(k)) < 8 and x[:4] == k[:4]], 1, .93); e = ix[c[0]] if c else None
            while len(r['en']) <= i: r['en'].append(PREP)
            if e: r['en'][i] = e; n += 1
            else: left += 1; r['en'][i] = PREP; print('   no English:', a[:100])
    return n, left
def main():
    fp = os.path.join(HERE, 'psalms24.json')
    P = json.load(open(fp, encoding='utf-8')); n = same = 0; done = set()
    W2 = json.load(open(os.path.join(HERE, 'fix', 'psalter_words2.json'), encoding='utf-8')); again = {(x[0], x[1]) for x in W2}
    for x in json.load(open(os.path.join(HERE, 'fix', 'psalter_words.json'), encoding='utf-8')) + W2:
        key, i, a, b = x[:4]; v = P[key]['verses'][i]
        wd = ' † ' not in b          # a word is matched whole; a sign of the flex with some letters before and after it
        rx = re.compile((r'(?<![^\W\d_])' if wd and a[0].isalpha() else '') + re.escape(a) + (r'(?![^\W\d_])' if wd and a[-1].isalpha() else ''))
        if rx.search(v) and not (b in v and a in b): P[key]['verses'][i] = rx.sub(b, v); n += 1; done.add(key)
        elif b in v or (key, i) in again: same += 1       # (put right again by the second list)
        else: raise SystemExit('%s verse %d: %r not found in %r' % (key, i, a, v))
    for r in P.values():
        if r.get('la') and r.get('en_id') == r['la']: r['en_id'] = r['la'] + 'e'            # the English had the Latin's own id, and was lost
    print('psalter_fix: English of %d verses found; %d still without' % english(P))
    json.dump(P, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    d = os.path.join(REPO, 'data', 'office', 'psalter'); S = {}
    for key, r in P.items():
        if r.get('lines'): continue
        sh = r['la'][:2]
        if sh not in S: S[sh] = json.load(open(os.path.join(d, sh + '.json'), encoding='utf-8'))
        lab = lambda k: ('<n>%d:%d</n> ' % (r['psalm'], k)) if (k and r['psalm'] and not r['head'].startswith('Canticum')) else ''
        S[sh][r['la']] = '\n'.join(lab(k) + v for k, v in zip(r['nums'], r['verses']))
        if r.get('en'): S[sh][r['en_id']] = '\n'.join(lab(k) + v for k, v in zip(r['nums'], r['en']))
    for sh, m in S.items(): json.dump(m, open(os.path.join(d, sh + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('psalter_fix: %d corrections made, %d already there; %d parts' % (n, same, len(done)))

if __name__ == '__main__': main()
