"""the .in files (written by hand) -> tools/hw39/<day>_59.src: "@12-17 fold" lines take the verses or texts that data/holyweek.js already holds (numbers of d59f.js)"""
import subprocess,re,sys
D=sys.argv[1]
o=subprocess.run(['node','/tmp/qc/hw/d59f.js',D],capture_output=True,text=True).stdout.split('\n'); L={}
for l in o:
    m=re.match(r'(\d+) (.*)$',l)
    if m: L[int(m[1])]=m[2]
def j(s): return s.replace('Subiécit','Subjécit').replace('eiúsdem','ejúsdem')
def item(n,k):
    x=L[n]
    m=re.match(r'[A-Z]? ?(.*?) == (.*)$',x); assert m,(n,x)
    la,en=j(m[1]),m[2]; la=re.sub(r'^\d+\. ','',la); 
    return la,en
out=[]
for l in open('/tmp/qc/hw/src59/%s.in'%D,encoding='utf-8').read().split('\n'):
    m=re.match(r'@(\d+)(?:-(\d+))?( ps)?\s*$',l)
    if not m: out.append(l); continue
    a=int(m[1]); b=int(m[2] or a); v=0
    for n in range(a,b+1):
        if n not in L or not re.match(r'[A-Z] ',L[n]) or L[n].startswith(('R ','G ')): continue
        la,en=item(n,m[3]); v+=1
        if not m[3]:      # the prayers and antiphons speak to God as the Missal's English does (You); the psalms are the Douay's
            for a,b in ((' to thee',' to You'),('Thou art','You are'),('praises thee','praises You'),('meet thee','meet You'),('before thee','before You'),(' thy ',' Your '),('blessed is he who','blessed is He who'),('Blessed is he who','Blessed is He who')): en=en.replace(a,b)
        out+=['T: '+la,' = '+en]
open('/tmp/wt-push2/tools/hw39/%s_59.src'%D,'w',encoding='utf-8').write('\n'.join(out))
