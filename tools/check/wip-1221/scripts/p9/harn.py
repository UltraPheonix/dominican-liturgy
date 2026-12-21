import sys,os,io,contextlib,datetime
sys.path.insert(0,'/tmp/wt-push2/tools/b09')
os.environ['B9_FROM']=sys.argv[1]; os.environ['B9_TO']=sys.argv[1]; os.environ['B9_OUT']='/tmp/p9/harn_out'; os.makedirs('/tmp/p9/harn_out',exist_ok=True)
src=open('/tmp/wt-push2/tools/b09/build.py').read()
cut=src.rfind('\nif __name__')
g={'__file__':'/tmp/wt-push2/tools/b09/build.py','__name__':'harn'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src,'build.py','exec'),g)
G=g
with contextlib.redirect_stdout(io.StringIO()):
    G['effective_calendar']()
d=datetime.date(2027,5,2)
print([ (c['title'],c['rank']) for c in G['ECAL'].get(d,[])])
FX=G['feast_day'](d); print(FX['fe']['title'], {k:str(v)[:80] for k,v in FX.items() if k!='F'})
print('cn', (FX.get('F') or {}).get('_cn'), 'MCOM9' , list(G['MCOM9'].keys())[:20])
