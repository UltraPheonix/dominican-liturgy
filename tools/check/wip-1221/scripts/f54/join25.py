#!/usr/bin/env python3
"""The days of the Martyrology of 1925 out of read25.py's lines: python3 join25.py [FIX.json] -> /tmp/f54/m25/days.json and the list of doubts"""
import collections, unicodedata, datetime, json, os, pickle, re, sys
sys.argv = [sys.argv[0], '/tmp/f54/m25/vision_martyrologium_1925', '/tmp/f54/m25/t', 'x'] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import read25 as S
O = pickle.load(open('/tmp/f54/m25/order.pkl', 'rb')); D = {}
O = [c for c in O if not re.search(r'Sec[uú]nda die', c['date_line'])]
HEAD = re.compile(r'^\W*\d*\W*(?:JAN|FEB|MAR[TŤ]I|APR|MA[IJ]US|JUN|JUL|AUG|SEPT|OCT|NOV|DEC)[A-ZÆ]*\W*\d*\W*$|Martyrolog\. ?O|^\W*MARTYROLOG')
def table(t):
    w = t.split(); short = sum(len(x.strip('.,')) <= 2 for x in w)
    return bool(w) and short / len(w) > .7 and len(re.sub(r'[^a-zA-Zá-úæ]', '', t)) < 34 or re.match(r'^[a-zA-Z ]{5,40}$', t) and max(len(x) for x in w) <= 6 and not re.search('[áéíóúýæ]', t) and len(w) < 8 and not any(S.LEX[x.lower()] for x in w if len(x) > 2) or re.match(r'^[\d\s.,;:|/¡!A-Z*-]+$', t)
FIX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix25.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix25.json')) else {}
import check25a as Q
SUB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sub25.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sub25.json')) else {}
flag = []
RANK = re.compile(r'\s*[•\-.]*\s*(?:Fest\w*)?[\s•\-.&|L]*(?:[I1Il|ІkV]{1,4}|I\s?f?)[\s,.]*(?:cl|d|c|el|C1|id)\.?\W*$')         # the class written in by hand after 1960 over the rank blotted out
def zip_w(W, w):
    """each word with its two readings, after the tidying (words may have gone or been divided)"""
    d = {}
    for v, t in w:
        for x in re.split(r'(?<=[,;])(?=\w)', v): d.setdefault(Q.bare(x), (x, t))
    return [(x, d.get(Q.bare(x), (x, x if Q.bare(x) in Q.ALLW else ''))) for x in W]
def tidy(k, W, r, first):
    t = ' '.join(W); t = t.translate({ord('І'): 'I', ord('ǎ'): 'á', ord('ø'): 'œ'})
    t = re.sub(r'^\W*\d{1,2}\W{0,3}[º°][\W]*|^[›•·\-–_.|*,]+\s*|\s+[•·|]+\s*(?=\s|$)', ' ', t).strip()
    t = re.sub(r'^(?:Tn|ln|1n|Jn)\b', 'In', t); t = re.sub(r'\bk classis', 'I classis', t)
    t = RANK.sub('', t) if not re.search(r'classis', t) else re.sub(r'(?:Fest\w*)?[\s•\-.|]*(I{1,2}) ?f?classis', r' Festum Totum Duplex \1 classis', t).strip()
    t = re.sub(r'(\w),(?=\w)', r'\1, ', t); t = re.sub(r'([a-zá-ú]);(?=\w)', r'\1; ', t)
    t = ' '.join(w for w in t.split(' ') if not re.match(r'^(?:[Pp]en)?-?(?:Ultimo|ultimo|[Uu]lt\.|Loco|loco|Loco:|loco:|Loko:|Ult\.[Ll]oco:?|Legitur|Pen-?|Confessoris\.?H|LocoX)[:.]?$', w) or w == 'loco' and re.search('[áéíóú]', t) and not re.search(r'(?:in|eo|hoc|ipso|ex) loco|loco (?:ipso|illo|nunc|ubi)', t))
    t = re.sub(r'^\W*ancti (?=[A-ZÆ])', 'Sancti ', t); t = re.sub(r'^\W*anctæ (?=[A-ZÆ])', 'Sanctæ ', t); t = re.sub(r'^\W*romæ\b', 'Romæ', t); t = re.sub(r'^\W*omæ\b', 'Romæ', t)
    if first:
        t = re.sub(r'^([A-ZÆ]) (?=[a-zá-úæ])', r'\1', t); w = t.split(' ')[0] if t else ''; b = Q.bare(w)
        if w and w[0].islower():
            c = [o for q, o in Q.N.get(k, {}).items() if q[1:] == b and o[0].isupper()] or sorted({o for q, o in Q.ALLW.items() if q[1:] == b and o[0].isupper()})
            if len(c) == 1: t = c[0] + re.sub(r'^\w+', '', t)
    return t.split(), r
