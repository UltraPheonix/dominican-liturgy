"""ov.py OUT0 ids...: every staff of the pieces with the file's notes and syllables written over it"""
import sys; sys.path.insert(0,'/tmp/qc/abl'); from run import *; import unicodedata
A={os.path.basename(f)[:-5]:(f,r) for f,pz,r,o,d in pickle.load(open("/tmp/qc/abl/c.pkl","rb"))}; PG.update({f:pz for f,pz,r,o,d in pickle.load(open("/tmp/qc/abl/c.pkl","rb"))})
I=[]
for i in sys.argv[2:]:
    f,r=A[i]; a,z=PG[f]; S=[(p,n,s) for p in range(a,z+1) for n,s in enumerate(page(1,p))]; b=r['b']; T=[t for t in r['T'] if t[0]=='n']
    im={}
    def get(n):
        if n not in im: im[n]=cv2.cvtColor(S[n][2]['img'],cv2.COLOR_GRAY2BGR); cv2.putText(im[n],'%s p.%d:%d'%(i,S[n][0],S[n][1]),(5,120),cv2.FONT_HERSHEY_SIMPLEX,.6,(0,0,220),2)
        return im[n]
    pos=[None if x is None else (r['D'][x][0],r['D'][x][1]) for x in r['R']]
    for k,t in enumerate(T):
        if pos[k]: c=get(pos[k][0]); cv2.putText(c,chr(97+t[1])+(b[t[2]+1] if b[t[2]+1] in '~' else ''),(int(pos[k][1])-7,76 if k%2 else 94),cv2.FONT_HERSHEY_SIMPLEX,.6,(200,60,0),2)
    # signs and bars: after the note before them
    for t in r['T']:
        if t[0] in 'sb':
            q=[k for k,u in enumerate(T) if u[2]<t[2] and pos[k]] if t[0]=='b' else [k for k,u in enumerate(T) if u[2]>t[3] and pos[k]]
            if not q: continue
            k=q[-1] if t[0]=='b' else q[0]; c=get(pos[k][0]); w={'::':'||','`':'|`',',':'|,',';':'|;',':':'|:'}.get(t[1],t[1]) if t[0]=='b' else chr(97+t[1])+t[2]
            cv2.putText(c,w,(int(pos[k][1])+(22 if t[0]=='b' else -38),122),cv2.FONT_HERSHEY_SIMPLEX,.8,(0,130,0),2)
    # syllables
    for m in re.finditer(r'([^()]*)\(([^()]*)\)',b):
        ks=[k for k,u in enumerate(T) if m.start(2)<=u[2]<m.end(2) and pos[k]]
        w=re.sub(r'<[^>]*>','',m[1]).strip(); w=''.join(ch for ch in unicodedata.normalize('NFD',w.replace('æ','ae').replace('ǽ','ae').replace('œ','oe')) if ord(ch)<128)
        if ks and w: c=get(pos[ks[0]][0]); cv2.putText(c,w,(int(pos[ks[0]][1])-10,340),cv2.FONT_HERSHEY_SIMPLEX,.62,(0,0,230),2)
    for n in sorted(im): I.append(im[n][62:345,200:1900])
w=max(c.shape[1] for c in I); I=[np.hstack([c,np.full((c.shape[0],w-c.shape[1],3),255,np.uint8)]) for c in I]; N=9
print(len(I))
for s in range(0,len(I),N): cv2.imwrite('%s%d.png'%(sys.argv[1],s//N),cv2.resize(np.vstack(I[s:s+N]),None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA))
