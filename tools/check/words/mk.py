"""mk.py RITE OUTPREFIX N: the crops for every doubtful word"""
import pickle,re,json,sys,collections
R=sys.argv[1]; A=pickle.load(open('/tmp/qc/tri/ask_%s.pkl'%R,'rb')); BK={'1909':['1909.1','1909.2','1909.1','1909.2'],'1954':['1924','1924']}[R]
NAME=re.compile(r'Ora pro nobis|pro nobis be|Conféssor Dómini|^O sanct|Sancte |sidus|cóntulit sanct|^℣|amícus|In solemnitáte sanct|honóre beátæ|^. [a-zúó]')
J=[]
for a,x,ctx,o,n,ans,s in A:
    if NAME.search(ctx) or a=='alleluia': continue
    if any(z[3]==a for z in ans): continue
    if not ans: J.append(['%s? %s'%(len(J),x),None,0,ctx,str(o)]); continue
    z=max(ans,key=lambda z:z[0]); w=z[2].split(); J.append(['%d %s'%(len(J),x),BK[z[4]],z[1],z[2],'%s | %s | %s'%(o,ctx,' // '.join(q[2] for q in ans[:3]))])
json.dump(J,open('/tmp/qc/tri/items_%s.json'%R,'w'),ensure_ascii=False); print(len(J),sum(1 for j in J if j[1] is None))
