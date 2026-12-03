"""Speed (3 Dec 2026): the Mass page and the booklets load the readings of the 1933 Missal (data/readings33.js, 2 MB) in
shards, only those the day needs (js/app.js r33Shard / ensureData). data/readings33.js stays whole for the tools.
usage: python3 tools/speed/shard_readings.py  -> data/r33/<shard>.js"""
import json, re, os, collections
def shard(k):
    m = re.match(r'^S(\d\d)', k)
    if m: return 's' + m.group(1)
    if k.startswith('C'): return 'c'
    if re.match(r'^(Adv|Nat|Dec|Jan|Epi)', k): return 'adv'
    if re.match(r'^(7a|6a|5a|Quad[1-5]|Quadp)', k): return 'lent'
    if k.startswith('Quad6'): return 'hw'
    if re.match(r'^(Pasc|Asc|Litaniis)', k): return 'pasc'
    if re.match(r'^(Pent|Emb|CorpusChristi|SCJ|ChristusRex|Dedicatio)', k): return 'pent'
    return 'x'
s = open('data/readings33.js', encoding='utf-8').read()
D = json.loads(s[s.index('{'):s.rindex('}') + 1])
groups = collections.defaultdict(dict)
for k, v in D.items(): groups[shard(k)][k] = v
os.makedirs('data/r33', exist_ok=True)
for f in os.listdir('data/r33'):
    if f.endswith('.js'): os.remove(os.path.join('data/r33', f))
for g, d in sorted(groups.items()):
    open('data/r33/%s.js' % g, 'w', encoding='utf-8').write(
        '/* readings of the 1933 Missal, shard "%s" (tools/speed/shard_readings.py) */\nObject.assign(window.READINGS33 || (window.READINGS33 = {}), ' % g
        + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ');\n')
    print(g, len(d), os.path.getsize('data/r33/%s.js' % g) // 1024, 'K')
