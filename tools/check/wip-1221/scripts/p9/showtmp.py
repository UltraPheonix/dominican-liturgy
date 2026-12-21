import json,sys,re
T,ds,hr=sys.argv[1],sys.argv[2],sys.argv[3]
C=json.load(open(T+'/common.json')); D=json.load(open('%s/%s/%s.json'%(T,ds[:4],ds[5:])))
print(D['t'])
for r in D['h'][hr]:
    t=D.get('b',{}).get(r[0]) or C.get(r[0],'')
    for l in t.split('\n'):
        if l.startswith('⟦c') or not l.strip(): continue
        print('  ',re.sub(r'\s+',' ',l)[:int(sys.argv[4]) if len(sys.argv)>4 else 110])
