"""Compare the Office engine (js/orank.js, via tools/office/orank_dump.js 1944) with the Ordo O.P. 1944 (tools/ordo44/ordo1944b.json,
parsed from the PDF text layer, so OCR-noisy). A field is compared only where BOTH sides carry it for that day.
Prints a compact per-field table; the full list of disagreements (date, field, Ordo text verbatim, engine value) goes to
tools/check/out/ordo44_compare.txt. Judges nothing: it only reports.
usage: python3 tools/office/compare_ordo44.py [--list]    (--list also prints every disagreement)"""
import json, re, subprocess, sys, os, unicodedata
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = {r['date']: r for r in json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), '1944'], capture_output=True, text=True, check=True).stdout)}
O = json.load(open(os.path.join(REPO, 'tools/ordo44/ordo1944b.json')))
LIST = '--list' in sys.argv
FIELDS = [('vesp', 'Vespers: of the day / of the following (a capitulo)'), ('compl', 'Compline psalms (Dom./fer.)'),
          ('preces', 'Preces at Prime (Ordo says "In Prima Preces")'), ('preces_compl', 'Preces at Compline (Ordo says "Preces" after "Compl.")'),
          ('rank', 'Rank class of the Office (Tot. Dupl. 1/2 cl., Dupl., Semid., Simpl., 3 Lect.)'),
          ('title', 'Office of the day (a distinctive word of the engine title found in the Ordo heading)'),
          ('lauds_mem', 'Commemorations at Lauds: some / none (presence only)'), ('vesp_mem', 'Commemorations at Vespers: some / none (presence only)'),
          ('te_deum', 'Te Deum (Ordo says "Omitt. Te Deum" or "- Te Deum")'), ('lessons', 'Lessons (only Ordo "3 Lect.")')]
st = {k: [0, 0] for k, _ in FIELDS}; bad = []
def norm(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.replace('æ', 'ae').replace('Æ', 'Ae')).encode('ascii', 'ignore').decode().lower())
def put(date, f, ordo, eng, ok):
    st[f][0] += 1
    if ok: st[f][1] += 1
    else: bad.append((date, f, ordo, eng))
