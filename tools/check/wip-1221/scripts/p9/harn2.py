exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
import json
for ds in ('2027-05-02',):
    d=datetime.date.fromisoformat(ds); FX=G['feast_day'](d); E=G['EX9'](d,FX)
    print(ds, FX['cn'], 'tp',E.get('_tp'), 'laud', json.dumps(E.get('laud'),ensure_ascii=False)[:300])
    print('   ants5', str(G['ants5_9'](E))[:200])
