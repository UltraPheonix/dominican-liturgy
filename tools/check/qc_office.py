#!/usr/bin/env python3
# The quality check of both Offices as the page shows them (Joseph, 17 Dec 2026): nothing abbreviated; the antiphon whole before
# and after every psalm; the prayers with their endings; priest / no priest and alone / in choir the same everywhere; rubrics only
# where they apply; Latin and English alike, line by line; every psalm with its Glória Patri.
#   python3 tools/check/qc_office.py [1954|1909] [-v] [-n EXAMPLES] [--days REGEX]
# Prints counts and examples; the exit code is the number of kinds that still have faults (QUIET ones excepted).
import collections, json, glob, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PREP = 'English in preparation'
# the rubrics of bearing (tools/office/posture.py) are shown on purpose (Joseph, 17 Dec 2026: "Rubrics should also be included about bowing,
# kneeling, sitting, heads covered, uncovered, everything, much like the mass"); each must name a paragraph of the Cæremoniale that is on the site
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'caer')
RT = ''.join(open(os.path.join(_D, f), encoding='utf-8').read() for f in os.listdir(_D))   # the paragraphs of the Cæremoniale, by hundreds
def BEAR(b):
    m = re.search(r' ⟨(\w+)⟩</n>$', b)
    return bool(m) and '"caer-%s":' % m.group(1) in RT
def na(s):
    s = re.sub(r'<br> ?', ' ', s); s = re.sub(r'<[^>]+>|⟦\w*⟧', '', s).lower().replace('æ', 'e').replace('ǽ', 'e').replace('œ', 'e').replace('j', 'i')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)); return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', s)).strip()
def flag(l): m = re.match(r'^⟦(\w*)⟧', l); return m.group(1) if m else ''
def bare(l): return re.sub(r'^⟦\w*⟧', '', l)
def sign(l): m = re.match(r'^(<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r>|<[hn]>|<r>[^<]*</r>(?= )|§)', bare(l)); return re.sub(r'br\.', '', m.group(1)).replace('Blessing', 'Benedictio') if m else ('<r>' if bare(l).startswith('<r>') else '')
ABBR = [('cue "Glória."', r'(?:^|[.!?—] )Glória(?: Patri)?\.(?: |$)'), ('prayer ending cut short', r'(?:^|[.:;,!?] )(?:Per(?: eú[mn]dem)?(?: Christum)?(?: D[óo]minum)?(?: nostrum)?|Qui (?:vivis|tecum)(?: vivit)?)\.$'),
        ('…', r'\.\.\.|…'), ('ut supra / pag.', r'\but (?:supra|infra)\b|\bpag\. ?\d'), ('T. P.', r'T\. ?P\.|Temp\. Pasch'), ('V. or R. in the line', r'(?:^|[.:!?] )[VR]\. [A-ZÆŒ]'), ('N. for a name', r'\bN\.'), ('~ in præparatione', r'præparatione')]
