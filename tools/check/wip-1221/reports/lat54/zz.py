import json,re,al,sys,os,subprocess
from PIL import Image
def zoom(p,pat,out,up=2,dy0=.02,dy1=.035):
    J=json.load(open('%s/p%04d.json'%(al.VIS,p)))
    Wv=max(j['box'][0]+j['box'][2] for j in J);Hv=max(j['box'][1]+j['box'][3] for j in J)
    hit=[j for j in J if re.search(pat,j['text'])]
    if not hit: print('nohit',p,pat); return False
    x,y,w,h=hit[0]['box']; cy=(y+h/2)/Hv; left=(x+w/2)<Wv*0.5 
    fn='_p%d.png'%p
    if not os.path.exists(fn): subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(p),fn],capture_output=True)
    im=Image.open(fn).convert('RGB'); W,H=im.size
    x0,x1=(0,.56) if left else (.44,1)
    c=im.crop((int(x0*W),int((cy-dy0)*H),int(x1*W),int((cy+dy1)*H)))
    c=c.resize((c.size[0]*up,c.size[1]*up),Image.LANCZOS); c.save(out); print(p,hit[0]['text']); return True
if __name__=='__main__':
    zoom(int(sys.argv[1]),sys.argv[2],sys.argv[3])
