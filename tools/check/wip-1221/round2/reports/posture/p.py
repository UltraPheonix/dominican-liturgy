import re,sys,glob
P={}
for f in sorted(glob.glob('/tmp/wt-posture/tools/caer/text/*.txt')):
    k=None;pg=None
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n'); m=re.match(r'^\[([^|\]]+) \| ([^\]]+)\]',l)
        if m: k=m.group(1).strip(); pg=m.group(2); P[k]=[pg,f.split('/')[-1]]; continue
        if k and l.strip() and not l.startswith('#'): P[k].append(l)
def lat(k): return '[%s | p. %s] %s'%(k,P[k][0],P[k][2] if len(P[k])>2 else '')
if __name__=='__main__':
    for a in sys.argv[1:]:
        if '-' in a:
            x,y=a.split('-'); 
            for k in P:
                m=re.match(r'^(\d+)',k)
                if m and int(x)<=int(m.group(1))<=int(y): print(lat(k)); print()
        else: print(lat(a)); print()
