from cf50 import *; import random
T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages.json')); R=pickle.load(open('cf50.pkl','rb')); random.seed(int(sys.argv[2])); C=[(f,q) for f,v in R.items() for q in v['d']]; I=[]
for f,(i,a,b) in random.sample(C,int(sys.argv[3])):
    r,o,pic,bad,ex,st=full(f,M,P,T); g=o[i][0]; j=r['R'][g]
    if j is None: continue
    n,x=r['D'][j][:2]; im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR)
    s=[z for z in pic[n] if z[1]==o[i][2] and z[0]<x+4]
    y=230-20*(o[i][2]-3); cv2.circle(im,(int(x),y),20,(0,0,255),3)
    for z in s: cv2.rectangle(im,(int(z[0])-20,y-28),(int(z[0])+20,y+24),(0,150,0),2)
    im=im[60:300]; cv2.putText(im,'%s B no. %d: %s > %s'%(f[5:-5][-18:],i,a,b),(1100,18),cv2.FONT_HERSHEY_SIMPLEX,.6,(200,0,0),2); I.append(im[:, 80:1900])
J=np.vstack(I); cv2.imwrite(sys.argv[1],cv2.resize(J,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA)); print(len(I),J.shape)
