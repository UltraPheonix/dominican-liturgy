import json,re,subprocess,difflib,sys
sys.argv=['x']; src_=open('/tmp/qc/out/rites/witness.py').read().split("n=0\nA=")[0]; exec(src_)
O='/tmp/qc/out/rites/img/'
def q(b,n):
    t=subprocess.run(['python3','/tmp/qc/t/q.py','page',b,str(n)],capture_output=True,text=True).stdout
    t=re.sub(r'\[(Text|Section-header|Page-header)\]',' ',t); t=re.sub(r'-\s*\n',' ' if 0 else '',t); return bare(re.sub(r'\b([A-Z]) ([A-Z]{3,})',r'\1\2',t))
def tess(n):
    t=''
    for s in 'LR':
        x=subprocess.run(['nice','tesseract',O+'fo_%02d%s.png'%(n,s),'-','-l','ita+eng','--psm','6'],capture_output=True,text=True).stdout
        t+=re.sub(r'[-‐]\s*\n','',x)+' '
    return bare(t)
C={}
def pages(s):
    m=re.match(r'(Breviarium 1909, vol\. 1|Breviarium 1924|Formularium 1913), pp?\. [\d*-]+ \(pdf (\d+)(?:-(\d+))?\)',s); T=[]
    for n in range(int(m.group(2)),int(m.group(3) or m.group(2))+1):
        k=(m.group(1),n)
        if k not in C: C[k]=q('1909.1',n) if '1909' in k[0] else q('1924',n) if '1924' in k[0] else tess(n)
        T+=C[k]
    return T
n=0
for r in ('penance','anointing'):
  A=json.load(open('/tmp/wt-rites/data/rites/%s.json'%r))
  for e,v in A['editions'].items():
    for p in v['parts']:
        for l in p['lines']+([dict(k='h',la=p['la'],src=p['src'])] if p.get('src') else []):
            if l['k']=='S' or l['src'].startswith('Proc'): continue
            w=bare(clean(l['la'])); T=pages(l['src']); j=''.join(T); n+=len(w)
            sm=difflib.SequenceMatcher(None,T,w,autojunk=False); cov=set()
            for b in sm.get_matching_blocks(): cov.update(range(b.b,b.b+b.size))
            i=0
            while i<len(w):
                if i in cov: i+=1; continue
                k=i
                while k<len(w) and k not in cov: k+=1
                qq=''.join(w[max(0,i-1):k+1])
                if qq not in j:
                    best=max(((difflib.SequenceMatcher(None,qq,''.join(T[x:x+m]),autojunk=False).ratio(),' '.join(T[x:x+m])) for x in range(len(T)) for m in (k-i+1,k-i+2,k-i+3)),default=(0,''))
                    print(e,p['id'],l['src'].split(', ',1)[1],'|',' '.join(w[max(0,i-1):k+1])[:150],'|',best[1][:150],round(best[0],2))
                i=k
print(n,'words')
