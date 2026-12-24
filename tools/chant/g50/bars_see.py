"""see.py OUT file:regex ... : the place of the page where the text of the file matches regex (first note inside the match)"""
import sys; sys.path.insert(0,'/tmp/qc/mb'); from mb import *; import unicodedata
M=pagemap(); P=json.load(open('/tmp/qc/fl/g50_pages.json')); P.update(json.load(open('/tmp/qc/fl/g50_pages2.json'))); I=[]; C={}
for a in sys.argv[2:]:
    f,rx=a.split(':',1); f='gabc/%s.gabc'%f; s=open(W+f,encoding='utf-8').read(); nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',s.partition('%%')[2]),re.I))
    if f not in C: C[f]=run(W+f,tuple(P[f]),M,3 if nn<420 else 4+nn//160)
    r=C[f]; b=r['b']; T=[t for t in r['T'] if t[0]=='n']
    for m in list(re.finditer(rx,b))[:3]:
        k=next((i for i,t in enumerate(T) if t[2]>=m.start()+m[0].find('(') and r['R'][i] is not None),None)
        if k is None: print(f,'none'); continue
        d=r['D'][r['R'][k]]; st,x=d[0],d[1]; im=r['S'][st][2]['img'][70:345,:]; u=int(max(0,min(im.shape[1]-420,x-150))); c=cv2.cvtColor(im[:,u:u+420],cv2.COLOR_GRAY2BGR)
        t=np.full((30,420,3),255,np.uint8); cv2.putText(t,f[5:-5]+' '+''.join(ch for ch in unicodedata.normalize('NFD',b[max(0,m.start()-8):m.start()+32].replace('\n',' ')) if ord(ch)<128),(4,20),0,.5,(0,0,200),1); I.append(cv2.copyMakeBorder(np.vstack([t,c]),1,1,1,1,cv2.BORDER_CONSTANT,value=(0,160,200)))
N=4; I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)])); print(len(I))
