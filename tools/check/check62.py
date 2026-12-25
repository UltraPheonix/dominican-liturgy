"""check62.py [DATE …]: the build of every Hour of the 1962 Office (data/office1962): its rows in their order, no empty antiphon, no prayer from another place.
Rules: Rubricæ generales of the Breviarium O.P. 1962, nn. 149-240, and the Ordinary, pp. 549-568."""
import json, glob, re, sys, os, collections
B = os.environ.get('O62', '/tmp/w62/draft'); C = json.load(open(B + '/common.json')); bad = collections.OrderedDict()
def say(k, d, x=''): bad.setdefault(k, []).append((d, x))
HEAD = lambda t: (re.match(r'^<h>([^<]*)</h>', t) or [0, ''])[1]
SEQ = {'Matutinum': r'Incipit( Invitatorium)?( Hymnus)?( In (I |II |III )?Nocturno( Ant)*( V)?( Pater)?( Lectio){3}){1,3} Oratio',
       'Laudes': r'(Versiculus ante Laudes )?Incipit Psalmi( Ant)*( Capitulum)?( Hymnus)?( Versiculus)? Canticum: Benedictus (Preces|Oratio)( Memoria)* Conclusio',
       'Vespera': r'Incipit Psalmi( Ant)*( Capitulum)?( Responsorium)?( Hymnus)?( Versiculus)? Canticum: Magnificat (Preces|Oratio)( Memoria)* Conclusio',
       'Prima': r'Incipit( Hymnus)? Psalmi( Ant)*( Capitulum)?( Responsorium)?( Versiculus)? Confiteor Oratio( Martyrologium)? .*',
       'Tertia': r'Incipit( Hymnus)? Psalmi( Ant)*( Capitulum)?( Responsorium)?( Versiculus)? (Preces|Oratio) Conclusio', 'Completorium': r'.*'}
SEQ['Sexta'] = SEQ['Nona'] = SEQ['Tertia']
def kind(t):
    h = HEAD(t)
    if h: return 'Martyrologium' if h.startswith('Martyrol') else 'Lectio' if re.match(r'Lectio [ivx]+$', h) else 'Memoria' if h.startswith('Memoria') else h
    if re.match(r'^<r>(Ant|Psalmus|Canticum)', t): return 'Ant'
    if t.startswith('<n>Dicto Te Deum'): return 'Oratio'
    if t.startswith('<n>Post versiculum dicitur secreto'): return 'Pater'
    if re.match(r'^<r>℣', t): return 'V'
    return '?' + t[:30]
