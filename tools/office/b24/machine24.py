#!/usr/bin/env python3
"""Proper parts of simple feasts, taken from the laptop's machine reading of the Breviarium S.O.P. 1924 (dots.mocr), for the
1954 days that still show another Office (Joseph 13 Dec 2026: "get the unchecked text of the 1954 in there for now").

Only feasts whose Proper in 1924 is the usual simple form are taken: rank, Oratio, the three lessons of the II Nocturn
(with any responsories of their own) and the III-Nocturn homily named from a Common the site already has. A feast with
anything more of its own (antiphons, hymns, other lessons) is left for the eye check, so that nothing of the Common is put
where the feast has its own. Every piece is cited "machine reading, not yet checked against the book".

Each feast is found by the running head of its pages ("Die 3 Nov. — B. Simonis Ballacchii") and its printed heading
("Die 3 Novembris"), and must end where the next day's heading begins.

python3 tools/office/b24/machine24.py READING_DIR need.json  ->  tools/office/b24/fix/sancti_machine.json
"""
import json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
MON = ['Jan', 'Febr', 'Mart', 'Apr', 'Maj', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']
MONF = ['Januarii', 'Februarii', 'Martii', 'Aprilis', 'Maji', 'Junii', 'Julii', 'Augusti', 'Septembris', 'Octobris', 'Novembris', 'Decembris']
HOMILY = [('relíquimus', 'abb'), ('reliquimus', 'abb'), ('lumbi', 'conf_lumbi'), ('peregre', 'conf_pont_homo'),
          ('designávit', 'abb_designavit'), ('designavit', 'abb_designavit'), ('vigiláte', 'conf_pont'), ('vigilate', 'conf_pont'),
          ('confíteor', 'conf'), ('confiteor', 'conf'), ('virgínibus', 'virg'), ('virginibus', 'virg'), ('thesáuro', 'nec'), ('thesauro', 'nec')]
ROMAN = {'iv': 4, 'v': 5, 'vj': 6, 'vi': 6}

def plain(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()

def blocks(rd, n):
    try: return json.load(open(os.path.join(rd, 'p%04d.json' % n), encoding='utf-8'))
    except Exception: return []

def seg_for(rd, heads, mm, dd):
    """the blocks of the feast of day dd of month mm, from its printed heading to the next day's heading"""
    tag = 'Die %d %s.' % (dd, MON[mm - 1])
    pages = [n for n, h in heads.items() if h.startswith(tag)]
    if not pages: return None, None
    pages = list(range(min(pages) - 1, max(pages) + 2))
    start = re.compile(r'^Die %d %s\b' % (dd, MONF[mm - 1]))
    nxt = re.compile(r'^(Die \d+ (%s)|Dominica|Feria)\b' % '|'.join(MONF))
    out, on = [], False
    for n in pages:
        for b in blocks(rd, n):
            if b.get('category') in ('Page-header', 'Page-footer', 'Picture'): continue
            t = re.sub(r'^#+\s*', '', b.get('text', '').strip())
            if not on:
                if start.match(t): on = True; first = n
                continue
            if nxt.match(t) and not start.match(t): return out, (first, n)
            out.append((n, b.get('category', ''), t))
    return (out, (first, pages[-1])) if on else (None, None)

def join(lines):
    # the reader keeps the narrow columns' line ends (" / ") and their hyphens
    s = ' '.join(l.replace('-\n', '-NL').replace('\n', ' ') for l in lines)
    s = re.sub(r'(\w)-NL(\w)', r'\1\2', s).replace('-NL', '-')
    s = re.sub(r'(\w)- / (\w)', r'\1\2', s); s = s.replace(' / ', ' ')
    s = re.sub(r'(\w)-\s+(\w)', lambda m: m.group(1) + m.group(2) if m.group(2).islower() else m.group(0), s)
    return re.sub(r'\s+', ' ', s).strip()

def parse(seg):
    """-> dict of the simple Proper, or (None, reason)"""
    texts = [t for _, _, t in seg]
    whole = '\n'.join(texts)
    l13 = None
    m13 = re.search(r'^IN (?:I|j) NOCTURNO\n(.*)$', whole, re.M)
    if m13:
        if re.match(r'^Lectiones de Scriptura occurrente', m13.group(1)): l13 = 'scr'
        elif re.match(r'^Lectiones .*de Communi', m13.group(1)): l13 = 'common'
        else: return None, 'its own I-Nocturn lessons: left for the eye check'
        whole = whole.replace(m13.group(0), '')
    if re.search(r'^(Ant\.|Hymnus|Ad Laudes|AD LAUDES|In I Vesperis|AD VESPERAS|Capitulum|IN NOCTURNO)', whole, re.M | re.I):
        return None, 'has more of its own (antiphons, hymns or other parts): left for the eye check'
    rank = re.search(r'\b(Totum Duplex|Duplex|Semiduplex|Simplex)\b', whole)
    if not rank: return None, 'rank not found'
    # the prayer: after "Oratio" (the first one of the feast), to the first rubric, "IN II NOCTURNO" or a lesson
    o, cur = None, None
    parts = {'l4': [], 'l5': [], 'l6': [], 'r4': [], 'r5': [], 'r6': []}; ora = []; mem = []; noct3 = None; state = 'head'
    for t in texts:
        m = re.match(r'^(.*?)\bOratio\b\s*(.*)$', t)
        if state == 'head' and m and (m.group(1).strip() in ('', 'Semiduplex', 'Duplex', 'Simplex', 'Totum Duplex')):
            state = 'ora'; rest = m.group(2).strip()
            if rest: ora.append(rest)
            continue
        if re.match(r'^IN (I|j) NOCTURNO', t): state = 'noct1'; continue
        if state == 'noct1' and t.startswith('Lectiones'): continue
        if re.match(r'^IN II NOCTURNO', t, re.I): state = 'noct2'; continue
        lm = re.match(r'^Lectio (iv|v|vj|vi)\b\.?\s*(.*)$', t)
        if lm: state = 'l%d' % ROMAN[lm.group(1)]; rest = lm.group(2).strip(); parts[state] += [rest] if rest else []; continue
        rm = re.match(r'^R\. (iv|v|vj|vi)\.\s*(.*)$', t)
        if rm and state in ('l4', 'l5', 'l6'): parts['r%d' % ROMAN[rm.group(1)]].append(rm.group(2)); state = 'r%d' % ROMAN[rm.group(1)]; continue
        if re.match(r'^IN III NOCTURNO', t, re.I): state = 'noct3'; continue
        if state == 'noct3':
            if re.match(r'^Homilia', t):
                for k, key in HOMILY:
                    if k in plain(t) or k in t.lower(): noct3 = (key, t); break
                state = 'end'
            continue
        if state == 'ora':
            if re.match(r'^(In j Vesperis|In I Vesperis|Memoria|Commemoratio|Si |Ubi |Quando )', t): state = 'mem'; mem.append(t); continue
            ora.append(t); continue
        if state == 'mem': mem.append(t); continue
        if state in parts: parts[state].append(t)
    if not ora: return None, 'prayer not found'
    if not all(parts['l%d' % n] for n in (4, 5, 6)): return None, 'II-Nocturn lessons not all found'
    if not noct3: return None, 'III-Nocturn homily not recognised'
    e = {'rank': rank.group(1), 'oratio': join(ora), 'noct3': noct3[0], 'noct3_note': 'machine reading: ' + noct3[1]}
    for n in (4, 5, 6):
        e['l%d' % n] = join(parts['l%d' % n])
        if parts['r%d' % n]:
            r = join(parts['r%d' % n]); e['r%d' % n] = 'R. ' + r if not r.startswith('R.') else r
    if mem: e['mem_note'] = 'machine reading: ' + join(mem)
    if l13 == 'common': e['l13_common'] = True
    if not re.search(r'(Qui tecum|Qui vivis|Per Dóminum|Per eúndem|Per Dominum|Per eundem|Per)\b[^.]{0,40}\.$', e['oratio']):
        return None, 'the prayer does not end with its conclusion (cut short?)'
    return e, None

def common_of(title):
    t = plain(title)
    if re.search(r'\bmart', t): return None
    if 'virg' in t: return 'virg'
    if 'vid' in t or ('virg' not in t and re.search(r'\bb\. (anna|marg|joann?a|stephan|colomb|lucia|agnet|osann|catharin|hosann|sibyll|benvenut|emili|vilan|zedisl)', t)): return 'nec'
    if 'abb' in t: return 'abb'
    if re.search(r'\bep\.|episc|pap', t): return 'conf_pont'
    if 'conf' in t: return 'conf'
    return None

def names_of(title, e):
    """the name's cases, from the feast's own text where they stand there (accents as printed); missing cases are formed
    by the regular declension of the nominative or accusative found"""
    m = re.match(r'^(?:B\.|S\.|BB\.|SS\.)\s+([A-Za-zÆæŒœ]+)', title)
    if not m: return None
    stem = plain(m.group(1))[:3]
    words = re.findall(r'[^\W\d_]+', e['oratio'] + ' ' + e['l4'])
    found = [w for w in words if plain(w).startswith(stem) and w[0].isupper()]
    nom = re.findall(r'^([^\W\d_]+)', e['l4'])
    nom = nom[0] if nom and plain(nom[0]).startswith(stem) else None
    acc = next((w for w in found if plain(w).endswith(('em', 'um', 'am'))), None)
    gen = next((w for w in found if plain(w).endswith(('is', 'ii', 'ae', 'æ')) and w != nom), None)
    if not nom: return None
    p = plain(nom)
    if not gen:
        if p.endswith('us'): gen = nom[:-2] + 'i'
        elif acc and plain(acc).endswith('em'): gen = acc[:-2] + 'is'
        elif p.endswith('a'): gen = nom[:-1] + 'æ'
        else: return None
    if p.endswith('ius'): voc, dat = nom[:-2], nom[:-2] + 'o'
    elif p.endswith('us'): voc, dat = nom[:-2] + 'e', nom[:-2] + 'o'
    elif p.endswith('a'): voc, dat = nom, nom[:-1] + 'æ'
    else: voc, dat = nom, (gen[:-2] + 'i' if plain(gen).endswith('is') else gen)
    return {'nom': nom, 'gen': gen, 'dat': dat, 'acc': acc or nom, 'voc': voc}

def main():
    rd, needf = sys.argv[1], sys.argv[2]
    heads = {}
    for n in range(1, 2193):
        hs = [b.get('text', '').strip() for b in blocks(rd, n) if b.get('category') == 'Page-header']
        heads[n] = next((h for h in hs if h.startswith('Die ')), '')
    out, report = {}, []
    for d, key, cls, season, title, have in json.load(open(needf)):
        if cls not in ('SD', 'D', 'S') or have or season in ('pasch', 'pasc'): continue
        mm, dd = int(d[5:7]), int(d[8:10])
        seg, pp = seg_for(rd, heads, mm, dd)
        if not seg: report.append((d, title, 'feast not found by its running head')); continue
        e, why = parse(seg)
        if not e: report.append((d, title, why)); continue
        com = common_of(title)
        if not com: report.append((d, title, 'no Common on the site yet for this kind of saint')); continue
        nm = names_of(title, e)
        if not nm: report.append((d, title, "the saint's name forms were not found in the text")); continue
        e.update({'title': title, 'common': com, 'names': nm, 'machine': True,
                  'pages': 'pdf pp. %d-%d — machine reading, not yet checked against the book' % pp})
        out[key] = e; report.append((d, title, 'taken'))
    out['_note'] = __doc__.strip().split('\n\n')[0]
    json.dump(out, open(os.path.join(HERE, 'fix', 'sancti_machine.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for r in report: print('%s  %-55s %s' % r)
    print(len([k for k in out if not k.startswith('_')]), 'feasts taken')

if __name__ == '__main__':
    main()
