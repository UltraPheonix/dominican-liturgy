import json,glob,re,collections,sys
R=sys.argv[1] if len(sys.argv)>1 else '/tmp/wt-f54'
C=json.load(open(R+'/data/office/common.json'))
S=collections.OrderedDict(); P=collections.OrderedDict()
for f in sorted(glob.glob(R+'/data/office/20??/*.json')):
    x=f[-15:-5].replace('/','-'); d=json.load(open(f)); g=lambda t:(d.get('b') or {}).get(t) or C.get(t) or ''
    for r in d['h'].get('Laudes',[]):
        a=g(r[0])
        if 'Dan. 3, 57' in a or 'non dicitur Glória' in a:
            b=a[a.find('<r>Dan'):] if '<r>Dan' in a else a
            S.setdefault((re.sub(r'<r>Ant.*','ANT',b),g(r[1])[-260:] if 0 else '',),[]).append(x)
    for r in d['h'].get('Prima',[]):
        a=g(r[0])
        if a.startswith('<h>Lectio</h>'):
            k=re.sub(r'(<r>Secúndum[^\n]*\n)[^\n]*',r'\1GOSPEL',a); k=re.sub(r'<r>Secúndum[^<]*</r>','SEC',k); P.setdefault(k,[]).append(x)
print('LAUDS'); 
for k,v in S.items(): print(len(v),v[:3],v[-1]); print('   ',k[0].replace('\n','\n    '))
print('PRETIOSA')
for k,v in P.items(): print(len(v),v[:6],v[-1]); print('   ',k.replace('\n','\n    ')[:1700])
