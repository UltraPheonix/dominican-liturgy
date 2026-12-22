import sys,re; from dump import rite
n,ed,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); seen=set(); out={}
for p in rite(n)['editions'][ed]['parts']:
    for l in p['lines']:
        if l.get('help') or l.get('la','-')=='-' or 'Processionarium' not in l['src']: continue
        m=re.search(r'pp?\. (\d+)(?:[-–](\d+))?',l['src']); x=int(m[1]); y=int(m[2] or x)
        if not(a<=x<=b): continue
        la=re.sub(r'\{([^|{}]*)\|([^|{}]*)\|[^|{}]*\|[^{}]*\}',lambda m:m[1] if m[1]==m[2] else '{%s|%s}'%(m[1],m[2]),l['la'])
        k=(x,y,la)
        if k in seen: continue
        seen.add(k); out.setdefault(x,[]).append('%s %s%s'%(l['k'],'' if x==y else '(%d-%d) '%(x,y),la)+('   ##'+l['fix'] if 'fix' in l else ''))
for x in sorted(out): print('--- p.',x); print('\n'.join(out[x]))
