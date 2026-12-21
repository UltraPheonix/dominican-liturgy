exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
for ds in sys.argv[2:]:
    d=datetime.date.fromisoformat(ds)
    cal=G['ECAL'].get(d,[]); print(ds, [(c['title'],c['rank']) for c in cal], 'season', G['season'](d), 'hard', G['hard_proper'](d))
    for c in cal[:1]:
        t=c['title']; import re
        print('  fc', G['feast_common'](d,t), 'common_of', G['common_of'](re.sub(r'\s*\(translatum\)','',t)), 'inMOVT', re.sub(r'\s*\(translatum\)','',t) in G['MOVT9'], 'celeb', G['celeb9'](d,c,G['RV'].get(c['rank'] or '',0)))
    print('  FX', bool(G['feast_day'](d)))
