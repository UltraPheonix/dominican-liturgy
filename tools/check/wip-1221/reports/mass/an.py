import json,collections,datetime
for cal in ('60','39'):
    R=json.load(open('m%s.json'%cal))['res']
    print('=== cal',cal,len(R))
    c=collections.Counter()
    for x in R:
        if x.get('err'): print('ERR',x['date'],x['err'])
        if x.get('lack'): c['lack']+=1; print('LACK',x['date'],x['lack'])
        if x.get('missing'): print('MISSING alt',x['date'],x['missing'])
        if x.get('rerr'): print('RERR',x['date'],x['rerr'])
        if not x.get('key'): continue
        p=x['parts']
        if not p['in']: print('no introit',x['date'],x['key'])
        if not p['of']: print('no offertory',x['date'],x['key'])
        if not p['co']: print('no communion',x['date'],x['key'])
        if x.get('pref') is None and x['key']!='Quad6f': c['pref none']+=1
        rd=x['reads']
        if len(rd)<2 and not x['key'].startswith('Quad6'): print('reads<2',x['date'],x['key'],rd)
        for r in rd:
            if r[2]<20 or r[3]<20: print('read empty',x['date'],x['key'],r[:4])
    print(c)
