exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
with contextlib.redirect_stdout(io.StringIO()): G["effective_calendar"]()
d=datetime.date(2027,5,13); e=G['ent9'](d); print(e.get('_homdom'), e['mat']['lessons']['1'][:50], e['mat'].get('lesson_heads'))
print("fd9", bool(G["feast_day"](datetime.date(2027,5,9))), G["key9"](datetime.date(2027,5,13)))
sun=datetime.date(2027,5,9); print('ECAL', [(c.get('title'),c.get('rank'),c.get('_vot')) for c in G['ECAL'].get(sun,[])], 'pent46 in VT9', 'pent46' in G['VT9'])
import inspect
src=inspect.getsource(G['ent9']) if False else ''
