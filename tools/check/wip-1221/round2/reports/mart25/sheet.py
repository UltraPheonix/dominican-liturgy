import pickle,json,sys,subprocess,unicodedata,re
def K(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae')
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',''.join(c for c in s if not unicodedata.combining(c)).replace('j','i'))
B=pickle.load(open('B.pkl','rb')); e=json.load(open('/tmp/qc/out/chant/errors.json'))['letter_mismatches']; T={x['score']:x['text'] for x in e}
def box(k,b,n):
    t=K(T[k]); s,idx=B[({'a':'antiphonarium_1933','m':'matutinum_1936'}[b],n)]
    # best window of positions
    gr=[t[i:i+5] for i in range(len(t)-4)]; pos=sorted(m.start() for g in set(gr) for m in re.finditer(g,s)); best=(0,0,0)
    L=len(t)*1.35
    for i,p in enumerate(pos):
        j=i
        while j<len(pos) and pos[j]<p+L: j+=1
        if j-i>best[0]: best=(j-i,p,pos[j-1])
    ln=[bx for a,z,bx,tx in idx if z>best[1] and a<=best[2]]
    ln=[x for x in ln if x[2]>40]
    return min(x[1] for x in ln),max(x[1]+x[3] for x in ln),min(x[0] for x in ln),max(x[0]+x[2] for x in ln)
out=sys.argv[1]; sp=[]
for a in sys.argv[2:]:
    k,b,n=a.split(','); y0,y1,x0,x1=box(k,b,int(n)); 
    if b=='a': sp.append('%s:%s:%d:%d'%(b,n,max(0,y0-92),y1+16))
    else:
        c=(0,1100) if x0<1050 else (1100,2200); sp.append('%s:%s:%d:%d:%d:%d'%(b,n,max(0,y0-92),y1+16,*c))
print(sp); subprocess.run(['python3','crop.py',out]+sp)
