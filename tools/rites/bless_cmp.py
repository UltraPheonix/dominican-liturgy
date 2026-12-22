"""bless_cmp.py READINGS : every Latin line of the blessings against the machine readings of its page (made for checking; the readings stay outside the repository).
READINGS is a json {"1909": {"pdf": text}, "1924": {...}, "F": {"page": text}}. Words that are not found in order on the cited page or the next are listed."""
import json, re, sys, difflib, unicodedata, os
R = json.load(open(sys.argv[1], encoding='utf-8')); J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'rites', 'blessings.json'), encoding='utf-8'))
def W(s):
    s = s.replace('✠', ' ').replace('℣', ' ').replace('℟', ' ').replace('¶', ' ').replace('*', ' ').replace('⁎', ' ').replace('†', ' ').replace('\u2060', '')
    s = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '', s); return [w for w in re.findall(r"[^\W\d_]+", s)]
sk = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w.replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'ae')) if not unicodedata.combining(c)).lower()
bad = 0; n = 0
for ed, e in J['editions'].items():
    for p in e['parts']:
        for l in p['lines']:
            if l['k'] == 'H2' or not l['la']: continue
            la = re.sub(r'\[\+[^\]]*\]', ' ', l['la']); la = re.sub(r'\[\[[a-z]+=[a-z,]+\|(.*?)\]\]', r'\1 ', la)
            w = W(la)
            if not w: continue
            m = re.search(r'pdf (\d+)', l['src']); pg = int(m.group(1)); b = 'F' if l['src'].startswith('Form') else '1909' if '1909' in l['src'] else '1924'
            if b == 'F': pg = int(re.search(r'pp?\. (\d+)', l['src']).group(1))
            t = W('\n'.join(R[b].get(str(q), '') for q in (pg, pg + 1)))
            n += 1
            S = [sk(x) for x in w]; T = [sk(x) for x in t]
            sm = difflib.SequenceMatcher(None, S, T, autojunk=False); mb = [x for x in sm.get_matching_blocks() if x.size]
            # the place on the page: the window with the most words in common
            if not mb: print(ed, p['id'], l['src'][-22:], 'NOT FOUND:', la[:90]); bad += 1; continue
            best = max(mb, key=lambda x: x.size); lo = max(0, best.b - best.a - 6); hi = min(len(T), lo + len(S) + 14)
            sm = difflib.SequenceMatcher(None, w, t[lo:hi], autojunk=False); d = []
            for op, a1, a2, b1, b2 in sm.get_opcodes():
                if op == 'equal' or (op == 'insert' and (a1 in (0, len(w)))): continue
                x, y = w[a1:a2], t[lo:hi][b1:b2]
                if ''.join(x) == ''.join(y): continue
                if a2 == len(w) and op == 'replace' and [q for q in x] == y[:len(x)]: continue
                d.append((' '.join(x), ' '.join(y)[:60]))
            if d: bad += 1; print(ed, p['id'], re.sub(r'.*?, (vol\. 1, )?', '', l['src']), l['k'], d[:7])
print(n, 'lines,', bad, 'with something to look at')
