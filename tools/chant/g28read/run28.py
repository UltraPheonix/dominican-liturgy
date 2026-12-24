import sys,glob,os,re,json,pickle; sys.path.insert(0,'/tmp/qc/fl'); from al28 import *
def pg(f):
    h=open(f,encoding='utf-8').read().split('\n%%')[0]; m=re.search(r'^book:.*?, pp?\. ?(\d+)(\*?)',h,re.M|re.S)
    if 'Supplementum S.R.C.' in h: return None
    return (int(m[1]),m[2]) if m else None
def one(f):
    k=pg(f)
    if not k: return f,None,None
    try: r=run(f,k,M28(),4 if 'credo' in f or 'gloria' in f or 'requiem-gr' in f else 3); return f,k,r
    except Exception as e: return f,k,repr(e)
if __name__=='__main__':
    from multiprocessing import Pool
    L=sorted(glob.glob('/tmp/wt-push2/gabc/op-g28*.gabc'))
    with Pool(3) as p: A=p.map(one,L,chunksize=4)
    pickle.dump(A,open('/tmp/qc/g28/run28.pkl','wb'))
    for f,k,r in A: print(os.path.basename(f)[7:-5],k,r if not isinstance(r,dict) else '%.3f %d'%(r['q'],len(r['G'])))
