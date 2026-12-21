import json,re,sys,subprocess,al,os
from PIL import Image,ImageDraw
def crop(p,pat,label,wy=.045):
    J=json.load(open('%s/p%04d.json'%(al.VIS,p)))
    Wv=max(j['box'][0]+j['box'][2] for j in J);Hv=max(j['box'][1]+j['box'][3] for j in J)
    hit=[j for j in J if re.search(pat,j['text'],re.I)]
    if not hit: return None
    j=hit[0]; x,y,w,h=j['box']
    fn='/tmp/qc/out/lat54/w/_p%d.png'%p
    if not os.path.exists(fn): subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(p),fn],capture_output=True)
    im=Image.open(fn).convert('RGB'); W,H=im.size
    cx=(x+w/2)/Wv; cy=(y+h/2)/Hv
    x0=max(0,cx-.33); x1=min(1,cx+.33); y0=max(0,cy-wy-.01); y1=min(1,cy+wy)
    c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
    d=ImageDraw.Draw(c); d.rectangle((0,0,len(label)*7+6,14),fill=(255,255,0)); d.text((3,2),label,fill=(0,0,0))
    return c
if __name__=='__main__':
    out=sys.argv[1]; specs=sys.argv[2:]
    cs=[]
    for s in specs:
        p,pat=s.split('::'); c=crop(int(p),pat,s[:40]); 
        if c is None: print('nohit',s); continue
        cs.append(c)
    w=max(c.size[0] for c in cs); h=sum(c.size[1] for c in cs)
    o=Image.new('RGB',(w,h),'white'); y=0
    for c in cs: o.paste(c,(0,y)); y+=c.size[1]
    o.save(out)
