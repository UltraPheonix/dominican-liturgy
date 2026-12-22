from flags import *
F16=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
CW=390;RH=88
def crop(n,x,y,half=185,up=32,dn=34): return page(n).crop((int(x-half),int(y-up),int(x+half),int(y+dn)))
def cell(f,idx):
    c=Image.new('L',(CW,RH),255); d=ImageDraw.Draw(c)
    lab='%d %s %s'%(idx,f['k'][:5],f['a'][:26] or '+'+(f.get('d') or '')[:26]); l2='  '.join('%s:%s'%(q,f[q][:18]) for q in 'dv' if f.get(q))
    d.text((2,0),(lab+'  ['+l2+']')[:58],fill=0,font=F16); w=f['w']
    if w:
        word,m,m2=w; 
        if m2 is not None:
            a=page(m[1]).crop((int(m[8]-195),int(m[4]-32),int(m[8]+8),int(m[4]+34))); b=page(m2[1]).crop((int(m2[7]-8),int(m2[4]-32),int(m2[7]+170),int(m2[4]+34))); c.paste(a,(0,20)); c.paste(b,(208,20)); d.line((205,20,205,86),fill=0)
        else: c.paste(crop(m[1],(m[5]+m[6])/2+f['off']*70,m[4]),(4,20))
    d.rectangle((0,0,CW-1,RH-1),outline=160); return c
def make(fl,prefix,cols=4,rows=17,start=0):
    out=[]
    for q in range(0,len(fl),cols*rows):
        part=fl[q:q+cols*rows]; R=(len(part)+cols-1)//cols; o=Image.new('L',(CW*cols,RH*R),255)
        for z,f in enumerate(part): o.paste(cell(f,start+q+z),((z%cols)*CW,(z//cols)*RH))
        fn='%s_%d.png'%(prefix,q//(cols*rows)); o.save(fn); out.append(fn)
    return out
if __name__=='__main__':
    P=load(); D=dots(P); ks=[k for k in ALLK if k in D]