drop = []
ROM = {'pridie': 2, 'tertio': 3, 'quarto': 4, 'quinto': 5, 'sexto': 6, 'septimo': 7, 'octavo': 8, 'nono': 9, 'decimo': 10, 'undecimo': 11, 'duodecimo': 12, 'tertiodecimo': 13,
       'quartodecimo': 14, 'quintodecimo': 15, 'sextodecimo': 16, 'decimoseptimo': 17, 'decimooctavo': 18, 'decimonono': 19}
def date_key(t):
    """the day of a date line: "Quarto Nonas Aprílis" -> 04-02"""
    t = re.sub(r'[^a-z ]', ' ', S.nfd(t.lower()).split('lun')[0]); m = next((i + 1 for i, x in enumerate('januar februar mart april ma jun jul august septemb octob novemb decemb'.split()) if re.search(r'\b' + x + ('[ij]' if x == 'ma' else ''), t)), None)
    if not m: return None
    non, ides = (7, 15) if m in (3, 5, 7, 10) else (5, 13)
    if 'kalendis' in t: return '%02d-01' % m
    if 'nonis' in t: return '%02d-%02d' % (m, non)
    if 'idibus' in t: return '%02d-%02d' % (m, ides)
    w = re.sub(r'(nonas|idus|kalendas).*', '', t).replace(' ', ''); w = next((o for o in sorted(ROM, key=len, reverse=True) if o in w), None)
    if not w: return None
    n = ROM[w]
    return '%02d-%02d' % (m, non - n + 1) if 'nonas' in t else '%02d-%02d' % (m, ides - n + 1) if 'idus' in t else (datetime.date(2027, m, 1) - datetime.timedelta(n - 1)).strftime('%m-%d')
K = {}; last = None
for c in O:
    k = date_key(c['date_line']) or date_key(c['d2'])
    if 'Prima die' in c['date_line']: last = None; continue                         # the rule of the leap year
    if k is None: raise SystemExit('no date: %r' % c['date_line'])
    if k in K or k == '06-28' and c['at'] == (95, 0): 
        K[last]['lines'] += c['lines']; continue                                    # a line of the page before seen through
    K[k] = c; last = k
def split(a, b, line, n, s, y):
    """the day b, whose date line a slip covers: from the place (page, side, height) on"""
    L = K[a]['lines']; at = lambda l: (l[0], l[1], l[2]['y']) >= (n, s, y); K[b] = {'date_line': line + '. Luna', 'd2': '', 'at': (n, s), 'y': y, 'lines': [l for l in L if at(l)]}; K[a]['lines'] = [l for l in L if not at(l)]
