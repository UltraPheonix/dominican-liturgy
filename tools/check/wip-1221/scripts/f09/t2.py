import sys,datetime; sys.path.insert(0,'/tmp/wt-f09/tools/b09')
import build as b
b.effective_calendar()
e=b.ent9(datetime.date(2026,12,30)); print(repr(e['mat']['hymn']))
print(b.hyplain9(e['mat']['hymn'])[:80]); print(b.hy9t(e['mat']['hymn'])[:200])
print(b._hyfmt(b.hyplain9(e['mat']['hymn']))[:200])
