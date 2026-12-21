import json,re
o=open('/tmp/qc/out/part54c/book.txt','w')
for n in range(1,2193):
    p='/home/claude/b1924/breviarium_1924/p%04d.json'%n
    try: s=open(p).read()
    except Exception: continue
    try: L=json.loads(s,strict=False)
    except Exception: L=[dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
    o.write('@@@ %d\n'%n)
    for x in L: o.write('[%s] %s\n'%((x.get('category') or '?')[:4],x.get('text') or ''))
