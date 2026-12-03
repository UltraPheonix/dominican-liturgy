"""Post-processor of the 1954 Office data (data/office/), run after compact.py / fix_missing.py / compline49.py.
Idempotent; run from the repo root:  python3 tools/office/fix54.py   (then: python3 tools/check/office.py --rite 1954)

The Divinum Officium engine that produced data/office is no longer on disk, so the live errors found by tools/check/office.py
are repaired here, each with its source:

 1. Empty rows ['', ''] (DO prints an empty row where Domine labia / Deus in adjutorium are omitted: All Souls, the Triduum,
    Easter week) are dropped; the priest's variants 'p.i' are re-indexed.
 2. Psalm headings carry Divinum Officium's half-verse letters ('Psalmus 44(2a-10b)'): the letters are dropped
    ('Psalmus 44(2-10)'); the verses themselves are untouched.
 3. 'N.' in the Lauds versicle of the Common ('Ora pro nobis, beáte N.'): the saint's name in the vocative, as the Breviary
    prints it where it gives the versicle in full (Brev. S.O.P. 1909, e.g. 'Ora pro nobis beate Pater Dominice', 'beate
    Petre', 'beata Agnes'; the 1909 text layer tools/b09/text); the other names in the vocative of the form the Missale
    O.P. 1939 prints in the saint's Collect (data/orations.js).
 4. A Common prayer with 'N.' used for a saint who has a Collect of his own: the Collect of the Missale O.P. 1939 (page in
    data/orations.js 'src'; the Office prayer of a saint is the Collect of his Mass), English from the St Dominic Missal
    1959 as on the Mass pages; for a commemorated Saint with a Memoria in the Missal, data/memoriae.js.
 5. Divinum Officium leftovers: '$Tu autem', '1 Reg7:1-2', unresolved references, the typo 'promissióibus'.
"""
import glob, json, os, re, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(REPO, 'data', 'office')


