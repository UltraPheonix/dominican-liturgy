import sys,json; sys.path.insert(0,'/tmp/omr36')
import prod62
from multiprocessing import Pool
R=json.load(open('/tmp/r3/prod.json')); d=json.load(open('/tmp/qc/miss.json'))
J=[(k,d[k]) for k,v in R.items() if not v['good'] and v['best'] and k in d]
if __name__=='__main__':
    with Pool(4) as P: N=dict(P.map(prod62.job,J,chunksize=8))
    json.dump(N,open('/tmp/r3/prod_fix.json','w'),ensure_ascii=False)
    import collections
    print(len(J), collections.Counter((v['good'], 'initial moved' in (v['best'] or {}).get('warn',[])) for v in N.values()))
