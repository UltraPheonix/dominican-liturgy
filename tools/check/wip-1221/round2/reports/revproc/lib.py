"""One reader for all: items(page, ed) = [(lines of the staff, [(x, note letter or '|', (bottom, top) of a stroke in staff positions, 1 = bottom line .. 7 = top line)])], kept in tmp/it*.json."""
import sys,os,json,re,numpy as np
os.environ['BH']='1'
sys.path.insert(0,'/tmp/qc/out/revproc'); sys.path.insert(0,'/tmp/qc/out/proc2'); sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
import heads as H
from pgcache import page
from m39app import staves
from scipy import ndimage as ndi
T='/tmp/qc/out/revproc/tmp/'
def thin(g,L,bars):
    s=(L[3]-L[0])/3; y0=int(L[0]-10); B=g[y0:int(L[3]+10)]<190; out=[]
    m=sum((g[int(y)-4:int(y)+5]<128).any(0).astype(int) for y in L)>=3; kk=np.where(np.convolve(m,np.ones(60),'same')>45)[0]
    for gap in (0,1,2):
        a0=int(L[gap]-y0+7); a1=int(L[gap+1]-y0-6); fr=ndi.maximum_filter1d(B[a0:a1].astype(np.uint8),3,axis=1).mean(0)
        lb,n=ndi.label(fr>.72)
        for sl in ndi.find_objects(lb):
            x0,x1=sl[0].start,sl[0].stop
            if x1-x0>s*.35: continue
            x=(x0+x1)/2; xi=int(x)
            if any(abs(x-b)<s*.5 for b in bars) or not(kk[0]+50<x<kk[-1]-28): continue
            up=B[max(0,a0-int(s*.75)):max(0,a0-12),max(0,xi-4):xi+5]; dn=B[a1+12:a1+int(s*.75),max(0,xi-4):xi+5]
            if (up.size and up.any(1).mean()>.3) or (dn.size and dn.any(1).mean()>.3): continue
            W=B[max(0,a0-8):a1+8,max(0,xi-int(s*.7)):xi+int(s*.7)]
            if W[:,:int(s*.7)-7].mean()>.27 or W[:,int(s*.7)+7:].mean()>.27: continue
            out.append((x,(5-2*gap,7-2*gap)))
    return out
def items(pp,ed='13'):
    f=T+'it%s_%03d.json'%(ed,pp)
    if os.path.exists(f): return json.load(open(f))
    g=page(pp,ed); out=[]
    for L in staves(g):
        hs,s=H.heads(g.astype(float),L); r=[]
        nx=[x for x,p,w,v in hs if not isinstance(p,str)]; x0=nx[0] if nx else 0
        m=sum((g[int(y)-4:int(y)+5]<128).any(0).astype(int) for y in L)>=3; kk=np.where(np.convolve(m,np.ones(60),'same')>45)[0]; xe=kk[-1]
        for x,p,w,v in hs:
            if x<=x0+s*.7: continue
            if isinstance(p,str):
                q=re.match(r'\[(-?[\d.]+)-(-?[\d.]+)\]',p)
                if q is None: continue
                a,z=float(q[1]),float(q[2])
                if x>xe-28 and z-a<5: continue
                if a<-.8 or z>8.4: continue
                r.append((float(x),'|',(a,z)))
            else: r.append((float(x),chr(100+p),None))
        bs=[x for x,l,e in r if l=='|']
        r+=[(float(x),'|',e) for x,e in thin(g,L,bs)]
        r.sort(key=lambda t:(round(t[0]/(s*.3)),t[1])); out.append(([float(y) for y in L],r))
    json.dump(out,open(f,'w')); return json.load(open(f))
def kind(e,twin=False):
    a,z=e; n=z-a
    if n>4.7: return ':'
    if n>3.4: return ';'
    if n>2.45: return {0:';2',1:';1',2:';4',3:';3',4:';6',5:';5'}.get(int(round(a)),';?')
    return {0:';2',1:';2',2:';1',3:';4',4:';3',5:';6',6:';5'}.get(int(round(a)),';?')
if __name__=='__main__':
    ed='13'; av=sys.argv[1:]
    if av[0]=='-30': ed='30'; av=av[1:]
    for a in av:
        for p in range(int(a.split('-')[0]),int(a.split('-')[-1])+1): print(p,len(items(p,ed)),end='; ',flush=True)
    print()
