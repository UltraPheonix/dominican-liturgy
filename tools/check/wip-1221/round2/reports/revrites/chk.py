import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/t/tools/rites')
import build,viaticum,commendation,burial
for r in(viaticum,commendation,burial): print(r.RITE['id'],build.check(r.RITE))
