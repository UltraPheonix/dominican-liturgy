import sys; sys.path.insert(0,'/tmp/qc/abl'); from run import *; import subprocess
"""wh4.py SCALE OUT id 'text' ...: places of the pieces of c.pkl enlarged"""
A={os.path.basename(f)[:-5]:(pz,r) for f,pz,r,o,d in pickle.load(open('/tmp/qc/abl/c.pkl','rb'))}
def where(i,txt):
    (a,z),r=A[i]; b=r['b']; p=b.index(txt); T=[t for t in r['T'] if t[0]=='n']; k=[(q,n) for q in range(a,z+1) for n in range(len(page(1,q)))]
    j=next(r['R'][n] for n,t in enumerate(T) if t[2]>=p and r['R'][n] is not None); d=r['D'][j]; x=int(d[1]); return '%d:%d:%d:%d'%(*k[d[0]],max(0,x-150),x+350)
a=sys.argv[3:]; L=[where(a[i],a[i+1]) for i in range(0,len(a),2)]; print(L); subprocess.run(['python3','/tmp/qc/abl/z.py',sys.argv[2],sys.argv[1]]+L,check=True)