def load_js(name, var):
    out = subprocess.run(['node', '-e', 'global.window={};require(%r);process.stdout.write(JSON.stringify(window.%s))'
                          % (os.path.join(REPO, 'data', name), var)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


ORA = load_js('orations.js', 'ORATIONS')
MEM = load_js('memoriae.js', 'MEMORIAE')


def jspell(s):
    """the Office's spelling (consonantal i as j, as the 1954 data prints it: Jesum, ejus, cujus, adjuvémur)"""
    s = re.sub(r'(?<![qQgG]u)(?<=[aeiouáéíóúAEIOU])i(?=[aeiouáéíóú])', 'j', s)   # not after qu-/gu- (quiétis)
    s = re.sub(r'\bI(?=[aeouáéóú])', 'J', s)
    s = re.sub(r'\bi(?=[aeouáéóú])', 'j', s)
    s = re.sub(r'\b(ad|Ad|sub|ob|con|ma)i(?=[aeiouáéíóú])', r'\1j', s)
    return s


CONCL_LA = re.compile(r'\s*(Per D[óo]minum|Per e[úu]ndem|Per e[úu]mdem|Qui vivis|Qui tecum|D[óo]minum nostrum I)')
CONCL_EN = re.compile(r'[:;,]?\s*(through (?:our|the same)|who live[s]? and reign)', re.I)


def split_prayer(t, en=False):
    """a Missal Collect -> (body, conclusion)"""
    m = (CONCL_EN if en else CONCL_LA).search(t)
    if not m: return t.strip(), ''
    body, concl = t[:m.start()].rstrip(' ;:,'), t[m.start():].lstrip(' :;,')
    if en: body += '.'; concl = concl[0].upper() + concl[1:]
    else: body += '.'
    return body, concl


def office_lines(t, en=False):
    body, concl = split_prayer(t, en)
    if not en: body, concl = jspell(body), jspell(concl)
    out = '<c>%s</c>%s' % (body[0], body[1:])
    if concl: out += '\n<h>%s</h>%s' % (concl[0], concl[1:])
    return out


def collect(key=None, mem=None):
    if mem:
        m = MEM[mem]; return m['or'][0], m['or'][1], m.get('src', '')
    o = ORA[key]; return o['or'][0], o['or'][1], o.get('src', '')


# 3. the Lauds versicle: MM-DD -> vocative (both columns: the English column prints the Latin versicle)
VOC = {'11-05': 'beáte Martíne', '11-19': 'beáta Elísabeth', '01-18': 'beáta Margaríta', '02-08': 'beáte Joánnes',
       '04-20': 'beáta Agnes', '04-28': 'beáte Paule', '04-29': 'beáte Petre', '04-30': 'beáta Catharína',
       '05-10': 'beáte Antoníne', '05-24': 'beáte Pater Domínice', '05-26': 'beáte Philíppe', '07-03': 'beáte Irenǽe',
       '07-05': 'beáte Antóni María', '07-15': 'beáte Henríce', '07-26': 'beáta Anna', '08-07': 'beáte Cajetáne',
       '08-16': 'beáte Jóachim', '08-25': 'beáte Ludovíce', '08-27': 'beáte Joseph', '08-31': 'beáte Raymúnde',
       '09-02': 'beáte Stéphane', '09-18': 'beáte Joánnes', '09-20': 'beáte Francísce', '10-06': 'beáte Bruno',
       '10-14': 'beáte Callíste'}
# the title that must be the day's (so that a different year's calendar is not touched)
VOC_T = {'11-05': 'Martini', '11-19': 'Elisabeth', '01-18': 'Margarit', '02-08': 'Matha', '04-20': 'Agnetis', '04-28': 'Pauli a Cruce',
         '04-29': 'Petri', '04-30': 'Catharin', '05-10': 'Antonini', '05-24': 'Dominici', '05-26': 'Philippi', '07-03': 'Iren',
         '07-05': 'Zaccaria', '07-15': 'Henrici', '07-26': 'Ann', '08-07': 'Cajetani', '08-16': 'Joachim', '08-25': 'Ludovici',
         '08-27': 'Calasanct', '08-31': 'Raymundi', '09-02': 'Stephani', '09-18': 'Massias', '09-20': 'Possadas', '10-06': 'Brunonis',
         '10-14': 'Callisti'}

# 4. Common prayers with N. -> (incipit of the wrong prayer, whose prayer (regex on the title or commemoration), Collect)
#    'who' is matched against the commemoration heading the prayer stands under, else the day's title.
PRAYERS = [
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Vercell', ('S1201b', None)),
    ('Adésto, Dómine, supplicatiónibus', r'Capillas', ('S0115', None)),
    ('Indulgéntiam nobis', r'Margarit', ('S0118', None)),
    ('Indulgéntiam nobis', r'Prisc', (None, '0118|S. Priscæ Virg. et Mart.')),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Vedast', (None, '0206|SS. Vedasti et Amandi Epp. et Confessorum')),
    ('Indulgéntiam nobis', r'Ricci', ('S0213', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Sus+on', ('S0215', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Reginald', ('S0217b', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Albin', (None, '0301|S. Albini Ep. et Conf.')),
    ('Deus, qui pópulo tuo ætérnæ salútis', r'Thom', ('S0307', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Sansedon', ('S0320b', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Vincentii Ferr', ('S0405', None)),
    ('Indulgéntiam nobis', r'Agnetis de Monte', ('S0420', None)),
    ('Adésto, Dómine, supplicatiónibus', r'Petri Martyris', ('S0429', None)),
    ('Indulgéntiam nobis', r'Catharin(æ|ae) Senensis', ('S0430', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Pii V', ('S0505', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Antonini', ('S0510', None)),
    ('Indulgéntiam nobis', r'Imeld', ('S0513b', None)),
    ('Da, quǽsumus, omnípotens Deus: ut beáti', r'Translatione S\. P\. N\. Dominici', ('S0524', None)),
    ('Infirmitátem nostram', r'Guillelmi', ('S0529b', None)),
    ('Præsta, quǽsumus, omnípotens Deus: ut, qui gloriósos', r'Septem Fratrum', ('S0710', None)),
    ('Intercéssio nos, quǽsumus, Dómine, beáti', r'Sylens', ('S1220', None)),
]


def fix_prayer(la, en, title):
    """replace each Common prayer with N. by the saint's Collect (Latin cell la, English cell en: same order of prayers)"""
    used = []
    def subject(text, pos):
        heads = [m for m in re.finditer(r'^<r>Commemorati(?:o|on)[^<]*</r>$', text[:pos], re.M)]
        return re.sub(r'<[^>]+>', '', heads[-1].group(0)) if heads else title
    out_la, out_en = la, en
    lines = la.split('\n')
    for i, l in enumerate(lines):
        p = re.sub(r'<[^>]+>', '', l)
        if not re.search(r'\bN\.', p): continue
        pos = la.find(l)
        who = subject(la, pos)
        for inc, rx, (key, mem) in PRAYERS:
            if p.startswith(inc) and re.search(rx, who):
                used.append((l, key, mem)); break
    for l, key, mem in used:
        cla, cen, src = collect(key, mem)
        # the Latin: the prayer line and its conclusion line
        m = re.search(re.escape(l) + r'\n(<h>[PQ]</h>[^\n]*\n)?', out_la)
        new = office_lines(cla) + '\n'
        out_la = out_la[:m.start()] + new + out_la[m.end():]
        # the English: the first remaining English prayer line with N. (same order) and its conclusion
        if out_en:
            me = re.search(r'^(<c>[A-Z]</c>|)[^\n]*\bN\.[^\n]*\n(<h>[TW]</h>[^\n]*\n)?', out_en, re.M)
            if me: out_en = out_en[:me.start()] + office_lines(cen, True) + '\n' + out_en[me.end():]
    return out_la, out_en, [(k or m) for _, k, m in used]


# 4b. the Anniversary of those buried in our cemeteries (DO's 07-06 lists every prayer for the dead): the Missal's prayer
#     for this Anniversary (Kalendarium, 12 Jul. "Anniversarium sepultorum in Cœmeteriis nostris" -> In anniversario
#     defunctorum, pro pluribus, M39 pp. 116*-118*)
def fix_anniv(t, en):
    if not re.search(r'Commemorati(o|on)( of)? Anniversary of those buried', t): return t
    la, ten, src = collect('S1113')
    t = t.replace('Commemoratio Anniversary of those buried in our Cemeteries', 'Commemoratio Anniversarii sepultorum in Cœmeteriis nostris')
    head = re.search(r'Commemorati(o|on)[^\n]*Anniversar', t).start()
    op = t.find('rémus.\n', head) if not en else t.find('et us pray.\n', head)
    if op < 0: return t
    op = t.find('\n', op) + 1
    return t[:op] + (office_lines(ten, True) if en else office_lines(la)) + '\n<r>℟.</r> Amen.'


SIMPLE = [
    (' $Tu autem', ''),
    ('<r>1 Reg7:', '<r>1 Reg 7:'),
    ('promissióibus', 'promissiónibus'),
    ('Sancti/01-21:Ant Vespera 3 is missing!', ''),
    (' Psalterium/Common/Prayers:Alleluia Simplex is missing!', ''),
    (' Psalterium/Common/Prayers:Alleluja Simplex is missing!', ''),
]


def common_fixes(t):
    if not isinstance(t, str): return t
    for a, b in SIMPLE: t = t.replace(a, b)
    # 2. half-verse letters in psalm headings
    t = re.sub(r'(<r>Psalm(?:us)? \d+\()([^)<]*)(\)</r>)', lambda m: m.group(1) + re.sub(r'(\d)[a-z]', r'\1', m.group(2)) + m.group(3), t)
    return t


# 5. Ash Wednesday, Matins lesson 1: DO lost the Gospel's opening (Tempora/Quadp3-3:1-4); the Gospel of the day is Matt. 6:16-21
#    (Missale O.P. 1939, Feria IV Cinerum); the homily's opening of the Gospel, as on the other homily days of the data.
ASH = ('Tempora/Quadp3-3:1-4 is missing!',
       '<r>Lectio sancti Evangelii secundum Matthæum</r>\n<r>Matt 6:16-21</r>\n<c>I</c>n illo témpore: Dixit Jesus discípulis suis: Cum jejunátis, nolíte fíeri sicut hypócritæ tristes. Et réliqua.',
       '<r>Lesson of the holy Gospel according to Matthew</r>\n<r>Matt 6:16-21</r>\n<c>A</c>t that time, Jesus said to his disciples: When you fast, be not as the hypocrites, sad. And so on.')

# 3b. Common lessons with N. (the name inserted, as the rubric of the Common directs)
LESSON_N = {'05-24': [('Patris nostri N.,', 'Patris nostri Domínici,'), ('most blessed Father N. ', 'most blessed Father Dominic ')],
            '09-20': [('eáti N. dies', 'eáti Francísci dies'), ('he blessed N.,', 'he blessed Francis,')]}


def main():
    log = []
    cp = os.path.join(R, 'common.json'); C = json.load(open(cp, encoding='utf-8'))
    n = 0
    for k, v in C.items():
        w = common_fixes(v)
        if w != v: C[k] = w; n += 1
    json.dump(C, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    log.append('common.json: %d blocks' % n)
    for f in sorted(glob.glob(os.path.join(R, '20??', '??-??.json'))):
        md = f[-10:-5]; d = json.load(open(f, encoding='utf-8')); orig = json.dumps(d, ensure_ascii=False, sort_keys=True)
        B = d['b']; title = ' '.join(d.get('t') or [])
        txt = lambda k: B.get(k) if k in B else C.get(k, '')
        for k in list(B):
            B[k] = common_fixes(B[k])
            if ASH[0] in B[k]:
                en = 'Reading 1' in B[k] or 'Grant, Lord' in B[k]
                B[k] = B[k].replace(ASH[0] + '\n', (ASH[2] if en else ASH[1]) + '\n')
            for a, b in LESSON_N.get(md, []):
                if re.search(VOC_T.get(md, '^$'), title): B[k] = B[k].replace(a, b)
        # 3. the Lauds versicle
        if md in VOC and re.search(VOC_T[md], d['t'][0] if d.get('t') else ''):
            for k in list(B):
                B[k] = re.sub(r'(Ora pro nobis, )beát[ae] N\.\.?', lambda m: m.group(1) + VOC[md] + '.', B[k])
                B[k] = re.sub(r'(Ora pro nobis, )beát[ae] N\.,', lambda m: m.group(1) + VOC[md] + ',', B[k])
        # 4. prayers: by row pairs, so that Latin and English stay together
        done = {}
        def rows_all():
            for h, rows in d['h'].items(): yield rows
            for h, p in (d.get('p') or {}).items():
                if p.get('all'): yield p['all']
                if p.get('i'): yield list(p['i'].values())
        for rows in rows_all():
            for r in rows:
                if len(r) < 2 or r[0] not in B or r[0] in done: continue
                la, en = B[r[0]], B.get(r[1], '')
                if re.search(r'\bN\.', re.sub(r'<[^>]+>', '', la)):
                    nla, nen, used = fix_prayer(la, en, title)
                    nla2, nen2 = fix_anniv(nla, False), fix_anniv(nen, True) if r[1] in B else nen
                    if nla2 != la:
                        B[r[0]] = nla2; done[r[0]] = 1
                        if r[1] in B and nen2 != en: B[r[1]] = nen2
                        log.append('%s %s prayer: %s' % (f[-15:-5], r[0], ','.join(used) or 'anniversary S1113'))
        # 1. empty rows
        empty = lambda r: all(not txt(c) for c in r)
        for h in list(d['h']):
            rows = d['h'][h]; p = (d.get('p') or {}).get(h) or {}
            pi = p.get('i') or {}
            keep = [i for i, r in enumerate(rows) if not (empty(r) and (str(i) not in pi or empty(pi[str(i)])))]
            if len(keep) != len(rows):
                newi = {str(j): pi[str(i)] for j, i in enumerate(keep) if str(i) in pi}
                d['h'][h] = [rows[i] for i in keep]
                if 'i' in p: p['i'] = newi
            if p.get('all'): p['all'] = [r for r in p['all'] if not empty(r)]
        for k in [k for k, v in B.items() if v == '']:
            if not any(k in r for rows in rows_all() for r in rows): del B[k]
        if json.dumps(d, ensure_ascii=False, sort_keys=True) != orig:
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(log))


if __name__ == '__main__':
    main()
