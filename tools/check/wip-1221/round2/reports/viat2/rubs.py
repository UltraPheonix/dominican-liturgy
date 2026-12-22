import sys,re
sys.path.insert(0,'/tmp/wt-viat2/tools/rites'); import viaticum,commendation
M={'viaticum':viaticum,'commendation':commendation}[sys.argv[1]]; ed=sys.argv[2]; i=int(sys.argv[3]) if len(sys.argv)>3 else 0
one=lambda s:re.sub(r'\{([^{}]*)\}',lambda m:m.group(1).split('|')[i] if '|' in m.group(1) else 'N.',s)
for p in M.RITE['editions'][ed]['parts']:
    print('#',p['id'],p['en'])
    for l in p['lines']:
        if l['k']=='R': print('-',re.search(r'pp?\. [\d*-]+',l['src']).group(0),l.get('if',''),l.get('fold','')[:30]); print('  LA',one(l['la'])); print('  EN',one(l['en'])); print('  SH',one(l['sh']))
        if l.get('note'): print('  NOTE',l['k'],l['la'][:25],'::',l['note'])
        if l.get('fix'): print('  FIX',l['fix'])
