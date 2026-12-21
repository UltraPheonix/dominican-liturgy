"""unk.py TITLE...: words of machine entries never seen in the eye-read files (fix/*.json except s_machine09) or the 1954 data"""
import json,re,glob,sys,unicodedata,collections
V=collections.Counter()
for f in glob.glob('/tmp/wt-push2/tools/b09/fix/*.json')+glob.glob('/tmp/wt-push2/data/office1909/common.json')+glob.glob('/tmp/wt-push2/data/office/common.json'):
    if 's_machine09' in f: continue
    try: V.update(re.findall(r'[^\W\d_]+',open(f).read()))
    except Exception: pass
M=json.load(open('/tmp/wt-push2/tools/b09/fix/s_machine09.json'))
for t in sys.argv[1:]:
    S=json.dumps(M[t],ensure_ascii=False); W=collections.Counter(re.findall(r'[^\W\d_]+',S))
    un=[w for w in W if w not in V and w.lower() not in V and w.capitalize() not in V]
    print(t,len(un)); print('  ',' '.join(sorted(un)))
