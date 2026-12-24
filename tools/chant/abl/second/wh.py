"""wh.py SCALE OUT id 'text' ... : the place of the file on the page, enlarged"""
import sys; sys.path.insert(0,'/tmp/qc/abl'); from run import *; import subprocess
A={os.path.basename(f)[7:-5]:(r,o) for f,r,o in pickle.load(open('/tmp/qc/abl/a.pkl','rb'))}
def where(i,txt):
    r=A[i][0]; b=r['b']; p=b.index(txt); T=[t for t in r['T'] if t[0]=='n']; f=[x for x in PG if x.endswith(i+'.gabc')][0]; a,z=PG[f]; k=[]
    for q in range(a,z+1): k+=[(q,n) for n in range(len(page(1,q)))]
    j=next(r['R'][n] for n,t in enumerate(T) if t[2]>=p and r['R'][n] is not None); d=r['D'][j]; x=int(d[1]); return '%d:%d:%d:%d'%(*k[d[0]],max(0,x-250),x+250)
a=sys.argv[3:]; L=[where(a[i],a[i+1]) for i in range(0,len(a),2)]; print(L); subprocess.run(['python3','/tmp/qc/abl/z.py',sys.argv[2],sys.argv[1]]+L,check=True)
