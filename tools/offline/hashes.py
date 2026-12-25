"""The fingerprint of every file the site serves, for smaller updates (sw.js, speed-qol B, 4 Dec 2026): data/hashes.json
gives each file's SHA-1 (its first 12 hex digits), and the version of sw.js it was written for. When a new version of the
site is installed, a file already kept on the phone whose bytes have the same fingerprint is the same file, so it is taken
over with no download; only the files that changed are fetched again. sw.js trusts the list only when its "version" is its
own VERSION, so this must run after sw.js has its new number, in the very tree that is pushed (tools/push_files.sh).
usage: python3 tools/offline/hashes.py"""
import os, re, json, hashlib
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(R)
version = re.search(r"var VERSION = '([^']+)';", open('sw.js', encoding='utf-8').read()).group(1)
files = {}
def add(p):
    with open(p, 'rb') as f: files[p.replace(os.sep, '/')] = hashlib.sha1(f.read()).hexdigest()[:12]
# every file a page may ask for; not the sources of the small copies in min/ (tools/speed/min.js), which no page loads, nor the packs
for f in sorted(os.listdir('.')):
    if os.path.isfile(f) and f.endswith(('.html', '.webmanifest', '.svg', '.png')): add(f)
for d in ['min', 'js', 'data', 'gabc', 'bible', 'fonts', 'art']:
    for root, dirs, names in os.walk(d):
        dirs.sort()
        for f in sorted(names):
            if f.startswith('.') or f.endswith(('.py', '.md')) or root == 'data/pk' or (root == 'js' and os.path.exists('min/' + f)): continue
            add(os.path.join(root, f))
files.pop('data/hashes.json', None); files.pop('data/offline.json', None)
json.dump({'version': version, 'files': files}, open('data/hashes.json', 'w'), separators=(',', ':'))
print(len(files), 'files for', version)
