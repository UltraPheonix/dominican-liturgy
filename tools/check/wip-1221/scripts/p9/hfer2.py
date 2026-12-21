exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
import datetime,traceback
d=datetime.date(2027,8,29); s,wk,n,prop=G['season'](d)
try: G['fer_les9'](d,s,0)
except Exception: traceback.print_exc()
