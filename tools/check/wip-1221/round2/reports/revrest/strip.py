import sys; sys.path[:0]=['/tmp/qc/out/revlat']
from pg import pic; import json
from PIL import Image,ImageDraw
M=json.load(open('/tmp/m25/meta.json')); I=[]
for d in ('01-15','01-16','02-06','05-12','05-19','06-18','08-11','09-04','10-02','10-21','10-25'):
    p,s,y=M[d][:3]; X=(.155,.495) if s==0 else (.51,.86); I.append((d,pic('25',p,(X[0],(y-65)/2496,X[1],(y+5)/2496),520)))
S=Image.new('L',(1060,60*6+10),255); D=ImageDraw.Draw(S)
for k,(d,i) in enumerate(I): S.paste(i,((k%2)*530,(k//2)*60+10)); D.text(((k%2)*530,(k//2)*60),d,fill=0)
S.save('pic/heads.png')
