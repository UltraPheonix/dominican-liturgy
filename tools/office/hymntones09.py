#!/usr/bin/env python3
"""The tunes of the hymns of the Commons and of Our Lady in the 1909 Office, by the rank of the day, after the Antiphonary of 1862
(Jandel; the Order's antiphonary in 1909). Writes "ht" into the day files, as tools/office/hymntones54.js does for the 1954 Office:
{Hour: [score, mode, page, first letters of the hymn]}; js/office.js sets the page's own strophes under that tune.
  t. I p. *74  "Sequentes toni cantantur ad Vesperas et Matutinum unius Confes. pro qualitate diei": In Totis Dupl. t. 1; In Festis Dupl. t. 1;
               p. *75 In Festis Simpl. t. 8. One Virgin: the same two (pp. *94, *95), "Tonus in Festis simplicibus etc., habetur supra ... pag. *75";
               holy women p. *108 "Hymnus Hujus obtentu, ut supra".
  t. I p. *57  Several Martyrs: In Festis T. D. t. 7; p. *58 In Festis Dupl. et Simpl. t. 2; "Ad Matut. Hymnus Sanctorum, ut supra"; the Holy
               Innocents p. 468 "Hymnus ibid. incipiendo ad stropham Quæ vox".
  t. II p. *2  Our Lady: Ave maris stella t. 1; p. *5 Quem terra t. 1. "Tonus alter, in Sabbatis, et infra Oct. simplices, et (ad libit.) in minoribus
               solemnit. B. M. V. et infra Oct. solemnes ejusdem" (pp. *3, *5). S. Mary of the Snow has the other tone, as its Te lucis
               (Completorium of 1911, p. 137; Antiph. p. *3: "Te lucis, cum tono ut infra ad Matutinum pro qualitate diei").
  t. II pp. 337, 389, 411, 513, 543, 586, 623: the proper hymns of Matins printed without notes, "Hymnus cum tono ut supra": the first Vespers' tune.
An octave day of another rank keeps the melody tied to the words.      Usage: hymntones09.py [--list]"""
import json, glob, re, os, sys, unicodedata, collections
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'; BASE = W + 'data/office1909/'
C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C)
key = lambda t: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe')) if not unicodedata.combining(c)).replace('j', 'i'))
RANK = {'Totum Duplex': 'TD', 'Totum duplex': 'TD', 'Duplex': 'D', 'Simplex': 'S', 'Tres Lectiones': 'S'}
SAPPH = {'TD': ('J1-807-1', '1', 'Ant. 1862, t. I p. *74'), 'D': ('J1-807-2', '1', 'Ant. 1862, t. I p. *74'), 'S': ('J1-808-1', '8', 'Ant. 1862, t. I p. *75')}
ASCL = {'TD': ('J1-790-1', '7', 'Ant. 1862, t. I p. *57'), 'D': ('J1-791-1', '2', 'Ant. 1862, t. I p. *58'), 'S': ('J1-791-1', '2', 'Ant. 1862, t. I p. *58')}
SUPRA = {'agnetisortum': ('6678!k.0.79', '5', 337), 'atraenoctis': ('5548!k.0.76', '7', 389), 'antradeserti': ('6764!k.0.87', '2', 411), 'christifidelis': ('5363!k.0.78', '1', 513),
         'limanaregum': ('4943!k.0.84', '8', 543), 'inmonteolivis': ('7032!k.0.79', '6', 586), 'nocturnacaeli': ('5168!k.0.76', '6', 623)}      # the scores of Agnetis almae, Ut Antonini, Ut queant laxis, In hoc Hyacinthi, Telluris omnes, Caelestis aulae, Dum Ludovici
PIA = {'TD': ('J1-847-5', '4', 'Ant. 1862, t. I p. *114: in Totis Duplicibus'), 'D': ('J1-776-0', '7', 'Ant. 1862, t. I pp. *114, *43: in Duplicibus'), 'S': ('J1-776-2', '8', 'Ant. 1862, t. I pp. *114, *43: in Simplicibus')}
def tune(k, h, name, rank):
    if k.startswith('piamater'): return PIA.get(RANK.get(rank))
    if k.startswith('olivaebinae'): return ('5016!k.0.113', '1', 'Ant. 1862, t. II p. 426: a strophe of Aurea luce, sung to its tune')
    if h == 'Matutinum':
        for x, t in SUPRA.items():
            if k.startswith(x): return (t[0], t[1], 'Ant. 1862, t. II p. %d: cum tono ut supra' % t[2])
    r = RANK.get(rank)
    # the Seven Founders: the same rule of t. I p. 75 (no tune of its metre of their own)
    if re.match('isteconfessor|virginisproles|huiusobtentu|sicpatresvitam', k): return SAPPH.get(r) if h in ('Vespera', 'Matutinum') else None
    if re.match('sanctorummeritis|quaevox', k): return ASCL.get(r) if h in ('Vespera', 'Matutinum') else None
    two = r == 'S' or re.search(r'(?i)Sabbato|ad Nives', name)
    # Our Lady of Lourdes: no tune of its own; "Si vero nullus sit tonus ejusdem metri, adhibetur tonus de Communi, pro qualitate Festorum" (t. I p. 75)
    if k.startswith('tedicimus') and not two: return ('J2-693-1', '1', 'Ant. 1862, t. I p. 75, t. II p. *5: tonus de Communi')
    if k.startswith('quemterra'): return ('J2-693-2', '2', 'Ant. 1862, t. II p. *5: tonus alter') if two else ('J2-693-1', '1', 'Ant. 1862, t. II p. *5')
    if k.startswith('avemarisstella'): return None if two else ('J2-690-1', '1', 'Ant. 1862, t. II p. *2')
n = collections.Counter(); ch = 0
for f in sorted(glob.glob(BASE + '202*/*.json')):
    raw = open(f, encoding='utf-8').read(); D = json.loads(raw); B = D.get('b') or {}; ht = {}
    for h in ('Matutinum', 'Laudes', 'Vespera'):
        name, _, rank = [x.strip() for x in ((D.get('tv') if h == 'Vespera' and D.get('tv') else D['t'])[0] + ' ~ ').partition(' ~ ')]; rank = rank.strip(' ~')
        for r in D['h'].get(h, []):
            L = (B.get(r[0]) or C.get(r[0]) or '').split('\n')
            for i, l in enumerate(L):
                if not re.match(r'^<[rh]>Hymnus</[rh]>', l.strip()): continue
                j = i + 1
                while j < len(L) and (not L[j].strip() or L[j].strip()[0] == '⟦' or re.match(r'^<n>.*</n>$', L[j].strip())): j += 1
                k = key(re.sub(r'<[rnk]>.*?</[rnk]>|<[^>]+>', '', L[j] if j < len(L) else '')); t = tune(k, h, name, rank)
                if t:
                    ht[h] = [t[0], t[1], t[2], k[:14]]; n[(k[:14], rank, t[0])] += 1
                    if '--list' in sys.argv: print(f[-15:-5], h[:3], k[:16], rank, t[0], t[2], '|', name[:60], sep='\t')
    old = D.get('ht'); 
    if ht != (old or {}):
        if ht: D['ht'] = ht
        else: D.pop('ht', None)
        ch += 1; open(f, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''))
print('hymntones09: hymns %d, days changed %d' % (sum(n.values()), ch)); [print('  ', v, *k) for k, v in sorted(n.items())]
