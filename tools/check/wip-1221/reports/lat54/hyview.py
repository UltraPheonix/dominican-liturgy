import json,sys,os,subprocess,al
from PIL import Image,ImageDraw
items=json.load(open('hy_items.json'))
sel=[int(x) for x in sys.argv[2:]]
cs=[]
for i in sel:
    it=items[i]; p=it['p']
    J=json.load(open('%s/p%04d.json'%(al.VIS,p)))
    Wv=max(j['box'][0]+j['box'][2] for j in J);Hv=max(j['box'][1]+j['box'][3] for j in J)
    x,y,w,h=it['box']; cy=(y+h/2)/Hv; left=(x+w/2)<Wv*.5
    fn='_p%d.png'%p
    if not os.path.exists(fn): subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(p),fn],capture_output=True)
    im=Image.open(fn).convert('RGB'); W,H=im.size
    x0,x1=(0,.56) if left else (.44,1)
    c=im.crop((int(x0*W),int((cy-.062)*H),int(x1*W),int((cy+.018)*H))); c=c.resize((int(c.size[0]*1.6),int(c.size[1]*1.6)),Image.LANCZOS)
    d=ImageDraw.Draw(c); lab='#%d %s %s'%(i,it['book'],it['site']); d.rectangle((0,0,len(lab)*7+6,14),fill=(255,255,0)); d.text((3,2),lab,fill=(0,0,0)); cs.append(c)
w=max(c.size[0] for c in cs);h=sum(c.size[1] for c in cs)
o=Image.new('RGB',(w,h),'white');y=0
for c in cs: o.paste(c,(0,y)); y+=c.size[1]+0
o.save(sys.argv[1])
