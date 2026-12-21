exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
d=datetime.date(2027,5,9); print('fd', bool(G['feast_day'](d)), [(c['title'],c['rank']) for c in G['ECAL'].get(d,[])])
