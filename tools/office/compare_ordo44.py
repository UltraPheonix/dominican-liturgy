"""Compare the Office engine (js/orank.js) with the Ordo O.P. 1944 (tools/ordo44/ordo1944b.json, parsed from the PDF text layer):
Vespers of the day or of the following (a capitulo), Compline psalms (Dom./fer.), preces at Prime.
usage: python3 tools/office/compare_ordo44.py [--list]"""
import json, re, subprocess, sys, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = {r['date']: r for r in json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), '1944'], capture_output=True, text=True, check=True).stdout)}
O = json.load(open(os.path.join(REPO, 'tools/ordo44/ordo1944b.json')))
LIST = '--list' in sys.argv
stats = {k: [0, 0, []] for k in ('vesp', 'compl', 'preces')}
for o in O:
    r = E.get(o['date']); t = re.sub(r'\s+', ' ', o['text'] or '')
    if not r or not t: continue
    # Vespers: the first 'Vesp.'/'VF.' phrase
    m = re.search(r'(VF\.|V[eE]sp\.)\s*([^—]{0,50})', t)
    if m:
        s = m.group(2)
        ordo = 'next' if re.match(r'(\([^)]*\)\s*)?(Dom[.,]?\s*(\([^)]*\)\s*)?)?(a\.? cap\.?\s*(\([^)]*\)\s*)?)?seq', s) or re.match(r'(\([^)]*\)\s*)?a\.? cap', s) else 'cur'
        eng = r['vesperae']['of']; eng = 'cur' if eng == 'none' else eng
        k = stats['vesp']; k[0] += 1
        if ordo == eng: k[1] += 1
        else: k[2].append('%s %s | Ordo: %s | engine: %s (%s, next %s)' % (o['date'], (o['head'] or '')[:50], m.group(0)[:50], eng, r['cls'], E.get(o['date'], {}).get('title', '')[:30]))
    m = re.search(r'Compl\.\s*([^—]{0,30})', t)
    if m and re.match(r'(fer|Dom|B\.M\.V\. \(Ps\. Dom)', m.group(1)):
        ordo = 'feria' if m.group(1).startswith('fer') else 'dom'
        eng = r['completorium']['psalms']
        k = stats['compl']; k[0] += 1
        if ordo == eng: k[1] += 1
        else: k[2].append('%s %s | Ordo: %s | engine: %s (%s %s)' % (o['date'], (o['head'] or '')[:50], m.group(0)[:30], eng, r['cls'], r['title'][:30]))
    if re.search(r'In Prima Preces|Prima Preces', t):
        k = stats['preces']; k[0] += 1
        if r['preces']['prima']: k[1] += 1
        else: k[2].append('%s %s | Ordo: In Prima Preces | engine: none (%s %s)' % (o['date'], (o['head'] or '')[:50], r['cls'], r['title'][:30]))
for k, (n, ok, bad) in stats.items():
    print('%-7s %3d/%3d agree' % (k, ok, n))
    if LIST:
        for b in bad: print('   ', b)
