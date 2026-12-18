# Paschal time in the 1909 Office: every feast of nine lessons has one Nocturn (Rubr. gen. § X n. 2, vol. 1 p. xlj, pdf 45: 'Festa quælibet
# Simplicia, et supra, tria semper Nocturna habebunt in Matutinis ... præterquam tempore Paschali, quo unicum semper est Nocturnum, cum
# Psalmis tribus, et tribus Lectionibus, ac Responsoriis tribus.'). The days were built with three Nocturns; this puts the one Nocturn in
# their place, in the finished form (as finish09.py writes it), keeping the rest of each day as it is.
#   python3 tools/b09/pasch09.py [DATE ...] [--check]        then tools/office/en_in.py 1909 and tools/office/after.sh 1909
# The Nocturn is built by build.py (pasch_noct9, fix/pasch09.json): the Paschal form the book prints, or the feast's printed rubric for its
# three lessons with the Paschal Common; what the page does not settle stays marked (in præparatione).
import collections, datetime, glob, json, os, re, sys
H_ = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H_, '..', '..'))
sys.path[:0] = [H_, os.path.join(R, 'tools', 'office', 'b24')]
import build as b
import finish09 as G
F = G.F
def en1954():
    EN = {}
    for f in sorted(glob.glob(R + '/data/office/20*/*.json')):
        D = json.load(open(f, encoding='utf-8'))
        if D.get('src') != 'b24a': continue
        for h, rows in D['h'].items():
            for r in rows:
                A, E = D['b'][r[0]].split('\n'), D['b'][r[1]].split('\n')
                if len(A) == len(E):
                    for k, (a, e) in enumerate(zip(A, E)):
                        if G.ALL.match(G.plain(a)) or (A[0].startswith('<h>Responsori') and k > 1 and a.startswith('<r>℟')): continue
                        if e.strip() and G.PREP not in e and not a.startswith('§') and G.plain(a) != G.plain(e): EN.setdefault((G.F_kind(a), G.plain(a) + G.DG(a)), re.sub(r'^⟦\w*⟧', '', e))
    return EN
def finish_rows(texts, h, EN):
    """finish09's treatment of the pieces of one Hour (no prayers among them: a Nocturn)"""
    out = []
    for a, b_ in texts:
        A, E = a.split('\n'), b_.split('\n')
        if len(A) != len(E): E = ['' if not x.startswith('§') else x for x in A]
        E = [y if y.startswith('§') or not x.startswith('§') else x for x, y in zip(A, E)]
        for L in G.parts(G.cell([(x, y) for x, y in zip(A, E)], h, lambda *w: None)):
            Q = []
            for a2, e in L:
                fl = re.match(r'^(⟦\w*⟧)?', a2).group(0); bb = a2[len(fl):]; g = re.sub(r'^⟦\w*⟧', '', e)
                if bb.strip() and not bb.startswith('§') and (not g.strip() or G.PREP in g or (G.F_kind(bb), G.plain(bb) + G.DG(bb)) in EN):
                    x = EN.get((G.F_kind(bb), G.plain(bb) + G.DG(bb))); m = re.match(r'^<([rh])>([^<]*)</\1>$', bb)
                    if not x and m and not re.match(r'^[℣℟]', m.group(2)):
                        t = F.ref_en(m.group(2).rstrip('.').replace('1. ', '1 ').replace('2. ', '2 ')); x = t and '<%s>%s</%s>' % (m.group(1), t, m.group(1))
                    if re.match(r'^(?:<r>℟\.</r> )?Amen\.$', bb): g = bb
                    elif G.ALL.match(G.plain(bb)) and '*' not in bb and not bb.startswith('<r>Ant'): g = re.sub(r'(?<!\w)[Aa]llelúia', lambda m_: m_.group(0).replace('ú', 'u'), bb)
                    elif x: g = x
                    elif bb.startswith('<n>') and any(k in bb for k in G.T09['rubrics']): g = re.sub(r'^⟦\w*⟧', '', next(v for k, v in G.T09['rubrics'].items() if k in bb))
                    elif 'f' in fl or 'præparatione' in bb or bb.startswith('<n>'): g = bb
                    else: g = (re.match(r'^(?:<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> )?', bb).group(0) + G.PREP) if not m else '<%s>%s</%s>' % (m.group(1), G.PREP, m.group(1))
                    if bb.startswith('<r>℟.br.') and g.startswith('<r>℟.</r>'): g = g.replace('℟.', '℟.br.', 1)
                z = re.match(r'^<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> ', bb)
                if z and g.strip(): g = z.group(0) + re.sub(r'^<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> ?', '', g)
                elif g.startswith(('<r>℣', '<r>℟', '<r>Ant')) and not bb.startswith('<r>'): g = re.sub(r'^<r>[^<]*</r> ?', '', g)
                if '✠' not in bb and not bb.startswith('§'): g = re.sub(r'(?<!\w)[✠✙+] ?', '', g)
                if re.match(r'^<r>(?:Ant\.|[℣℟])', bb) and ' * ' not in bb: g = g.replace(' * ', ' ')
                g = re.sub(r'\b([Aa])llel[uú][ij]{1,2}a\b', r'\1lleluia', g)
                Q.append((fl + bb, fl + g if g.strip() else g))
            Q = F.en_resp(Q)
            while Q and not Q[0][0].strip(): Q.pop(0)
            while Q and not Q[-1][0].strip(): Q.pop()
            la, en = '\n'.join(a3 for a3, _ in Q), '\n'.join(e3 for _, e3 in Q)
            out.append((la, en))
    return out
