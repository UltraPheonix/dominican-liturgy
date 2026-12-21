# sh.py BASE DATE HOUR [grep]   latin (and english with EN) of an Hour of a build
import json,sys,re
b,ds,h=sys.argv[1:4]; en='EN' in sys.argv
b={'live':'/tmp/wt-f09/data/office1909','head':'/tmp/wt-qc/data/office1909'}.get(b,'/tmp/f09/'+b)
C=json.load(open(b+'/common.json')); D=json.load(open(b+'/%s/%s.json'%(ds[:4],ds[5:])))
print('T',D['t'])
for i,r in enumerate(D['h'][h]):
    for k,x in enumerate(r):
        if k and not en: continue
        t=D.get('b',{}).get(x) or C.get(x,'?')
        print('[%d%s] '%(i,'e' if k else '')+'\n    '.join(l[:int(sys.argv[5]) if len(sys.argv)>5 and sys.argv[5].isdigit() else 150] for l in t.split('\n')))
