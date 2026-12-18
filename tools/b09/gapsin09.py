# Duet's fills of the 1909 gaps (tools/b09/fix/gaps09_fill.json, PRs 43-55) put into the finished days: each fill names its place
# (date|Hour|cell|line), the page it rests on, and whether it was checked on the page image. Only fills checked on the image are taken;
# a fill whose place no longer holds a line "in præparatione" (the day was rebuilt since) is left and listed.
#   python3 tools/b09/gapsin09.py FILL.json [--check]        then tools/office/en_in.py 1909 and tools/office/after.sh 1909
import json, os, re, sys, collections
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R + '/tools/office/b24')
import finish24 as F
PREP = F.PREP
def en_line(l):
    fl = re.match(r'^(⟦\w*⟧)?', l).group(0)
    if fl and not re.match(r'^⟦\w*⟧<r>', l): return fl + en_line(l[len(fl):])
    m = re.match(r'^(⟦\w*⟧)?(<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> )', l)
    if m: return (m.group(1) or '') + m.group(2) + PREP
    if re.match(r'^(⟦\w*⟧)?<r>[^<]*</r>$', l): return re.sub(r'<r>[^<]*</r>', '<r>%s</r>' % PREP, l)
    if not l.strip(): return l
    return PREP
MACH = '--machine' in sys.argv     # fills read from the machine reading, the words where it and Duet differ settled on the page image: put in, and the Hour marked
                                   # as the build marks machine-read pieces (Joseph, 12 Dec 2026: "Live now, marked")
KIND = [(r'^(?:⟦\w*⟧)?<h>Lectio', 'Lectio', 'Lesson'), (r'^(?:⟦\w*⟧)?<h>Responsorium', 'Responsorium', 'Responsory'), (r'^(?:⟦\w*⟧)?<r>Ant\.', 'Antiphona', 'Antiphon'),
        (r'^(?:⟦\w*⟧)?<h>Capitulum', 'Capitulum', 'Chapter'), (r'^(?:⟦\w*⟧)?<h>Hymnus', 'Hymnus', 'Hymn'), (r'^(?:⟦\w*⟧)?<h>Oratio', 'Oratio', 'Prayer')]
def main():
    fills = json.load(open(sys.argv[1], encoding='utf-8')); check = '--check' in sys.argv; marks = collections.defaultdict(list)
    C = json.load(open(R + '/data/office1909/common.json', encoding='utf-8')); st = collections.Counter(); left = []; files = {}
    for key, v in sorted(fills.items()):
        if v.get('checked') != 'image' and not (MACH and v.get('checked') == 'machine'): st['not checked on the image: left'] += 1; continue
        date, hour, cell, line = key.split('|'); cell, line = int(cell), int(line)
        f = '%s/data/office1909/%s/%s.json' % (R, date[:4], date[5:])
        if f not in files: files[f] = json.load(open(f, encoding='utf-8'))
        D = files[f]; B = D.setdefault('b', {}); get = lambda k: B.get(k, C.get(k, ''))
        rows = D['h'].get(hour) or []
        if cell >= len(rows): left.append((key, 'no such piece')); continue
        A = get(rows[cell][0]).split('\n'); E = get(rows[cell][1]).split('\n') if len(rows[cell]) > 1 else []
        if line >= len(A) or 'præparatione' not in A[line]:
            hits = [i for i, l in enumerate(A) if 'præparatione' in l]
            if len(hits) == 1 and abs(hits[0] - line) <= 3: line = hits[0]; st['place moved by a line or two'] += 1
            else: left.append((key, 'no gap there now')); continue
        new = v['la'].split('\n'); fl = re.match(r'^(⟦\w*⟧)?', A[line]).group(0)
        new = [fl + x if fl and not x.startswith('⟦') else x for x in new]
        if len(E) == len(A): E[line:line + 1] = [en_line(x) for x in new]
        A[line:line + 1] = new
        # an antiphon put before its psalm is said again after it, after the last psalm under it (the next pieces may be its other psalms)
        rep = None
        if len(new) == 1 and re.match(r'^(?:⟦\w*⟧)?<r>Ant\.</r> ', new[0]) and any(re.match(r'^<r>(?:Psalmus|Canticum)', x) for x in A[line + 1:]) \
                and not any(re.match(r'^(?:⟦\w*⟧)?<r>Ant\.</r> ', x) for x in A[line + 1:]):
            k = cell
            while k + 1 < len(rows):
                T_ = get(rows[k + 1][0])
                if re.search(r'(?m)^<r>(?:Psalmus|Canticum)', T_) and not re.search(r'(?m)^(?:⟦\w*⟧)?<r>Ant\.</r>|præparatione', T_): k += 1
                else: break
            rep = (k, new[0])
        la, en = '\n'.join(A), '\n'.join(E)
        i, j = F.hid(la), F.hid('en' + en)
        if la == en: j = i
        B[i] = la; B[j] = en; rows[cell] = [i, j]; st['filled'] += 1
        if v.get('checked') == 'machine':
            k_ = next(((a_, b_) for rx, a_, b_ in KIND if re.match(rx, A[0]) or re.match(rx, new[0])), ('Pars', 'Part'))
            marks[(f, hour)].append((k_, 'vol. %s, pdf p. %s' % (v.get('vol'), v.get('pdf'))))
        if rep:
            k, a_ = rep; A2 = get(rows[k][0]).split('\n'); E2 = get(rows[k][1]).split('\n') if len(rows[k]) > 1 else []
            if re.match(r'^(?:Sicut erat|§\d)', A2[-1]):
                n_ = len(A2); A2.append(a_)
                if len(E2) == n_: E2.append(en_line(a_))
                la, en = '\n'.join(A2), '\n'.join(E2); i, j = F.hid(la), F.hid('en' + en)
                if la == en: j = i
                B[i] = la; B[j] = en; rows[k] = [i, j]; st['antiphon said again after its psalm(s)'] += 1
    for (f, hour), L in marks.items():
        D = files[f]; B = D.setdefault('b', {}); ks = []
        for k_, _ in L:
            if k_ not in ks: ks.append(k_)
        src = '; '.join(sorted({s_ for _, s_ in L}))
        la = '⟦f⟧<n>Ex lectióne machinæ, nondum cum libro collátæ: %s (Brev. S.O.P. 1909 %s).</n>' % (', '.join(k[0] for k in ks), src)
        en = '⟦f⟧<n>Machine reading of the 1909 Breviary, not yet checked against the book: %s (1909 Breviary %s).</n>' % (', '.join(k[1] for k in ks), src)
        i, j = F.hid(la), F.hid('en' + en); B[i] = la; B[j] = en; D['h'][hour].insert(0, [i, j]); st['Hours marked as machine reading'] += 1
    if not check:
        for f, D in files.items(): json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('gapsin09:', dict(st)); print('left:', len(left), collections.Counter(w for _, w in left))
    for k, w in left[:40]: print('  ', k, w)
if __name__ == '__main__': main()
