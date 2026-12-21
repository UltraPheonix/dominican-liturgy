"""asm.py: the Rubricae generales of the Breviarium S.O.P. 1924 (pdf 37-74) from the main page reading, as blocks with their pdf page"""
import json,re
B=[]
for n in range(37,75):
    try: X=json.loads(open('/home/claude/b1924/breviarium_1924/p%04d.json'%n).read(),strict=False)
    except Exception: print('unreadable', n); continue
    for x in X:
        if x['category'] in ('Page-header','Page-footer','Picture'): continue
        t=x.get('text','').strip()
        if not t: continue
        B.append({'pg':n,'cat':x['category'],'t':t,'bbox':x['bbox']})
# join a word broken over two blocks
out=[]
for b in B:
    t=re.sub(r'(\w)-\n(\w)',r'\1\2',b['t']); t=re.sub(r'\s*\n\s*',' ',t) if b['cat']!='Table' else b['t']
    if out and out[-1]['cat']=='Text' and b['cat']=='Text' and re.search(r'\w-$',out[-1]['t']) and t[:1].islower():
        out[-1]['t']=out[-1]['t'][:-1]+t; out[-1]['pg2']=b['pg']; continue
    if out and out[-1]['cat']=='Text' and b['cat']=='Text' and not re.match(r'^(\d+ —|[A-Z]\) |¶)',t) and not re.search(r'[.:!?]$',out[-1]['t']) and (t[:1].islower() or b['pg']!=out[-1].get('pg2',out[-1]['pg'])):
        out[-1]['t']=out[-1]['t']+' '+t; out[-1]['pg2']=b['pg']; continue
    out.append(dict(b,t=t))
json.dump(out,open('/tmp/p9/rub/blocks.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(out), collections.Counter(b['cat'] for b in out))
for b in out[:12]: print(b['pg'],b['cat'],b['t'][:120])
