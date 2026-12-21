# all short responsories of the little Hours in a build/live: distinct forms with days
import json,glob,re,sys,collections
b={'live':'/tmp/wt-f09/data/office1909','head':'/tmp/wt-qc/data/office1909'}.get(sys.argv[1],'/tmp/f09/'+sys.argv[1])
C=json.load(open(b+'/common.json')); O=collections.defaultdict(list)
for f in sorted(glob.glob(b+'/20*/*.json')):
    D=json.load(open(f)); d=f[-15:-5].replace('/','-')
    for h in ('Tertia','Sexta','Nona'):
        for r in D['h'].get(h,[]):
            t=D.get('b',{}).get(r[0]) or C.get(r[0],'')
            m=re.search(r'<r>℟\.br\.</r>[^\n]*(?:\n[^\n]+)*',t)
            if m: O[m.group(0)].append(d+h[0])
for k,v in sorted(O.items(), key=lambda x:-len(x[1])): print(len(v),v[:3],'\n   ',k.replace('\n','\n    '))
