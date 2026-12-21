exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
import json
d=datetime.date(2027,5,2); FX=G['feast_day'](d); E=G['EX9'](d,FX)
print(json.dumps(E.get('laud'),ensure_ascii=False)[:600])
E2=G['eye_common9']('doct',True); print('common bened:', E2['laud'].get('bened'))
