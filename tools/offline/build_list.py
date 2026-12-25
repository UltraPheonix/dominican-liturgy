#!/usr/bin/env python3
"""What "Use it offline" keeps on a phone (js/offline.js; Joseph, 25 Dec 2026: "Work on offline download more as well").

data/offline.json   {"v": the version of sw.js, "files": [[path, KB on the wire, SHA-1 (12 digits)], ...]}: every file the pages use.
data/pk/NN.json     the 6,300 small chant files (gabc/, data/chant/op/) in 64 packs {path: text}, so that a phone asks for 64 files and not
                    for 6,300; sw.js takes a chant out of its pack when there is no connection. A chant's pack is pack() of its path, the
                    same sum in sw.js.
tools/push_files.sh runs this at every push, after sw.js has its new number: the list can never again be older than the site (the one of
5 Dec 2026 lacked 3,000 files). usage: python3 tools/offline/build_list.py"""
import gzip, hashlib, json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); N = 64
version = re.search(r"var VERSION = '([^']+)';", open('sw.js', encoding='utf-8').read()).group(1)
def pack(p):
    h = 0
    for c in p: h = (h * 31 + ord(c)) & 0xffff
    return '%02d' % (h % N)
def walk(*dirs):
    for d in dirs:
        for root, sub, files in os.walk(d):
            sub.sort()
            for f in sorted(files): yield os.path.join(root, f).replace(os.sep, '/')
P = {'%02d' % i: {} for i in range(N)}
for f in walk('gabc', 'data/chant/op'):
    if f.endswith('.gabc'): P[pack(f)][f] = open(f, encoding='utf-8').read()
os.makedirs('data/pk', exist_ok=True)
for k, v in P.items():
    s = json.dumps(v, ensure_ascii=False, separators=(',', ':')); f = 'data/pk/%s.json' % k
    if not os.path.exists(f) or open(f, encoding='utf-8').read() != s: open(f, 'w', encoding='utf-8').write(s)
root = [f for f in sorted(os.listdir('.')) if os.path.isfile(f) and f.endswith(('.html', '.webmanifest', '.svg', '.png'))]
skip = re.compile(r'(^|/)\.|\.(py|md|gabc)$|LICENSE|^data/(offline|hashes)\.json$|^fonts/CrimsonText.*\.ttf$|^art/pd/thumb/.*\.jpg$')
small = {f[4:] for f in walk('min')}          # a script or style with a small copy: the copy alone (tools/speed/min.js)
files = [f for f in root + list(walk('min', 'js', 'data', 'bible', 'fonts', 'art')) if not skip.search(f) and not (f.startswith('js/') and f[3:] in small)]
out = []
for f in files:
    b = open(f, 'rb').read(); z = len(b) if re.search(r'\.(webp|jpg|png|woff2)$', f) else len(gzip.compress(b, 6, mtime=0))
    out.append([f, round(z / 1024, 1), hashlib.sha1(b).hexdigest()[:12]])
json.dump({'v': version, 'files': out}, open('data/offline.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('offline:', len(out), 'files, %.1f MB on the wire;' % (sum(x[1] for x in out) / 1024), sum(map(len, P.values())), 'chants in', N, 'packs')
