#!/usr/bin/env python3
"""The days of the Martyrology of 1925 out of read25.py's lines: python3 join25.py [FIX.json] -> /tmp/m25/days.json and the list of doubts"""
import datetime, json, os, pickle, re, sys
sys.argv = [sys.argv[0], '/tmp/m25/vision_martyrologium_1925', '/tmp/m25/t', 'x'] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import read25 as S
O = pickle.load(open('/tmp/m25/order.pkl', 'rb')); D = {}
O = [c for c in O if not re.search(r'Sec[uú]nda die', c['date_line'])]
HEAD = re.compile(r'^\W*\d*\W*(?:JAN|FEB|MAR[TŤ]I|APR|MA[IJ]US|JUN|JUL|AUG|SEPT|OCT|NOV|DEC)[A-ZÆ]*\W*\d*\W*$|Martyrolog\. ?O|^\W*MARTYROLOG')
def table(t):
    w = t.split(); short = sum(len(x.strip('.,')) <= 2 for x in w)
    return bool(w) and short / len(w) > .7 and len(re.sub(r'[^a-zA-Zá-úæ]', '', t)) < 34 or re.match(r'^[a-zA-Z ]{5,40}$', t) and max(len(x) for x in w) <= 6 and not re.search('[áéíóúýæ]', t) and len(w) < 8 and not any(S.LEX[x.lower()] for x in w if len(x) > 2) or re.match(r'^[\d\s.,;:|/¡!A-Z*-]+$', t)
drop = []
for q, c in enumerate(O):                                                          # 1 November, whose date line neither reader gives whole
    if re.match(r'^\W*\d*\W*Quarto Nonas Nov', c['date_line']): break
pv = O[q - 1]; x = next(i for i, l in enumerate(pv['lines']) if re.search(r'NOVEMBER', l[2]['t']))
O.insert(q, {'date_line': 'Kaléndis Novémbris. Luna', 'd2': '', 'lines': pv['lines'][x:], 'pages': sorted({(n, 'LR'[s_]) for n, s_, _ in pv['lines'][x:]})}); pv['lines'] = pv['lines'][:x]
for i, c in enumerate(O):
    k = (datetime.date(2027, 1, 1) + datetime.timedelta(i)).strftime('%m-%d'); col = {}
    for n, s, r in c['lines']: col.setdefault((n, s), []).append(r)
    P = []; body = [(n, s, r) for n, s, r in c['lines'] if not HEAD.search(r['t']) and not table(r['t'])]
    for n, s, r in c['lines']:
        if not any(r is x[2] for x in body): drop.append((k, r['t']))
    left = {}
    for key_, L in col.items():
        xs = sorted(r['x'] for r in L if len(r['t']) > 45); left[key_] = xs[len(xs) // 6] if xs else 0
    for j, (n, s, r) in enumerate(body):
        ind = r['x'] - left[(n, s)]; W = []
        for v, t in r['w']:
            W.append(S.merge(v, t, k))
        l_ = ' '.join(W); l_ = re.sub(r'U[l]{1,2}t?im ?o ?[Ll]oco|^\W*\d\W*[º°][.,]?\s*|^\W+(?=[A-ZÆ])', '', l_).strip(); W = l_.split()
        if not W: continue
        if r['w'] and r['w'][-1][1] and r['w'][-1][1].endswith('-') and not W[-1].endswith('-'): W[-1] += '-'
        new = j == 0 or ind > 28 and not (len(P) == 1 and len(P[0]) < 3)
        if new: P.append([])
        P[-1].append(' '.join(W))
    paras = []
    for p in P:
        t = ''
        for l in p:
            if re.search(r'[-­–¬]$', t): t = re.sub(r'[-­–¬]$', '', t) + l
            else:
                a, b = t.split(' ')[-1] if t else '', l.split(' ')[0]; bb = re.sub(r'\W', '', b)
                if a and bb and not S.LEX[re.sub(r'\W', '', a).lower()] and S.LEX[(a + bb).lower()]: t += l      # a hyphen neither reader saw
                else: t += (' ' if t else '') + l
        paras.append(t)
    D[k] = {'date_line': re.sub(r'^\W*\d*\W*', '', re.split(r'\.? *Lun', c['date_line'])[0]).strip(), 'paras': paras, 'pages': c['pages']}
json.dump(D, open('/tmp/m25/days.json', 'w'), ensure_ascii=False, indent=0)
json.dump(S.doubt, open('/tmp/m25/doubt.json', 'w'), ensure_ascii=False)
print(len(D), 'days', sum(len(x['paras']) for x in D.values()), 'paragraphs', len(S.doubt), 'doubtful words; lines left out', len(drop))
json.dump(drop, open('/tmp/m25/drop.json', 'w'), ensure_ascii=False)
