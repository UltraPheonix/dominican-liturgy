exec(open('/tmp/qc/out/exorc/cmp1.py').read().split("for b,A in")[0])
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return []
t='\n'.join(x['text'] for n in (23,24,25) for x in lj('/home/claude/rites/vision/vision_formularium_pages/p%04d.json'%n))
t=norm(t); print(t[t.index('MURES')-60:t.index('MURES')+330]); i=t.index('Sacerdos utitur'); cmp(mine('mures'),t[i:],'form')