NOCT = re.compile(r'^(?:⟦\w*⟧)?<h>In (?:I )?Nocturno')
def main():
    check = '--check' in sys.argv; args = [a for a in sys.argv[1:] if not a.startswith('-')]
    b.effective_calendar()
    for k, v in b.lib.items():      # as build.main sets it
        if '<r>Te Deum</r>\n<c>T</c>e Deum laudámus' in v and k in b.pair:
            m = re.search(r'<r>Te Deum</r>\n(<c>T</c>e Deum laudámus[\s\S]*)$', v); e = re.search(r'<r>Te Deum</r>\n(<c>W</c>e praise thee[\s\S]*)$', b.lib[b.pair[k]])
            if m: b.TEDEUM = (m.group(1), e.group(1) if e else m.group(1)); break
    if not b.TEDEUM:
        C9 = json.load(open(R + '/data/office1909/common.json', encoding='utf-8'))
        t = next(v for v in C9.values() if isinstance(v, str) and v.startswith('<h>Te Deum</h>\n<r>Canticum'))
        b.TEDEUM = (t.split('\n', 2)[2], t.split('\n', 2)[2])
    EN = en1954(); C = json.load(open(R + '/data/office1909/common.json', encoding='utf-8')); n = 0
    dates = [datetime.date.fromisoformat(a) for a in args] if args else []
    if not dates:
        d = b.FROM
        while d <= b.TO:
            if b.tp_of(d) and not b.hard_proper(d):
                FX = b.feast_day(d)
                if FX and not FX.get('oct') and FX['fe']['rank'] != 'Tres Lectiones' and b.season(d)[0] != 'tri': dates.append(d)
            d += datetime.timedelta(days=1)
    for d in dates:
        s = b.season(d)[0]; w = (d.weekday() + 1) % 7; FX = b.feast_day(d)
        if not FX or FX.get('oct'): print(d, 'no feast'); continue
        E = b.EX9(d, FX); fs = b.office_season(d, s)
        rows = b.fmat9(d, fs, w, E)
        T = [(b.COMMON[r[0]], b.COMMON.get(r[1], '') if len(r) > 1 and r[1] else '') for r in rows]
        i0 = next((i for i, (la, _) in enumerate(T) if NOCT.match(la)), None)
        if i0 is None: print(d, 'no Nocturn built'); continue
        new = finish_rows(T[i0:], 'Matutinum', EN)
        f = '%s/data/office1909/%d/%s.json' % (R, d.year, d.strftime('%m-%d'))
        D = json.load(open(f, encoding='utf-8')); B = D.setdefault('b', {})
        get = lambda k: B.get(k, C.get(k, ''))
        M = D['h']['Matutinum']
        j0 = next((i for i, r in enumerate(M) if NOCT.match(re.sub(r'^\s+', '', get(r[0])))), None)
        j1 = next((i for i in range(len(M) - 1, -1, -1) if re.match(r'^(?:⟦\w*⟧)?<h>Te Deum', get(M[i][0]))), None)
        if j0 is None: print(d, 'no Nocturn in the file'); continue
        if '--force' not in sys.argv and not any(re.match(r'^(?:⟦\w*⟧)?<h>In II Nocturno', get(r[0])) for r in M): continue     # one Nocturn already (--force: put it in again)
        if j1 is None or j1 < j0: j1 = len(M) - 1
        R2 = []
        for la, en in new:
            i, j = F.hid(la), F.hid('en' + en)
            if la == en: j = i
            B[i] = la; B[j] = en; R2.append([i, j])
        old = len(M); D['h']['Matutinum'] = M[:j0] + R2 + M[j1 + 1:]
        PF = (b.PASCH9.get('forms') or {}).get(re.sub(r'\s*\(translatum\)', '', FX['fe']['title']))
        if PF and (PF.get('invit') or PF.get('from')):      # the invitatory of the Paschal form
            iv = next((i for i, (la, _) in enumerate(T) if re.match(r'^(?:⟦\w*⟧)?<h>Invitatorium', la)), None)
            M2 = D['h']['Matutinum']; jv = next((i for i, r in enumerate(M2) if re.match(r'^(?:⟦\w*⟧)?<h>Invitatorium', get(r[0]))), None)
            if iv is not None and jv is not None:
                (la, en), = finish_rows([T[iv]], 'Matutinum', EN); i, j = F.hid(la), F.hid('en' + en)
                if la == en: j = i
                B[i] = la; B[j] = en; M2[jv] = [i, j]
        # the invitatory: the Paschal form printed with the feast (pasch09 'forms'), if the day shows another
        n += 1; print(d, FX['fe']['title'][:40], 'Matins rows %d -> %d' % (old, len(D['h']['Matutinum'])))
        if '-v' in sys.argv:
            for la, en in new: print(la[:3000]); print('  ~~', en[:200].replace('\n', ' | '))
        if not check: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('pasch09:', n, 'days')
if __name__ == '__main__': main()
