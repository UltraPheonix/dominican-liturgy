"""Site-wide check of the Office data (TODO 31), the Office counterpart of tools/check/year.py.

    python3 tools/check/office.py [--rite 1909|1954|all] [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--top N] [--json FILE] [--list KIND]

Reads data/office1909/ and data/office/ directly (no browser) and reports, per rite:
  ERRORS   stray OCR characters; a lesson number twice in one Hour; 'N.' left for a saint's name; run-on prayers (a prayer that runs into the next Office: headings,
           'pag.', two conclusions, too long); saints' prayers that name another saint; missing psalm shards; empty Hours;
           broken markup.
  WARNINGS placeholders ('in præparatione' / 'in preparation', by kind); saints' prayers that name no saint; unknown words
           (not in Divinum Officium, the Vulgate, GregoBase, the 1954 Office or the eye-checked 1909 fix files);
           Hours with more than 4% unknown words (the TODO A3 measure).
--list KIND prints every hit of one kind (e.g. --list runon, --list wrongprayer, --list stray, --list unknown, --list hours4).
Exit status 1 when there is an error. A browser check of the page (console errors) is tools/check/office_page.py.
"""
import argparse, collections, datetime, glob, gzip, json, os, re, sys, unicodedata

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B09 = os.path.join(REPO, 'tools', 'b09')
RITES = {'1909': os.path.join(REPO, 'data', 'office1909'), '1954': os.path.join(REPO, 'data', 'office')}
HOURS = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium']
WORD = re.compile(r"[A-Za-zÀ-ÿæœǽǼÆŒ]+")


