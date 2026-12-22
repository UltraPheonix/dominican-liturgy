import json,sys
d=json.load(open('/tmp/qc/out/revlat/la_restore.json'))
of=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else 'full'
r=[(i,x) for i,x in enumerate(d) if x['office']==of]
for i,x in r[a:b]:
    if mode=='rank' and not x['verdict'].startswith('rank'): continue
    if mode=='rest' and x['verdict'].startswith('rank'): continue
    print('#%d'%i,x['dates'],x['hour'],x['page'],'|',x['verdict'],'|',(x['note'] or ''),'| stands:',x.get('stands',''),'| misprint:',x.get('misprint',''))
    print('  LA old:',x['old']); print('  LA new:',x['new'])
    print('  EN old:',x['en_old']); print('  EN new:',x['en_new'], '| en:' if x['en'] else '',x['en'] or '')
