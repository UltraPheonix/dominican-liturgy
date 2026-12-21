import sys,re
sys.argv=['q']
src=open('/tmp/qc/t/q.py').read().split("a=sys.argv[1:]")[0]
exec(src)
def pt(n): return ' '.join(re.sub(r'-\n','',x.get('text') or '').replace('\n',' ') for x in pg('1924',n))
