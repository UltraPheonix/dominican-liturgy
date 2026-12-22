"""state of the cells after la_additions, la_additions_en, la_restore (in memory, on /tmp/wt-a): pickled {(office,date,hour):[[la,en]...]}"""
import io,sys,contextlib,pickle
src=open('/tmp/qc/out/revlat/check_restore.py').read().replace('sys.exit(bad>0)','0')
sys.argv=['x']
# pristine copy
g={}
exec(compile(src,'cr','exec'),g)
pickle.dump({k:v for k,v in g['T'].items()},open('/tmp/qc/out/revrest/post.pkl','wb'))
