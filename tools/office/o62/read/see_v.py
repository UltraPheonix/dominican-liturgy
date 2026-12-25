import json,sys,re
B='/tmp/w62/draft/'; C=json.load(open(B+'common.json')); n=int(sys.argv[3]) if len(sys.argv)>3 else 70
for d in sys.argv[1].split(','):
    D=json.load(open(B+d[:4]+'/'+d[5:]+'.json')); g=lambda k:D['b'].get(k) or C.get(k) or ''
    print('##',d,D['t'],D['tv'])
    for h in D['h']:
        if len(sys.argv)>2 and sys.argv[2] not in ('*',) and h[:1] not in sys.argv[2]: continue
        print(' -',h)
        for r in D['h'][h]:
            a=[re.sub('<[^>]*>','',x) for x in g(r[0]).split('\n') if x.strip() and not re.search('Iube, domne|^<r>℟.</r> Amen|Benedictio\.',x)]; print('    ',' | '.join(x[:n] for x in a[:9]))