def main():
    F = sorted(glob.glob(B + '/202*/*.json')); only = sys.argv[1:]
    for f in F:
        d = f[-15:-5].replace('/', '-')
        if only and d not in only: continue
        D = json.load(open(f)); g = lambda i: D['b'].get(i) or C.get(i) or ''
        tri = re.match(r'Feria (quinta|sexta) in (Cena|Passione)|Sabbato Sancto|Commemoratio omnium Fid', D['t'][0])
        for h, R in D['h'].items():
            T = [g(r[0]) for r in R]; E = [g(r[1]) if len(r) > 1 else '' for r in R]; s = ' '.join(kind(t) for t in T); s = s.replace('In I Nocturno Ant', 'In I Nocturno Ant')
            if not tri and not re.fullmatch(SEQ[h], s.strip()): say('order of the rows ' + h, d, s[:300])
            for lg, X in (('', T), (' (English)', E)):   # every psalm antiphon is the same before and after
                q = [re.sub(r'[^a-z]', '', re.sub(r'<[^>]*>', '', l).lower()) for t in X if not re.match(r'<h>(Memoria|Commem|Invit)', t) for l in t.split('\n') if re.match(r'^<r>Ant', l)]
                if h != 'Completorium' and (len(q) % 2 or any(q[i] != q[i + 1] for i in range(0, len(q) - 1, 2))): say('antiphon before and after differ' + lg, d, h + ' ' + next((q[i][:40] + ' / ' + q[i + 1][:40] for i in range(0, len(q) - 1, 2) if q[i] != q[i + 1]), 'odd number'))
            for t, e in zip(T, E):
                L = t.split('\n'); LE = e.split('\n')
                if any(re.fullmatch(r'<r>Ant\.</r>\s*', l) for l in L): say('empty antiphon ' + h, d, HEAD(t))
                if any(re.fullmatch(r'\s*(\*|<r>[^<]*</r>( \*)?)\s*', l) and not re.search(r'Ant|Psalmus|Canticum|Lectio|Homil|[0-9]|[a-z]{4}', l) for l in L): say('empty line', d, h + ' ' + (HEAD(t) or t[:30]))
                for l in L:
                    if l[:1] == '§': continue
                    m = re.search(r'[a-záéíóúǽæœ]{2,}\. [a-záéíóúǽæœ]{2}|([a-z])\1\1|  +\S| [,.;:]|\.\.', re.sub(r'<[rnh]>.*?</[rnh]>', '#', l))
                    if m: say('stray stop, letter or space', d, h + ' ' + re.sub('<[^>]*>', '', l)[:50])
                for X, lg in ((L, ''), (LE, ' (English)')):   # a responsory: what is repeated is its second part, or the end of it after the Gloria
                    for i in range(len(X) - 3):
                        if X[i].startswith('<r>℟.</r>') and X[i + 1].startswith('*') and h in ('Matutinum', 'Vespera'):
                            z = lambda q: re.sub('[^a-z]', '', re.sub(r'<[^>]*>', '', q).lower()); st = z(X[i + 1]); rp = z(X[i + 3]) if X[i + 3].startswith('<r>℟.') else None
                            if not X[i + 2].startswith('<r>℣.') or rp != st: say('responsory out of order' + lg, d, h + ' ' + re.sub('<[^>]*>', '', X[i])[:50])
                            if len(X) > i + 5 and 'Glória Patri' in L[i + 4]:
                                g2 = z(X[i + 5])
                                if not lg and (not st.endswith(g2[-12:]) or g2[1:] not in st): say('responsory: the part after the Gloria', d, h + ' ' + re.sub('<[^>]*>', '', X[i + 5])[:60])
                if len(L) != len(LE): say('lines Latin/English differ', d, h + ' ' + (HEAD(t) or t[:30]))
                k = kind(t)
                MK = lambda l: re.sub(r'\s', '', (re.match(r'^(⟦\w⟧)?((<r>[^<]*</r>)|§|\* )?', l) or ['', '', ''])[2] or '').replace('Benedictio', 'B').replace('Blessing', 'B')[:5]
                for a, b in zip(L, LE):
                    x, y = MK(a), MK(b)
                    if (('℟' in x) != ('℟' in y) or ('℣' in x) != ('℣' in y) or (x == '*') != (y == '*') or (x == '§') != (y == '§')) and not k == 'Martyrologium': say('the English stands at another line', d, h + ' ' + re.sub('<[^>]*>', '', a)[:40] + ' / ' + re.sub('<[^>]*>', '', b)[:40]); break
                    pa, pb = len(re.sub('<n>.*?</n>|<[^>]*>', '', a)), len(re.sub('<n>.*?</n>|<[^>]*>', '', b))
                    if k in ('Lectio', '?') and pa > 120 and (pb > 2.05 * pa or pb < .72 * pa): say('English much longer or shorter', d, h + ' ' + HEAD(t) + ' ' + a[:50] + ' %.2f' % (pb / pa))
                if k == 'Oratio' and h != 'Prima' and re.search('Kýrie|Pater noster', t): say('preces inside the prayer', d, h)
                if k in ('Oratio', 'Memoria') and not re.search(r'(Per |Qui |sæculórum|sǽcula)', t): say('prayer without its end', d, h)
                if re.search(r'[A-Za-z]/\d\d|\$|&|\bN\.', re.sub(r'<n>.*?</n>', '', t)) and not k == 'Martyrologium' and not k.startswith('Confit'): say('placeholder or litter', d, h + ' ' + re.search(r'.{0,24}([A-Za-z]/\d\d|\$|&|\bN\.).{0,20}', re.sub(r'<n>.*?</n>', '', t))[0].replace('\n', ' / '))
                if re.search(r'\bj|[a-zæ]j|\bJ[a-z]', re.sub(r'<[^>]*>', '', t)): say('j for i', d, h)
                for l in L:
                    if re.search(r'Orémus\.$', l) and L.count('Orémus.') > 1 and k == 'Oratio': say('two Orémus', d, h); break
                for b in LE:
                    m = not k == 'Martyrologium' and re.search(r'\w*[áéíóúǽý]\w*', re.sub(r'<[^>]*>', '', b))
                    if m and 'Baquerín de Campos' not in b: say('Latin in the English', d, h + ' ' + re.sub('<[^>]*>', '', b)[max(0, m.start() - 25):m.end() + 25])
                for a, b in zip(L, LE):
                    if a.strip() and not b.strip() and not a.startswith('§'): say('no English', d, h + ' ' + re.sub('<[^>]*>', '', a)[:60]); break
    for k, v in bad.items(): print('%4d  %s' % (len(v), k)); [print('        ', *x) for x in v[:int(os.environ.get('N', 4))]]
    print('problems:', sum(len(v) for v in bad.values()))
main()
