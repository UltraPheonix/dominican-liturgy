import sys,re
sys.path.insert(0,sys.argv[1]); import commendation as c
one=lambda s:re.sub(r'\{([^{}]*)\}',lambda m:m.group(1).split('|')[0] if '|' in m.group(1) else 'N.',s)
for p in c.RITE['editions'][sys.argv[2]]['parts']:
    for l in p['lines']:
        if l['k'] in 'PFT' and not l.get('ve') and len(l['la'])>90 and not l['la'].startswith(('Pater','Ave','Credo','Líbera')): print('##',p['id'],l['src'][19:32]); print(one(l['la'])); print('>',one(l['en']))
