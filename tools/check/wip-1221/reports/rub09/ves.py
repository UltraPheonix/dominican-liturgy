import json,sys
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
for a in sys.argv[1:]:
    d,h=a.split('/');h={'V':'Vespera','L':'Laudes'}[h];x=A[d][h]
    print('=====',d,h,A[d]['t'][:80]);print('  ps',x['ps'],[ (q[0][:60] if q else None) for q in x['psant'][:1]]);print('  cap',(x.get('cap') or '')[:80]);print('  hym',(x.get('hym') or '')[:50]);print('  cant',[c[:80] for c in (x.get('canant') or [])[:1]]);print('  or',[p[:80] for p in (x.get('prayer') or [])[:2]])
    for m in x['mem']: print('   ·',m['h'],'|',[s[:110] for s in m['ant'][:1]],'|',[s[:50] for s in m['v'][:1]],'|',[s[:70] for s in m['pr'][:1]])
    if x['prep']: print('  PRÆP',x['prep'])
