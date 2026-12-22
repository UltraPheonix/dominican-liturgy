import sys,subprocess
from PIL import Image
out=sys.argv[1]; h=int(sys.argv[2]); L=[]
for a in sys.argv[3:]:
    p=a.split(':'); n=p[0]; box=p[1].split(',') if len(p)>1 else ['0','0.05','1','0.97']
    f='/tmp/qc/out/rev54b/img/c%s.png'%n; subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',n,f]+box,stdout=subprocess.DEVNULL); i=Image.open(f).convert('L'); L.append(i.resize((int(i.width*h/i.height),h)))
m=Image.new('L',(sum(i.width for i in L),h),255);x=0
for i in L: m.paste(i,(x,0));x+=i.width
m.save('/tmp/qc/out/rev54b/img/'+out);print(m.size)
