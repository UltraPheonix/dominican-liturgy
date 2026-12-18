# days built and finished apart (B9_OUT=TMP tools/b09/build.py; F9_BASE=TMP tools/b09/finish09.py) put into the live 1909 files: each
# day's Hours replace the day's, their pieces written into the day itself.   python3 tools/b09/merge09.py TMP DATE ...
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
T = sys.argv[1]; C = json.load(open(T + '/common.json', encoding='utf-8'))
for ds in sys.argv[2:]:
    y, md = ds[:4], ds[5:]; S = json.load(open('%s/%s/%s.json' % (T, y, md), encoding='utf-8')); f = '%s/data/office1909/%s/%s.json' % (R, y, md)
    D = json.load(open(f, encoding='utf-8')); B = {}
    for h, rows in S['h'].items():
        for r in rows:
            for k in r:
                if k: B[k] = S.get('b', {}).get(k) or C[k]
    HS = os.environ.get('M9_HOURS')   # only these Hours (comma list), the others kept as they are
    if HS:
        HS = HS.split(','); keep = {h: r for h, r in D['h'].items() if h not in HS}
        for h, rows in keep.items():
            for r in rows:
                for k in r:
                    if k and k in D['b']: B[k] = D['b'][k]
        S['h'] = {h: (S['h'][h] if h in HS else D['h'][h]) for h in list(D['h'])}
    D['h'] = S['h']; D['t'] = S['t']; D['b'] = B
    if 'tv' in S: D['tv'] = S['tv']
    json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(ds, D['t'], sum(len(v) for v in D['h'].values()), 'rows')