EABBR = [('EN cue', r'(?:^|[.!?—] )Glory be\.(?: |$)'), ('EN …', r'\.\.\.|…'), ('EN T. P.', r'In Paschaltide, alle'), ('EN as above', r'\bas above\b|\bp(?:age|\.) ?\d'), ('EN V. or R.', r'(?:^|[.:!?] )[VR]\. [A-Z]'), ('EN ending', r'[Tt]hrough (?:our Lord|the same|Christ)\.?$|[Ww]ho lives? (?:with You|and reigns?)\.?$')]
KEEP = re.compile(r'genufle|^dies infra octavam|^preces feriales|^hodie|^hic (?:non|nunquam) dicitur gloria|^pater noster|^prelatus|^chorus|^oratio absque oremus|^de s p n dominico|^credo in deum secreto|^oremus|^ad duos priores versus|^non fiant prostr')
def main():
    a = sys.argv[1:]; rites = [x for x in a if x in ('1954', '1909')] or ['1954', '1909']; ex = int(a[a.index('-n') + 1]) if '-n' in a else 3
    days = re.compile(a[a.index('--days') + 1]) if '--days' in a else None; bad = 0
    for rite in rites:
        base = os.path.join(R, 'data', 'office1909' if rite == '1909' else 'office'); com = {}
        com = json.load(open(base + '/common.json', encoding='utf-8')); com = com.get('b', com)   # (both Offices share their texts there since 25 Dec 2026; for 1954 this check had not seen them)
        F = collections.defaultdict(collections.Counter); W = {}; n = cells = 0
        def note(kind, what, where): F[kind][what[:170]] += 1; W.setdefault((kind, what[:170]), where)
        for f in sorted(glob.glob(base + '/20*/*.json')):
            D = json.load(open(f, encoding='utf-8')); date = f[-15:-5].replace('/', '-')
            if rite == '1954' and D.get('src') != 'b24a': continue
            if days and not days.search(date): continue
            n += 1; special = bool(re.search(r'in C[eæ]na|Parasceve|Sabbat\w+ Sanct|Resurrect|infra (?:Hebdomadam|Octavam) Pasch|Omnium Fidelium', ' '.join(D.get('t') or []), re.I)) or date[5:] == '11-02'
            for h, rows in D['h'].items():
                if h == 'Defunctorum': continue          # the Office of the Dead on the Anniversaries: no Glória Patri, three prayers with one ending, its rubrics always shown
                T = []
                for r in rows:
                    la = D['b'].get(r[0]); la = com.get(r[0], '') if la is None else la
                    en = D['b'].get(r[1]) if len(r) > 1 and r[1] else ''; en = com.get(r[1], '') if en is None else en
                    L, E = la.split('\n'), en.split('\n'); cells += 1; at = '%s %s' % (date, h); sp = special or 'Quando Missa celebratur' in L[0] or (h in ('Vespera', 'Completorium') and date[5:] == '11-01')
                    same = la == en                                  # no English at all yet
                    if len(L) != len(E): note('Latin and English: a different number of lines', L[0] + ' %d/%d' % (len(L), len(E)), at)
                    for i, l in enumerate(L):
                        b = bare(l); fl = flag(l); e = E[i] if i < len(E) else ''
                        if not b.strip() or b.startswith('§'): continue
                        if 'f' not in fl and not (sp and b.startswith('<n>')):
                            for k, rx in ABBR:
                                if re.search(rx, re.sub(r'<[^>]+>', '', b).replace('S. P. N. ', '').replace('D. N. J. C.', '')) and not re.search(r'Per Christum Dóminum nostrum\.$|Per eúmdem Christum Dóminum nostrum\.$', b) and not (b.startswith('<h>') or (k.startswith('ut ') and sp)): note(k, b, at)
                        if b.startswith('<n>') and 'f' not in fl and 'an' not in fl and not re.match(r'^<n>\d', b) and not sp and not KEEP.search(na(b)) and 'præparatione' not in b and not BEAR(b): note('a rubric always shown', b, at)
                        if not same and len(L) == len(E) and e.strip():
                            if flag(e) != fl: note('Latin and English: other options', b, at)
                            if sign(l) != sign(e): note('Latin and English: other signs', b[:70] + ' ## ' + e[:70], at)
                            if 'f' not in fl and PREP not in e:
                                for k, rx in EABBR:
                                    if re.search(rx, re.sub(r'<[^>]+>', '', e)): note(k, e, at)
                            if bool(re.search(r' \* ', b)) != bool(re.search(r' \* ', e)) and PREP not in e and re.match(r'^<r>(?:Ant\.|[℣℟])', b): note('Latin and English: the star in one only', b[:80] + ' ## ' + e[:80], at)
                            if b.count('<br>') and e.count('<br>') not in (0, b.count('<br>')): note('Latin and English: other verses in a strophe', b[:80] + ' ## ' + e[:80], at)
                            if 'llelúia' in b and not re.search('llelu', e) and PREP not in e and b.count(' ') < 25: note('Latin and English: the Alleluia in one only', b[:80] + ' ## ' + e[:80], at)
                        if PREP in e or (not same and b.strip() and not e.strip()): note('~ English still missing', '(line)', at)
                        if na(b) in ('oremus',) and i + 1 < len(L) and not sp:
                            p = na(L[i + 1]); k = i + 1
                            while k + 1 < len(L) and L[k + 1].strip() and not re.match(r'^<r>|^<n>|^⟦\w*⟧<[rn]>', L[k + 1]): k += 1
                            if not re.search(r'(?:secula seculorum|christum dominum nostrum|christus dominus noster|dominum nostrum)$', na(L[k])): note('a prayer without its ending', bare(L[k])[-110:], at)
                            elif not (k + 1 < len(L) and na(L[k + 1]) == 'amen'): note('a prayer without Amen', bare(L[k])[-80:], at)
                    lines = [x for x in zip(L, E + [''] * (len(L) - len(E)))]
                    T.append((L, at, sp))
                    if na(L[0]) and re.match(r'^<h>Lectio (?:[ivxj]+)</h>', L[0]) and h == 'Matutinum' and not sp:
                        j = ' | '.join(na(x) for x in L)
                        if 'iube domne' not in j or 'iube domine' not in j: note('a lesson without Jube domne', L[0], at)
                        if 'benedictio' not in j: note('a lesson without its Blessing', L[0], at)
                        if not re.search(r'deo gratias(?:$| \|)', j) and 'preparatione' not in j: note('a lesson without Deo grátias', L[0], at)
                    k = [i for i, l in enumerate(L) if na(l) == 'dominus vobiscum']
                    for i in k:
                        if not sp and 's' not in flag(L[i]): note('Dóminus vobíscum without the choice', L[0], at)
                # psalms: the antiphon whole before and after, the Glória Patri after each
                flat = [(bare(x), at_, sp_) for L, at_, sp_ in T for x in L if x.strip()]
                op = None; ps = 0; gp = True; last = None
                for i, (x, at_, sp_) in enumerate(flat):
                    if re.match(r'^<r>Ant\.</r>', x):
                        t = na(x)
                        if ps and op is not None:
                            if t != op and not sp_ and 'preparatione' not in op + t and not (op + ' alleluia' == t): note('the antiphon after the psalm is not the one before it', x[:120], at_)
                            op = None; ps = 0; pend = None
                        else: op = t; ps = 0
                    elif re.match(r'^<r>(?:Psalmus|Canticum)\b', x) or x.startswith('§'):
                        if x.startswith('§') or True: ps += x.startswith('§')
                        if x.startswith('§') and op is None and not sp_ and not re.search(r'116|<r>Psalmus 129</r>', flat[i - 1][0]) and not any('præparatione' in y[0] for y in flat[max(0, i - 60):i]): note('a psalm without its antiphon', (flat[i - 1][0])[:80], at_)
                        if x.startswith('§') and not sp_ and '<r>Psalmus 129</r>' not in flat[i - 1][0]:      # De profundis for the dead at the Pretiosa: no antiphon, Réquiem ætérnam at the end
                            nx = [na(y[0]) for y in flat[i + 1:i + 4]]
                            if not any(y.startswith('gloria patri') for y in nx) and not any(y.startswith('non dicatur gloria') or 'non dicitur gloria' in y or 'nunquam dicitur' in y for y in nx): rite == '1954' and note('a psalm without Glória Patri', flat[i - 1][0][:80], at_)
                    elif x.startswith('<h>') and ps and op is not None and not sp_ and 'Symbolum' not in x: note('a psalm whose antiphon is not repeated', op[:100], at_); op = None; ps = 0
        print('== %s: %d days, %d pieces' % (rite, n, cells))
        for k, c in sorted(F.items(), key=lambda x: (x[0].startswith('~'), -sum(x[1].values()))):
            print('%7d  %-58s (%d different)' % (sum(c.values()), k, len(c))); bad += not k.startswith('~')
            if not k.startswith('~'):
                for w, m in c.most_common(ex): print('            %d× %s  [%s]' % (m, w, W[(k, w)]))
    print('%d kinds of fault' % bad); sys.exit(min(bad, 99))
if __name__ == '__main__': main()
