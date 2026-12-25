"""skel.py DATE [DATE2] [HOURS]: the built Office in short: every antiphon, chapter, responsory, hymn, versicle and prayer by its first words, one line to an Hour"""
import json, re, sys, datetime, os
import os; B = os.environ.get('O62', '/tmp/w62/draft') + '/'; C = json.load(open(B + 'common.json')); a = datetime.date.fromisoformat(sys.argv[1]); b = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else a; hs = sys.argv[3].split(',') if len(sys.argv) > 3 else None
f = lambda t, n=5: ' '.join(re.sub(r'<[^>]*>|\*|⟦\w*⟧', ' ', t).split()[:n])
while a <= b:
    D = json.load(open(B + a.strftime('%Y/%m-%d.json'))); g = lambda i: D['b'].get(i) or C.get(i) or ''; print('##', a, D['t'][0], '| V:', D['tv'][0])
    for h, R in D['h'].items():
        if hs and h not in hs: continue
        o = []
        for r in R:
            t = g(r[0]); L = [x for x in t.split('\n') if x.strip()]; hd = re.match(r'<h>([^<]*)</h>', L[0]); k = hd[1] if hd else ''
            if h == 'Prima' and k not in ('Lectio de Evangelio', 'Responsorium', 'Psalmi') : 
                if k: continue
            if h == 'Completorium' and not k.startswith('Canticum') and 'Responsorium' not in k: continue
            if k in ('Incipit', 'Conclusio', 'Martyrologium') or t.startswith('<n>Post vers'): continue
            for l in L:
                if re.match(r'^<r>Ant\.</r>', l) and ('*' in l or k == 'Invitatorium'): o.append('A:' + f(l[11:], 5)); 
                elif re.match(r'^(⟦\w*⟧)?<r>(Psalmus|Canticum)', l): o.append('§' + re.sub(r'<[^>]*>|Psalmus |⟦\w*⟧', '', l)[:16])
            if k.startswith('Lectio') and h == 'Matutinum':
                ri = [q for q, x in enumerate(L) if re.match(r'^<r>[℟℣]\.', x) and not re.search('Iube|Deo grátias|Amen', x)]; te = next((q for q, x in enumerate(L) if 'Te Deum' in x), None); e = ri[0] if ri else te or len(L)
                X = [x for x in L[1:e] if not re.search('Iube|Benedictio|Amen|Tu autem|Deo grátias', x)]; o.append('[' + k[7:] + ' ' + ' / '.join((f(x, 5) + ' … ' + ' '.join(re.sub('<[^>]*>', '', x).split()[-4:])) if len(x) > 80 else re.sub('<[^>]*>', '', x) for x in X) + ']')
                o.append('R:' + ' | '.join(('G' if 'Glória Patri' in x else f(re.sub('^<r>[℟℣]..?/?r?> ?', '', x), 5)) for x in L[ri[0]:te] if x.strip())) if ri else 0
            elif k == 'Capitulum': o.append('C:' + f(L[1], 5))
            elif k == 'Lectio de Evangelio': o.append('EV:' + f(L[-3], 9))
            elif k == 'Hymnus': o.append('H:' + f(L[1], 4) + ' … ' + f(L[-2], 5))
            elif k == 'Responsorium': o.append('R:' + ' / '.join(f(x[9:], 7) for x in L[1:4]))
            elif k == 'Versiculus' or k.startswith('Versiculus ante'): o.append('V:' + f(L[1][9:], 5))
            elif k == 'Oratio': X = [x for x in L if len(x) > 60 and not re.match('Per|Qui', x)]; o.append('O:' + (f(X[0], 6) + ' … ' + ' '.join(L[-2].split()[:4]) if X else '??'))
            elif k.startswith('Memoria'): o.append('M:' + k[8:] + ' ' + f(max(L, key=len), 5))
            elif not k and re.match(r'^<r>℣', L[0]): o.append('V:' + f(L[0][9:], 5))
            elif re.match('^<n>Dicto', t): X = [x for x in L if len(x) > 60]; o.append('O:' + f(max(L[2:], key=len), 6))
        s = ' · '.join(o); s = re.sub(r'(§\w+)( · (A:[^·]*)· (?=§))', lambda m: m[0], s); print(h[:4] + ':', s)
    a += datetime.timedelta(1)
