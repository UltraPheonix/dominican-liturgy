import sys,os; sys.path.insert(0,'/tmp/qc/out/viat/test/tools/rites')
import importlib,re
R=importlib.import_module(sys.argv[1]).RITE; ed=sys.argv[2]; full='full' in sys.argv; i=0
for a in sys.argv: 
    if a.startswith('f='): i=int(a[2:])
O=dict(a.split('=') for a in sys.argv[3:] if '=' in a and not a.startswith('f='))
def t(s):
    s=re.sub(r'\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]',lambda m:m.group(3) if O.get(m.group(1)) in m.group(2).split(',') else '',s)
    return re.sub(r'\{([^{}]*)\}',lambda m:m.group(1) if '|' not in m.group(1) else m.group(1).split('|')[i],s)
for p in R['editions'][ed]['parts']:
    print('=====',p['id'],p['en']); last=None
    for l in p['lines']:
        if l.get('if') and not all(O.get(q.split('=')[0]) in q.split('=')[1].split(',') for q in l['if'].split('&')): continue
        if l.get('x') and (l['x']=='full')!=full: continue
        if l.get('fold')!=last:
            last=l.get('fold'); print('   [fold: %s]'%(t(last) if last else 'end'))
        if l.get('ve') and l.get('v') and 'psalm' not in sys.argv: continue
        if l['k']=='R':
            if full: print('   R',t(l['la']),'||',t(l['en']))
            elif l['sh']: print('   *',t(l['sh']), '  (n: %s)'%l['note'][:60] if l.get('note') else '')
        else: print('  ',l['k'],t(l['la']),'||' if 'en' in sys.argv else '',t(l['en']) if 'en' in sys.argv else '')