def base(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return w.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')


def load_known():
    """word bases seen in the reference corpora (cache tools/b09/ref/latcnt3.json.gz, built by tools/b09/latcount.py) and in the
    eye-checked 1909 texts (a word read on the page is a real word)"""
    known = set()
    for f in ('/tmp/b09/latcnt3.json',):
        if os.path.exists(f): known |= set(json.load(open(f)))
    if not known:
        known |= set(json.load(gzip.open(os.path.join(B09, 'ref', 'latcnt3.json.gz'), 'rt')))
    for f in [os.path.join(B09, 'propers_fix.json')] + sorted(glob.glob(os.path.join(B09, 'fix', '*.json'))):
        try: known |= {base(w) for w in WORD.findall(json.dumps(json.load(open(f, encoding='utf-8')), ensure_ascii=False))}
        except Exception as e: print('fix file', f, e)
    # real words seen only in the 1909 hymns and rubrics (checked: Prime rubric, Te lucis / All Saints / Sunday hymns)
    known |= {base(w) for w in ('pronuntiánda', 'Cunctipoténtem', 'decantant', 'vocitátur', 'patiénsque', 'custodíque', 'Astrípotens',
                                'cremándo', 'concédens', 'procínctus')}
    return known


def verified_prayers():
    """eye-checked prayers of the 1909 fix files: normalised text -> title"""
    out = {}
    for f in [os.path.join(B09, 'propers_fix.json')] + sorted(glob.glob(os.path.join(B09, 'fix', '*.json'))):
        try: X = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        for k, v in X.items():
            if isinstance(v, dict):
                for kk in ('oratio', 'v1.oratio'):
                    if isinstance(v.get(kk), str): out[norm(v[kk])[:80]] = k
    return out


def norm(s): return ' '.join(base(w) for w in WORD.findall(s))


def plain(t):
    """Latin text of a block as read: one-letter initials joined to their word, tags dropped"""
    t = re.sub(r'<([ch])>(\w)</\1>', r'\2', t)
    return re.sub(r'<[^>]+>', ' ', t)


# ---- the 1909 calendar: saints' names, to tell whose prayer a prayer is ----
STOP = {'s', 'b', 'ss', 'bb', 'et', 'ep', 'conf', 'virg', 'mart', 'mm', 'abb', 'vid', 'doct', 'ap', 'apost', 'evang', 'papae', 'pp',
        'op', 'o', 'p', 'soc', 'sociorum', 'eius', 'ejus', 'translatio', 'commemoratio', 'octava', 'dies', 'infra', 'in', 'de', 'a', 'ab',
        'sancti', 'sanctae', 'beati', 'beatae', 'regis', 'reginae', 'ordinis', 'praedicatorum', 'fundatoris', 'patris', 'nostri', 'vigilia',
        'dedicatio', 'ecclesiae', 'basilicae', 'festum', 'sacratissimi', 'cordis', 'domini', 'mariae', 'virginis', 'deiparae', 'patriarchae',
        'archangeli', 'apostoli', 'apostolorum', 'martyrum', 'martyris', 'confessoris', 'episcopi', 'pontificis', 'viduae', 'abbatis',
        'eremitae', 'monachi', 'diaconi', 'presbyteri', 'levitae', 'innocentium', 'protomartyris', 'evangelistae', 'cathedra', 'romae',
        'antiochiae', 'inventio', 'exaltatio', 'crucis', 'quinti', 'ix', 'xi', 'xii', 'v', 'iv', 'ii', 'iii', 'i', 'cum', 'aliorum'}


def names_of(title):
    """significant name stems of a calendar title: its capitalised words that are not ranks or titles
    ('B. Lúciæ a Nárnia Virg. O.P.' -> ['luci', 'narn'])"""
    t = re.sub(r'\(.*?\)|~.*$', '', title)
    out = []
    for w in WORD.findall(t):
        b = base(w)
        if not w[:1].isupper() or b in STOP or b in GENERIC or len(b) < 4: continue
        out.append(b[:4])
    return out


def names_in(body):
    """name stems of the capitalised words of a prayer (not its first word)"""
    ws = WORD.findall(body)[1:]
    return {base(w)[:4] for w in ws if w[:1].isupper() and len(w) >= 4 and base(w) not in GENERIC and base(w) not in STOP}


def load_calendar():
    cal = collections.defaultdict(list)
    for l in open(os.path.join(B09, 'calendar1909.txt'), encoding='utf-8'):
        p = l.rstrip('\n').split('|')
        if len(p) >= 2 and re.match(r'\d\d-\d\d$', p[0]): cal[p[0]].append(p[1])
    return cal


GENERIC = {'deus', 'domine', 'dominus', 'domino', 'dominum', 'christi', 'iesu', 'iesum', 'christum', 'christe', 'christo', 'sancti',
           'beati', 'beatae', 'maria', 'mariae', 'genitricis', 'genitrix', 'virginis', 'virgo', 'virgine', 'virginem', 'ecclesiae', 'ecclesia',
           'ecclesiam', 'spiritus', 'spiritu', 'patris', 'pater', 'filii', 'filius', 'filium', 'trinitatis', 'crucis', 'dei', 'praesta', 'concede',
           'omnipotens', 'quaesumus', 'confessoris', 'confessorem', 'confessore', 'martyris', 'martyrem', 'martyres', 'martyrum', 'pontificis',
           'pontifice', 'pontificem', 'doctoris', 'apostoli', 'apostolorum', 'evangelistae', 'angelorum', 'angelos', 'archangeli', 'sanctorum',
           'sanctis', 'sanctos', 'tuorum', 'tuae', 'tuam', 'tuis', 'tuum', 'tuo', 'virginum', 'virgines', 'abbatis', 'episcopi', 'praedicatorum',
           'ordinis', 'ordinem', 'ordine', 'israel', 'iesus', 'redemptoris', 'salvatoris', 'paschalis', 'religionis', 'fidei'}


def prayer_body(t):
    """the prayer itself (after Orémus) of an Oratio / Commemoratio block"""
    p = plain(t)
    m = re.search(r'Or[eé]mus\.\s*(.*)$', p, re.S)
    body = m.group(1) if m else p
    body = re.split(r'℟\.\s*Amen', body)[0]
    return re.sub(r'\s+', ' ', body).strip()


def check(rite, root, frm, to, known, cal, vp, args):
    C = json.load(open(os.path.join(root, 'common.json'), encoding='utf-8'))
    shard_cache = {}
    def shard(k):
        n = k[:2]
        if n not in shard_cache:
            f = os.path.join(root, 'psalter', n + '.json')
            shard_cache[n] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
        return shard_cache[n].get(k)
    allnames = {}
    for md, ts in cal.items():
        for t in ts:
            for n in names_of(t): allnames.setdefault(n, t)
    H = collections.defaultdict(list)      # kind -> [(day, hour, detail)]
    unk = collections.Counter(); unk_ex = collections.defaultdict(list)
    nwords = 0; ndays = 0; seen_blocks = {}
    files = sorted(glob.glob(os.path.join(root, '20??', '??-??.json')))
    for f in files:
        ds = f[-15:-5].replace('/', '-').replace('\\', '-')
        if (frm and ds < frm) or (to and ds > to): continue
        ndays += 1
        d = json.load(open(f, encoding='utf-8'))
        title = (d.get('t') or [''])[0]
        md = ds[5:]
        for h in HOURS:
            rows = d['h'].get(h)
            if not rows: H['empty'].append((ds, h, 'no rows')); continue
            hw = hu = 0; lnums = []
            for r in rows:
                rid = r[0] if isinstance(r, list) else r
                raw = (d.get('b') or {}).get(rid) or C.get(rid)
                if raw is None: H['missing'].append((ds, h, 'block %s not found' % rid)); continue
                for m in re.finditer(r'^§(\S+)$', raw, re.M):
                    if not shard(m.group(1)): H['shard'].append((ds, h, 'psalm shard %s missing' % m.group(1)))
                for ln in raw.split('\n'):
                    rest = re.sub(r'</?[rchnk]>', '', ln)
                    if '<' in rest or '>' in rest or [t for t in 'rchnk' if ln.count('<%s>' % t) != ln.count('</%s>' % t)]:
                        H['markup'].append((ds, h, '[%s] %s' % (head, ln[:100])))
                ml = re.match(r'<h>Lectio ([ivx]+)</h>', raw)
                if ml:
                    if ml.group(1) in lnums: H['duplesson'].append((ds, h, 'Lectio %s twice' % ml.group(1)))
                    lnums.append(ml.group(1))
                hm = re.match(r'<h>([^<]{2,40})</h>', raw); head = hm.group(1) if hm else (rid[:10] if isinstance(rid, str) else '?')
                p = plain(raw)
                pl = re.sub(r'^§\S+$', ' ', p, flags=re.M)
                # placeholders
                for m in re.finditer(r'[^\n]{0,60}(in pr(?:æ|ae)paratione|in preparation)[^\n]{0,10}', pl):
                    s = m.group(0)
                    kind = ('prayer' if 'Oratio' in s else 'lesson' if re.search(r'Lectio|Lectiones|Tres Lectiones', s)
                            else 'proper' if 'Proprio' in s or 'proprium' in s else 'martyrology' if 'Martyrolog' in s else 'other')
                    H['prep_' + kind].append((ds, h, s.strip()[:90]))
                # a saint's name left as N. (S. P. N. = Sancti Patris Nostri; 'N. N.' rubrics in the Ordinary are allowed)
                for m in re.finditer(r'.{0,30}\bN\.(?!\s*N\.).{0,20}', pl):
                    s = m.group(0)
                    if re.search(r'P\.\s*N\.|N\. N\.|N\.\s*$|Ord\.\s*N\.|D\.\s*N\.\s*J\.', s): continue   # 'D. N. J. C.' = Domini Nostri Jesu Christi (1909 p. xx, the movable feasts)   # 'Ord. N.' = Ordinis Nostri (1909 Calendarium p. xxix, 5 Sept.)
                    H['N'].append((ds, h, s.replace('\n', ' ')))
                # stray OCR characters inside Latin text
                for m in re.finditer(r'\S*[\^•£\$\|\\\[\]{}@#=~_]\S*|\b\w*\d\w*[A-Za-z]\w*\b|\b[A-Za-z]+\d+\b', pl):
                    s = m.group(0)
                    if re.match(r'^\d+:\d+[a-z]?$|^[IVXLC]+\.?$|^\d+\*?$|^Ps\d', s): continue
                    H['stray'].append((ds, h, '[%s] %s' % (head, s)))
                # prayers
                if re.match(r'<h>(Oratio|Commemoratio)', raw):
                    body = prayer_body(raw); nb = norm(body)
                    nconcl = len(re.findall(r'\b(Per D[óo]minum|Per e[úu]m?dem|Qui vivis|Qui tecum|Qui vivit)\b', body))
                    if (re.search(r'\bLectio [ivx]|Ad Matutinum|Invitatorium|Ad Laudes|Hymnus|Super Psalmos|\bpag\.|\bDIE [XVI]|Psalmus \d', body)
                            or nconcl > 1 or len(body) > 900):
                        H['runon'].append((ds, h, body[:120]))
                    if rite == '1909' and h == 'Laudes' and raw.startswith('<h>Oratio') and re.match(r'(S|B|SS|BB)\. ', title) \
                            and not re.search(r'pr(æ|ae)paratione', body):
                        own = set(names_of(title)); inb = names_in(body)
                        if own and not own & inb and nb[:80] not in vp:
                            others = sorted({allnames[n] for n in inb if n in allnames})
                            if others: H['wrongprayer'].append((ds, h, '%s | names %s | %s' % (title, '; '.join(others)[:60], body[:90])))
                            else: H['noname'].append((ds, h, '%s | %s' % (title, body[:90])))
                # unknown words (psalm shards are the Vulgate/DO text and are not counted)
                for w in WORD.findall(pl):
                    if len(w) < 3: continue
                    hw += 1
                    if base(w) not in known and not (w[:1].isupper() and base(w)[:4] in NAMESTEMS):   # a saint's name in any case
                        hu += 1; unk[w] += 1
                        if len(unk_ex[w]) < 3: unk_ex[w].append('%s %s' % (ds, h))
            nwords += hw
            if hw and hu / hw > 0.04: H['hours4'].append((ds, h, '%d/%d unknown (%.0f%%)' % (hu, hw, 100.0 * hu / hw)))
    return ndays, nwords, H, unk, unk_ex


NAMESTEMS = set()
ERR = ['empty', 'missing', 'shard', 'markup', 'stray', 'N', 'runon', 'wrongprayer', 'duplesson']
WARN = ['prep_lesson', 'prep_prayer', 'prep_proper', 'prep_martyrology', 'prep_other', 'noname', 'hours4']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rite', default='all'); ap.add_argument('--from', dest='frm'); ap.add_argument('--to')
    ap.add_argument('--top', type=int, default=25); ap.add_argument('--json'); ap.add_argument('--list')
    a = ap.parse_args()
    known = load_known(); cal = load_calendar(); vp = verified_prayers()
    global NAMESTEMS
    NAMESTEMS = {n for ts in cal.values() for t in ts for n in names_of(t)}
    rites = ['1909', '1954'] if a.rite == 'all' else [a.rite]
    report = {}; bad = False
    for rite in rites:
        nd, nw, H, unk, ex = check(rite, RITES[rite], a.frm, a.to, known, cal, vp, a)
        print('== Office %s: %d days, %d words checked' % (rite, nd, nw))
        for k in ERR + WARN:
            v = H.get(k, [])
            days = len({x[0] for x in v})
            tag = 'ERROR' if k in ERR and v else ('warn ' if v else 'ok   ')
            print('  %s %-16s %5d hits on %4d days%s' % (tag, k, len(v), days, ('   e.g. %s %s: %s' % v[0]) if v else ''))
            if k in ERR and v: bad = True
        print('  unknown words: %d types, %d tokens (%.2f%% of words)' % (len(unk), sum(unk.values()), 100.0 * sum(unk.values()) / max(nw, 1)))
        for w, c in unk.most_common(a.top): print('    %5d %-22s %s' % (c, w, ', '.join(ex[w])))
        if a.list:
            print('  --- %s ---' % a.list)
            if a.list == 'unknown':
                for w, c in unk.most_common(): print('    %5d %-22s %s' % (c, w, ', '.join(ex[w])))
            for x in H.get(a.list, []): print('    %s %s: %s' % x)
        report[rite] = {'days': nd, 'words': nw, 'hits': {k: v for k, v in H.items()},
                        'unknown': [(w, c, ex[w]) for w, c in unk.most_common()]}
    if a.json: json.dump(report, open(a.json, 'w'), ensure_ascii=False, indent=0)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
