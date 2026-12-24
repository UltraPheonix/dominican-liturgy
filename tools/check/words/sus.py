import pickle,sys,collections,difflib,re
R=sys.argv[1]; A=pickle.load(open('/tmp/qc/tri/ask_%s.pkl'%R,'rb')); S=[];O=[];N=[]
NAME=re.compile(r'Ora pro nobis|Conféssor Dómini|^O sanct|Sancte |sidus|cóntulit sanct|^℣')
for a,x,ctx,o,n,ans,s in A:
    if NAME.search(ctx): continue
    if not ans: N.append((a,x,ctx,o,n)); continue
    c=collections.Counter(z[3] for z in ans); w,m=c.most_common(1)[0]
    if a in c: O.append(1); continue
    if m>=2 or len(ans)==1: S.append((a,x,ctx,o,n,w,m,ans))
    else: N.append((a,x,ctx,o,n,[z[2] for z in ans]))
print('supported after all',len(O),'another word in the readings',len(S),'each reads otherwise / nowhere',len(N))
if len(sys.argv)>2:
    X=S if sys.argv[2]=='S' else N
    for z in X[int(sys.argv[3]):int(sys.argv[4])]:
        if sys.argv[2]=='S': print(z[3][0],z[3][1][:4],z[4],'|',z[2],'| OURS',z[1],'| BOOK',z[5],'x%d'%z[6],'p.',z[7][0][1],'|',' // '.join(q[2] for q in z[7][:3]))
        else: print(z[3][0],z[3][1][:4],z[4],'|',z[2],'| OURS',z[1],'|',z[5][:3] if len(z)>5 else '')