RANKS = {('T', 1): 'TD1', ('T', 2): 'TD2', ('T', 0): 'TD'}
for o in O:
    r = E.get(o['date']); t = re.sub(r'\s+', ' ', o['text'] or '')
    if not r or not t: continue
    d = o['date']; ctx = '%s | %s' % ((o['head'] or '')[:60], r['title'][:40])
    vm = re.search(r'(VF\.|V[eE]sp\.)', t)
    vtxt = t[vm.start():] if vm else ''
    vseg = re.split(r'Compl\.', vtxt)[0] if vm else ''
    ctxt = vtxt[vtxt.find('Compl.'):] if 'Compl.' in vtxt else ''
    # --- the original three
    m = re.search(r'(VF\.|V[eE]sp\.)\s*([^—]{0,50})', t)
    if m:
        s = m.group(2)
        ordo = 'next' if re.match(r'(\([^)]*\)\s*)?(Dom[.,]?\s*(\([^)]*\)\s*)?)?(a\.? cap\.?\s*(\([^)]*\)\s*)?)?seq', s) or re.match(r'(\([^)]*\)\s*)?a\.? cap', s) else 'cur'
        eng = r['vesperae']['of']; eng = 'cur' if eng == 'none' else eng
        put(d, 'vesp', m.group(0)[:50], '%s (%s, next %s)' % (eng, r['cls'], E.get(d, {}).get('title', '')[:30]), ordo == eng)
    m = re.search(r'Compl\.\s*([^—]{0,30})', t)
    if m and re.match(r'(fer|Dom|B\.M\.V\. \(Ps\. Dom)', m.group(1)):
        ordo = 'feria' if m.group(1).startswith('fer') else 'dom'
        put(d, 'compl', m.group(0)[:30], '%s (%s %s)' % (r['completorium']['psalms'], r['cls'], r['title'][:30]), ordo == r['completorium']['psalms'])
    if re.search(r'In Prima Preces|Prima Preces', t):
        put(d, 'preces', 'In Prima Preces', 'prima=%s (%s)' % (r['preces']['prima'], ctx), bool(r['preces']['prima']))
    # --- new fields
    if ctxt and re.search(r'Preces', ctxt):
        put(d, 'preces_compl', re.search(r'.{0,25}Preces.{0,10}', ctxt).group(0), 'completorium=%s (%s)' % (r['preces']['completorium'], ctx), bool(r['preces']['completorium']))
    h = o['head'] or ''
    hs = re.split(r'\s[—-]|—|Offic\.|Ps\. ?fer', h)[0]            # the rank is printed before the first dash
    tok = None
    cl = re.search(r'(?<![A-Za-z0-9])(2|II|1|I|i|t)\W{0,3}[ai]?\W{0,3}cl', hs)
    num = '2' if cl and cl.group(1) in ('2', 'II') else '1' if cl and cl.group(1) in ('1', 'I', 'i') else None
    if re.search(r'T[oö]t\W{0,3}\s*(?:Alb\.|Rb\.|Rub\.)?\s*Dupl', hs): tok = 'TD' + (num or '') if (num or not cl) else None
    elif re.search(r'\bDupl\W{0,3}\s*(?:Alb\. )?\W{0,3}(2|II|1|I|i)\W{0,3}[ai]?\W{0,3}cl', hs) and num: tok = 'TD' + num
    elif re.search(r'\bSemid', hs): tok = 'SD'
    elif re.search(r'\bSimpl', hs): tok = 'S'
    elif re.search(r'\bDupl', hs): tok = 'D'
    elif re.search(r'3 Lect', hs): tok = '3L'
    if tok and tok != 'TD?':
        put(d, 'rank', h[:70], '%s (%s)' % (r['cls'], r['rank']), tok == r['cls'])
    words = [w for w in re.findall(r'[A-Za-zÀ-ÿ]+', r['title'] or '') if len(w) >= 5 and w.lower() not in ('sancti', 'sanctae', 'beatae', 'octavam', 'octava', 'infra', 'dominica', 'feria', 'vigilia', 'domini', 'ejusdem', 'virginis', 'martyris', 'confessoris', 'pontificis')]
    if words and r['kind'] in ('feast', 'tfeast'):
        w = norm(words[0])[:6]
        put(d, 'title', h[:70], r['title'][:50], w in norm(h))
    if vm:
        if re.search(r'nulla mem', vseg): ordo = False
        elif re.search(r'\bm+\.|\bmem\.|ttm\.', vseg[4:]): ordo = True
        else: ordo = None
        if ordo is not None:
            put(d, 'vesp_mem', vseg[:60], '%d memoriae (%s)' % (len(r['vesperae']['memoriae']), ctx), ordo == bool(r['vesperae']['memoriae']))
    lseg = re.split(r'In Miss|In M\.|In omn|Hodie |VF\.|V[eE]sp\.', t)[0]
    lseg = lseg[len(h[:20]):]
    if re.search(r'(?<![A-Za-z])m\.\s', lseg):
        put(d, 'lauds_mem', re.search(r'.{0,20}(?<![A-Za-z])m\..{0,30}', lseg).group(0), '%d memoriae (%s)' % (len(r['laudes']['memoriae']), ctx), bool(r['laudes']['memoriae']))
    if re.search(r'Omitt\. ?Te Deum', t): put(d, 'te_deum', 'Omitt. Te Deum', 'teDeum=%s (%s)' % (r['teDeum'], ctx), r['teDeum'] is False)
    elif re.search(r'[—-]\s*Te Deum', t): put(d, 'te_deum', re.search(r'.{0,15}[—-]\s*Te Deum.{0,10}', t).group(0), 'teDeum=%s (%s)' % (r['teDeum'], ctx), r['teDeum'] is True)
    if re.search(r'\b3 Lect', t): put(d, 'lessons', '3 Lect.', 'lessons=%s (%s)' % (r['lessons'], ctx), r['lessons'] == 3)
out = ['Ordo 1944 vs engine: %d Ordo days, %d engine days' % (len(O), len(E)), '', '%-13s %5s %5s %5s  %s' % ('field', 'both', 'agree', 'diff', 'what')]
for k, what in FIELDS: out.append('%-13s %5d %5d %5d  %s' % (k, st[k][0], st[k][1], st[k][0] - st[k][1], what))
NOT = ['colour (Alb./Rub./Viol./...): the Ordo has it, the engine dump has no colour field',
       'lessons / nocturns in general: the Ordo gives the number only as "3 Lect." (all else is implied by the rank), so only that is compared',
       'names of the commemorations: Ordo abbreviations and OCR noise (only presence is compared)',
       'octave status: engine octaveOf is null for most octave days; the Ordo has only free text ("De Octava", "oct.")',
       'Athanasian Creed: not mentioned in the Ordo text',
       'rank "Dupl. I cl." and OCR-damaged rank tokens are skipped when the class cannot be read']
out += ['', 'Not compared: ' + '; '.join(NOT)]
FULL = os.path.join(REPO, 'tools/check/out/ordo44_compare.txt')
os.makedirs(os.path.dirname(FULL), exist_ok=True)
with open(FULL, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n\nDISAGREEMENTS (%d): date | field | Ordo text (verbatim, OCR) | engine value\n' % len(bad))
    for b in sorted(bad): f.write('%s | %s | %s | %s\n' % b)
print('\n'.join(out)); print('\nfull list (%d disagreements): tools/check/out/ordo44_compare.txt' % len(bad))
if LIST:
    for b in sorted(bad): print('%s | %s | %s | %s' % b)
