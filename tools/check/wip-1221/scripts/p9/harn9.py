import sys,os,io,contextlib,datetime,re
sys.path.insert(0,'/tmp/wt-push2/tools/b09')
os.environ['B9_FROM']=sys.argv[1]; os.environ['B9_TO']=sys.argv[2]; os.environ['B9_OUT']='/tmp/p9/harn_out'
src=open('/tmp/wt-push2/tools/b09/build.py').read()
g={'__file__':'/tmp/wt-push2/tools/b09/build.py','__name__':'harn'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src,'build.py','exec'),g)
    g['effective_calendar']()
G=g
for ds in sys.argv[3:]:
    d=datetime.date.fromisoformat(ds); cal=G['ECAL'].get(d,[])
    print(ds,[(c['title'],c['rank'],bool(c.get('_oct'))) for c in cal])
    for c in cal[:2]:
        if c.get('_oct'): O=c['_oct']; print('  oct',{k:str(v)[:60] for k,v in O.items()}, 'fc', G['feast_common'](O['bd'],O['base']))
        else: print('  fc', G['feast_common'](d,c['title']))
    print('  FX', bool(G['feast_day'](d)))
