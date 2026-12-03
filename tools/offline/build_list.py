"""The list of every file the site needs, for "Download the whole site" (js/ui.js OPOffline): the pages, scripts,
styles, data, chants, readings, fonts and pictures, with their total size. usage: python3 tools/offline/build_list.py"""
import os, json
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(R)
out, size = [], 0
def add(p):
    global size
    out.append(p.replace(os.sep, '/')); size += os.path.getsize(p)
for f in sorted(os.listdir('.')):
    if os.path.isfile(f) and f.endswith(('.html', '.css', '.webmanifest', '.svg', '.png')): add(f)
for d in ['js', 'data', 'gabc', 'bible', 'fonts', 'art']:
    for root, dirs, files in os.walk(d):
        dirs.sort()
        for f in sorted(files):
            if f.startswith('.') or f.endswith(('.py', '.md', '.txt')): continue
            add(os.path.join(root, f))
out = [p for p in out if p != 'data/offline.json']
json.dump({'files': out, 'bytes': size}, open('data/offline.json', 'w'), separators=(',', ':'))
print(len(out), 'files', round(size / 1e6, 1), 'MB')
