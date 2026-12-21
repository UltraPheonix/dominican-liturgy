import sys; sys.path.insert(0,'/tmp/qc/out/options')
from sim import *
import json
def show(rite,date,hour,flags,pat):
    base=RITES[rite]; sh=load_shards(base); common=json.load(open(W+base+'common.json'))
    day=json.load(open(W+base+date[:4]+'/'+date[5:]+'.json'))
    for i,r in enumerate(day['h'][hour]):
        lines=expand((day['b'].get(r[0]) if r[0] in day['b'] else common.get(r[0],'')),sh,[])
        for j,l in enumerate(lines):
            if re.search(pat,l): print(i,j,l[:140]); 
if __name__=='__main__':
    a=sys.argv; show(a[1],a[2],a[3],None,a[4])
