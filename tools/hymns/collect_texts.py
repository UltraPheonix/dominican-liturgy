"""The texts of the Office hymns, every stanza, for setting the whole hymn to its melody (tools/hymns/build_full.py).
Sources, in order of preference: the Office on this site (data/office, the Dominican breviary texts); Divinum Officium
(MIT licence): its Ordo Praedicatorum files (TemporaOP, SanctiOP, CommuneOP), then its monastic texts (the hymns before
the revision of 1632, as the Dominican books keep them), then the rest. -> tools/hymns/texts.json {key: [source, [stanza lines...]]}"""
import json, glob, re, os, unicodedata
DO = '/home/claude/divinumofficium/divinum-officium/web/www/horas/Latin'
def key(s):
    s = re.sub(r'<[^>]+>', '', s).lower()
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')
    w = re.findall(r'[a-z]+', s)
    return ' '.join(w[:4])
out = {}
def put(k, src, st, prio):
    # every text is kept (two hymns may share a first line: Christe Redemptor omnium); best first
    if not k or len(st) < 2: return
    k = key(' '.join(st[0]))
    lst = out.setdefault(k, [])
    if any(x[1] == st for x in lst): return
    lst.append([src, st, prio]); lst.sort(key=lambda x: x[2])
# 1. the Office on this site
def scan(o, src):
    if isinstance(o, str):
        for m in re.finditer(r'<h>Hymnus</h>\n(.*?)(?=\n<h>[A-Z][a-z]|\Z)', o, re.S):
            t = m.group(1).strip()
            sts = [s for s in re.split(r'\n\s*\n', t) if s.strip()]
            sts = [[re.sub(r'<[^>]+>', '', l).strip() for l in s.split('\n') if l.strip() and not re.match(r'^Amen\.?$', l.strip())] for s in sts]
            sts = [s for s in sts if s]
            if sts: put(key(sts[0][0]), src, sts, 0)
    elif isinstance(o, dict):
        for v in o.values(): scan(v, src)
    elif isinstance(o, list):
        for v in o: scan(v, src)
for f in sorted(glob.glob('data/office/*.json') + glob.glob('data/office/*/*.json') + glob.glob('data/office1909/*.json') + glob.glob('data/office1909/*/*.json')):
    try: scan(json.load(open(f, encoding='utf-8')), 'the Office on this site (Dominican breviary)')
    except Exception: pass
# 2. Divinum Officium
def do_file(f, prio, src):
    txt = open(f, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'^\[(Hymnus[^\]]*)\]\n(.*?)(?=^\[|\Z)', txt, re.S | re.M):
        body = m.group(2).strip()
        if body.startswith('@') or not body: continue
        lines = [l for l in body.split('\n')]
        sts, cur = [], []
        for l in lines:
            l = l.strip()
            if l == '_' or not l:
                if cur: sts.append(cur); cur = []
                continue
            l = re.sub(r'^\{:[^}]*:\}', '', l).strip()          # {:H-Asolisortus:} labels
            l = re.sub(r'^\*\s+(?=[A-ZÀ-ÝÆŒa-z])', '', l)           # * marks the doxology's first line (bowed)
            l = re.sub(r'\s+Amen\.?$', '', l)
            if re.match(r'^(Amen\.?|\*.*|\(.*\)|\{.*\}|!.*|\$.*|&.*|/:.*:/)$', l): continue
            l = re.sub(r'^v\.\s*', '', l).replace('‡', '').strip()
            # odd accents of some files (fünditur, pèrsonat, coronâvit)
            l = l.translate(str.maketrans('üèâôêîû', 'uéáóéíú'))
            cur.append(l)
        if cur: sts.append(cur)
        if sts and len(sts) >= 2: put(key(sts[0][0]), src + ' ' + os.path.relpath(f, DO) + ' [' + m.group(1) + ']', sts, prio - (0.5 if 'HymnusM' in m.group(1) else 0))
for f in glob.glob(DO + '/*OP/*.txt'): do_file(f, 1, 'Divinum Officium (Ordo Praedicatorum)')
for f in glob.glob(DO + '/*M/*.txt'): do_file(f, 2, 'Divinum Officium (monastic)')
for f in glob.glob(DO + '/Commune/*.txt') + glob.glob(DO + '/Sancti/*.txt') + glob.glob(DO + '/Tempora/*.txt') + glob.glob(DO + '/Psalterium/Special/*.txt'):
    # the older text (HymnusM) before the 1632 one
    do_file(f, 3, 'Divinum Officium')
json.dump(out, open('tools/hymns/texts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out), 'hymn texts')
