import re
o=[]
for l in open('/tmp/qc/out/exorc/grep_raw.txt',encoding='utf-8',errors='replace'):
    try: f,n,t=l.split(':',2)
    except ValueError: continue
    if re.search(r'caeremoniale\.html|breviary-rubrics|^\./rubrics\.html|^\./bible|caer/text|omr/office|rubrics/text|rubrics_data|ritus_def|audit/scripts|tools/audit/|/handoff/scratch',f): continue
    m=re.search(r'left out|leaves? out|leaving out|omitted|omits?\b|not shown|not printed here|is not given|not included|skip|abridged|shortened|softened|in brief|we drop|dropped',t,re.I)
    if not m: continue
    a=max(0,m.start()-130); o.append('%s:%s: %s'%(f[2:],n,t[a:m.end()+130].strip()))
print(len(o)); open('/tmp/qc/out/exorc/grep_f.txt','w').write('\n'.join(o))
