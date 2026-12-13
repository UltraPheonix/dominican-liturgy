#!/usr/bin/env python3
"""The Rubricæ generales of the two Breviaries, from the laptop's machine reading (dots.mocr), for the page
breviary-rubrics.html (Joseph 13 Dec 2026: "read the rubrics of the 1909 and the 1954 office and put them on the website in
Latin and English").

  1909: Breviarium O.P. (Cormier), vol. 1, pdf pp. 42-71 (book pp. xxxviiij-lxv)
  1924: Breviarium S.O.P. (Theissling), pdf pp. 37-74 (book pp. [17]-[54]): the rubrics in force for the 1954 Office

Structure as printed: sections "§ N" with a title, numbered paragraphs ("2." in 1909, "2 —" in 1924), unnumbered notes.
Lines broken at the narrow columns are joined, words hyphenated at a line end are mended. Nothing else is changed: the
text is the machine reading, marked on the page as not yet checked against the book. English is added later, by paragraph
(en field), as an AI translation, labelled.

python3 tools/office/rubrics/brevrub.py DIR_1909 DIR_1924  ->  data/brevrub.json (keeps any English already there)
"""
import json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(REPO, 'data', 'brevrub.json')
ED = {'1909': {'pages': range(42, 72), 'title': 'Rubricæ generales tam de Tempore quam de Sanctis juxta ritum Breviarii FF. Sac. Ord. Prædicatorum',
               'source': 'Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909), vol. 1, pp. xxxviiij–lxv'},
      '1924': {'pages': range(37, 75), 'title': 'Rubricæ generales Breviarii juxta ritum S. Ordinis Prædicatorum',
               'source': 'Breviarium juxta ritum S. Ordinis Prædicatorum (Theissling, Rome 1924), pp. [17]–[54]'}}

def blocks(d, n):
    try: return json.load(open(os.path.join(d, 'p%04d.json' % n), encoding='utf-8'))
    except Exception: return []

def printed(bl):
    for b in bl:
        if b.get('category') == 'Page-header':
            t = b.get('text', '').strip()
            if re.fullmatch(r'\[?\d+\]?\.?|[ivxlcdmIVXLCDM]+j?\.?', t): return t.rstrip('.')
    return ''

def mend(s):
    s = s.replace(' / ', ' ').replace('\n', ' ')
    s = re.sub(r'(\w)- (\w)', lambda m: m.group(1) + m.group(2) if m.group(2).islower() else m.group(0), s)
    return re.sub(r'\s+', ' ', s).strip()

SEC = re.compile(r'^#*\s*§\s*([IVXLC]+)\.?\s*(?:—|-)?\s*(.*)$')
NUM = re.compile(r'^(\d+)\s*(?:—|\.)\s+(.*)$', re.S)

def build(d, ed):
    secs, cur, last = [], None, None
    head_done = False
    seen = set()
    for n in ed['pages']:
        bl = blocks(d, n); pg = printed(bl)
        sig = ''.join(b.get('text', '') for b in bl if b.get('category') not in ('Page-header', 'Page-footer'))[:300]
        if sig in seen: continue           # the 1909 scan has a page twice (book p. xlij)
        seen.add(sig)
        for b in bl:
            cat = b.get('category', '')
            if cat in ('Page-header', 'Page-footer', 'Picture'): continue
            t = b.get('text', '').strip(); t0 = re.sub(r'^#+\s*', '', t)
            m = SEC.match(t0)
            if m and not re.match(r'^num\b', m.group(2)):
                cur = {'id': m.group(1), 'title': mend(m.group(2)).rstrip('.'), 'paras': []}; secs.append(cur); last = None; continue
            if cur is None: continue           # the book's title lines before § I
            if cat == 'Section-header' and not cur['title']:
                cur['title'] = mend(t0).rstrip('.'); continue
            if not cur['title'] and not cur['paras'] and not NUM.match(t0) and len(t0) < 90:
                cur['title'] = mend(t0).rstrip('.'); continue
            if t0.startswith('<table'):
                cur['paras'].append({'n': '', 'la': t0, 'page': pg, 'table': True}); last = None; continue
            nm = NUM.match(t0)
            cont = last is not None and not nm and (t0[:1].islower() or not re.search(r'[.:;!?)]$', last['la']))
            if cont:
                last['la'] = mend(last['la'] + (' ' if not last['la'].endswith('-') else '') + t0) if not last['la'].endswith('-') \
                    else mend(last['la'][:-1] + t0)
                continue
            p = {'n': nm.group(1) if nm else '', 'la': mend(nm.group(2) if nm else t0), 'page': pg}
            if not nm and not cur['paras'] and cur['id'] == 'I':
                p['n'] = '1'                    # the first paragraph of § I is printed without its number
            cur['paras'].append(p); last = p
    # a section printed twice (the duplicated page of the 1909 scan): keep the later, fuller run
    out = []
    for sec in secs:
        ids = [x['id'] for x in out]
        if sec['id'] in ids: out = out[:ids.index(sec['id'])]
        out.append(sec)
    for sec in out:
        if not sec['title'] and sec['paras'] and not sec['paras'][0]['n'] and len(sec['paras'][0]['la']) < 160:
            sec['title'] = sec['paras'].pop(0)['la'].rstrip('.')
    return out

# The 1924 section titles are set in spaced small capitals, which the reader garbles. These are mended where the reading
# leaves no doubt (letters dropped or run together); still to be confirmed on the page like the rest.
TITLES24 = {'II': 'De divisione Dominicarum, Feriarum et Vigiliarum', 'X': 'Quæ sit Dominica prima Adventus',
            'XI': 'De Festorum Celebratione', 'XIII': 'De diversitate Festivitatum', 'XIV': 'De Festo habente solam Memoriam',
            'XX': 'De Festis Totis Duplicibus I et II classis', 'XXII': 'De Divisione Octavarum', 'XXIV': 'De Octavis trium Lectionum',
            'XXV': 'De Octavis Simplicibus', 'XXVII': 'De Octavis Solemnissimis', 'XL': 'De Officio quotidiano B. M. V.'}

def mend_titles(secs, ref):
    for s in secs:
        if s['id'] in TITLES24 and s['title'] != TITLES24[s['id']]:
            s['title_read'] = s['title']; s['title'] = TITLES24[s['id']]

def main():
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    out = {'_note': 'Machine reading of the Breviaries (laptop, dots.mocr), not yet checked against the books; English: AI translation, labelled. Built by tools/office/rubrics/brevrub.py.'}
    ref = None
    for ed, d in (('1909', sys.argv[1]), ('1924', sys.argv[2])):
        secs = build(d, ED[ed])
        if ref is None: ref = secs
        else: mend_titles(secs, ref)
        prev = {(s['id'], p['n'], p['la'][:40]): p.get('en') for s in old.get(ed, {}).get('sections', []) for p in s['paras']}
        for s in secs:
            for p in s['paras']:
                e = prev.get((s['id'], p['n'], p['la'][:40]))
                if e: p['en'] = e
        out[ed] = {'title': ED[ed]['title'], 'source': ED[ed]['source'], 'sections': secs}
        print(ed, len(secs), 'sections,', sum(len(s['paras']) for s in secs), 'paragraphs,', sum(len(p['la'].split()) for s in secs for p in s['paras']), 'words')
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

if __name__ == '__main__':
    main()