split('01-30', '01-31', 'Prídie Kaléndas Februárii', 30, 0, 1095); split('10-12', '10-13', 'Tértio Idus Octóbris', 148, 1, 1260)
ALL = [(datetime.date(2027, 1, 1) + datetime.timedelta(i)).strftime('%m-%d') for i in range(365)]; O = [K[k] for k in ALL]
for c in O: c['pages'] = sorted({(n, 'LR'[s_]) for n, s_, _ in c['lines']})
for i, c in enumerate(O):
    k = (datetime.date(2027, 1, 1) + datetime.timedelta(i)).strftime('%m-%d'); col = {}
    for n, s, r in c['lines']: col.setdefault((n, s), []).append(r)
    if k == '12-31':                                                               # the Gospels follow the last day
        z = next((i for i, l in enumerate(c['lines']) if re.search('EVANGELI|Epacta 19|Pretiósa est', l[2]['t'])), None); c['lines'] = c['lines'][:z]
    P = []; body = [(n, s, r) for n, s, r in c['lines'] if not HEAD.search(r['t']) and not table(r['t']) and not (c.get('at') == (n, s) and c.get('y', 0) < r['y'] < c.get('y', 0) + 200)]
    for n, s, r in c['lines']:
        if not any(r is x[2] for x in body): drop.append((k, r['t']))
    left = {}
    for key_, L in col.items():
        xs = sorted(r['x'] for r in L if len(r['t']) > 45); left[key_] = xs[len(xs) // 6] if xs else 0
    for j, (n, s, r) in enumerate(body):
        near = [q[2]['x'] for q in body[max(0, j - 4):j + 5] if q[:2] == (n, s) and len(q[2]['t']) > 30]; ind = r['x'] - (sorted(near)[len(near) // 4] if len(near) > 2 else left[(n, s)]); W = []
        lid = '%d%s%d' % (n, 'LR'[s], round(r['y']))
        for v, t in r['w']:
            W.append(S.merge(v, t, k))
        W, r = tidy(k, W, r, j == 0 or not P)
        if not W: continue
        W = [Q.sign(k, w) for w in W]; nx = body[j + 1][2]['w'][0] if j + 1 < len(body) and body[j + 1][2]['w'] else ('', ''); pv_ = body[j - 1][2]['w'][-1] if j and body[j - 1][2]['w'] else ('', '')
        bad = [w for z, (w, (v, t)) in enumerate(zip_w(W, r['w'])) if not Q.ok(k, w, v, t, S, nx[0] if z == len(W) - 1 else '', pv_[0] if z == 0 else '')]
        if lid in FIX:
            if not FIX[lid]: continue
            W = FIX[lid].split(' ')
        elif bad or r.get('tess'): flag.append({'id': lid, 'k': k, 'n': n, 's': s, 'y': r['y'], 'x': r['x'], 'r': r['r'], 't': ' '.join(W), 'bad': bad})
        l_ = ' '.join(W); l_ = re.sub(r'U[l]{1,2}t?im ?o ?[Ll]oco|^\W*\d\W*[º°][.,]?\s*|^\W+(?=[A-ZÆ])', '', l_).strip(); W = l_.split()
        if not W: continue
        if lid not in FIX and r['w'] and r['w'][-1][1] and r['w'][-1][1].endswith('-') and not W[-1].endswith('-'): W[-1] += '-'
        pr = body[j - 1][2] if j and body[j - 1][:2] == (n, s) else None; R_ = [q[2]['r'] for q in body[max(0, j - 5):j + 6] if q[:2] == (n, s) and len(q[2]['t']) > 45]
        short = bool(pr and P and re.search(r'[.»]$', P[-1][-1]) and R_ and pr['r'] < max(R_) - 70)                       # the line before ends its sentence short of the margin
        new = not P or short and re.match(r'[A-ZÆŒ«]', t_ := ' '.join(W)) or ind > 22 and not (len(P) == 1 and len(P[0]) < 3) or ind > 14 and P and re.search(r'[.»]$', P[-1][-1]) and re.match(r'[A-ZÆŒ]', ' '.join(W)) is not None and len(P[-1]) > 2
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
    # marks written in by hand in the margin, the cross at a page's end, the rank blotted out
    paras = [re.sub(r'\s+', ' ', re.sub(r'\s*\bFestum\W*[HI]?$|\s*[*✠X›>]$|\b(?:Legitur die h\S*|Pen)?[Uu]ltimo ?(?:loco:?)?\s?|\bLoco:\s?|\s?\bMemori[ae]\.(?=\s|$)|\bAnniversarium$', ' ', p_)).strip() for p_ in paras]; q_ = []
    for p_ in paras:
        if not p_: continue
        if q_ and (re.match(r'[a-zá-úæœǽ]', p_) and not re.search(r'[.]$', q_[-1]) or re.search(r'[a-zá-úæœǽ,\-]$', q_[-1])): q_[-1] = q_[-1][:-1] + p_ if q_[-1].endswith('-') else q_[-1] + ' ' + p_      # a slip typed in short lines
        else: q_.append(p_)
    paras = q_
    SP = re.compile(r'(?<=[.»]) (?=(?:Item (?:Rom|sanct|Alex)|Ibídem |Eódem die |(?!Corpus|Ipsíus|Hic|Quem)[A-ZÆ][a-zá-úæœǽ]+, in [A-ZÆ]|(?!Corpus|Ipsíus|Hic|Quem|Cujus|Festum)[A-ZÆ][a-zá-úæœǽ]+ (?:sanct[iæó]|beát[iæó]|natális|deposítio|pássio|commemorátio|Translátio)|In (?!Gállias)(?:óppido |monte |pago |monastério |território |província )?[A-ZÆ][a-zá-úæœǽ]+ (?:natális |pássio |deposítio |ínsula |commemorátio )?(?:sanct|beát)))')
    paras = [y for x in paras for y in SP.split(x)]
    t_ = '\n'.join(paras)
    for a_, b_ in SUB.get(k, []):                                                   # read by eye on the page (17 Dec 2026)
        if a_ not in t_: print('SUB not found', k, a_[:60])
        t_ = t_.replace(a_, b_, 1)
    # the rank of the feast, blotted out or written over on most pages of this copy (after 1960), is left out everywhere
    t_ = re.sub(r'[ ]*\bFestum (?:\d |[HIl] )?(?:(?:[Tt]otum )?(?:Semid|D)uplex|[Ss]implex|Semiduplex|novem Lectiónum|trium Lectiónum|I{1,3})(?:,? ?I{1,2})?(?: ?classis)?\.?(?=\s|$)|[ ]*\bMemoria\b\.?(?=[ \n]|$)|[ ]*\bI{1,2} classis\.', '', t_)
    t_ = re.sub(r'(?<=[.!]) (?:Fe)?Festum\b(?! (?:sanct|beát|beat|pretios|Immac|Septem|cólitur|agit))[ !&.]*(?:(?:Totum Duplex|Totum|Si|T|[a1] classis\.?)(?=\s|$))? *', '\n', t_)
    paras = [x.strip() for x in t_.split('\n') if x.strip()]
    paras = [Q.signs(k, x) for x in paras]
    t_ = '\n'.join(paras)
    for a_, b_ in SUB.get(k + ' end', []):                                          # the same, on the finished text
        if a_ not in t_: print('SUB not found', k, 'end', a_[:60])
        t_ = t_.replace(a_, b_, 1)
    while re.search(r'«[^»]*(«) ?', t_): t_ = re.sub(r'(«[^»]*)« ?', r'\1', t_)                # the book repeats « at the head of every line of a quotation
    paras = t_.split('\n')
    D[k] = {'date_line': re.sub(r'^\W*\d*\W*', '', re.split(r'\.? *Lun', c['date_line'])[0]).strip(), 'paras': paras, 'pages': c['pages']}
# an accent left out by the reader: the word stands with its accent elsewhere in the book (not in the slips typed without accents)
CNT = collections.Counter(w for d in D.values() for x in d['paras'] + [d['date_line']] for w in re.findall(r'[^\W\d_]+', x)); un = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c)); BY = collections.defaultdict(list)
for w in CNT:
    if un(w) != w: BY[un(w)].append(w)
FULL = [0]
def accent(x):
    L = re.findall(r'[^\W\d_]{7,}', x); bare_ = sum(un(w) == w for w in L)
    if L and len(L) > 3 and bare_ / len(L) > .5: return x                              # a typed slip
    def r(m):
        w = m.group(0); b = BY.get(w)
        if not b or len(re.findall('[aeiouyæœ]+', w.lower())) < 3 or w == 'Maji': return w
        t = max(b, key=lambda z: CNT[z]); FULL[0] += 1; print('accent', w, t); return t
    return ''.join(y if y.startswith('⟪') else re.sub(r'[^\W\d_]+', r, y) for y in re.split(r'(⟪.*?⟫)', x))
for d in D.values(): d['paras'] = [accent(x) for x in d['paras']]; d['date_line'] = accent(d['date_line'])
json.dump(D, open('/tmp/f54/m25/days.json', 'w'), ensure_ascii=False, indent=0)
json.dump(S.doubt, open('/tmp/f54/m25/doubt.json', 'w'), ensure_ascii=False)
print(len(D), 'days', sum(len(x['paras']) for x in D.values()), 'paragraphs', len(S.doubt), 'doubtful words; lines left out', len(drop))
json.dump(drop, open('/tmp/f54/m25/drop.json', 'w'), ensure_ascii=False)
json.dump(flag, open('/tmp/f54/m25/flag.json', 'w'), ensure_ascii=False); print(len(flag), 'lines to read by eye')
json.dump({k: [O[i]['at'][0], O[i]['at'][1], O[i]['y'], min([r['x'] for n, s_, r in O[i]['lines'] if (n, s_) == tuple(O[i]['at']) and len(r['t']) > 40] or [0]), 0] for i, k in enumerate(ALL)}, open('/tmp/f54/m25/meta.json', 'w'))
