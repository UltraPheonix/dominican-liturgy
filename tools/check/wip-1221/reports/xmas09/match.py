#!/usr/bin/env python3
# compare every Latin line shown on the 17 days with the machine text of the 1909 book (vol 1 and 2); report differing words
import json,re,glob,os,unicodedata,collections,difflib,sys,pickle
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('j','i')
B=[] # (norm, orig, vol, page)
for v in('1','2'):
    for p in sorted(glob.glob('/tmp/w09/breviarium_1909_v%s/p*.json'%v)):
        n=int(re.search(r'p(\d+)\.json',p).group(1)); t=[]
        for x in lj(p):
            if x.get('category') in('Page-header','Page-footer'): continue
            t.append(re.sub(r'-\s*\n\s*','',x.get('text') or ''))
        for w in re.findall(r"[^\W\d_]+",' '.join(t)): B.append((na(w),w,v,n))
print('book words',len(B),file=sys.stderr)
idx=collections.defaultdict(list)
for i in range(len(B)-2): 
    k=(B[i][0],B[i+1][0],B[i+2][0]); 
    if len(idx[k])<60: idx[k].append(i)
S={}
for f in sorted(glob.glob('/tmp/qc/out/xmas09/d/*.la.txt')):
    dh=os.path.basename(f)[5:-7]
    if dh.startswith('12-20'): continue
    for l in open(f):
        l=re.sub(r'^\[\d+\] ','',l.strip())
        l=re.sub(r'^⟦[^⟧]*⟧','',l)
        if not l or l.startswith(('<n>','§','TITLE','######')): continue
        l=re.sub(r'<br>',' ',l); l=re.sub(r'<h>[^<]*</h>','',l); l=re.sub(r'</?[rnhc]>','',l)
        l=re.sub(r'⟨[^⟩]*⟩','',l).strip()
        if len(l.split())<3: continue
        S.setdefault(l,[]).append(dh)
print('site lines',len(S),file=sys.stderr)
out=[]
for l,w in S.items():
    ws=re.findall(r"[^\W\d_]+",l); nw=[na(x) for x in ws]
    if len(nw)<3: continue
    votes=collections.Counter()
    for i in range(len(nw)-2):
        for j in idx.get((nw[i],nw[i+1],nw[i+2]),()): votes[(j-i)//8]+=1
    if not votes: out.append((0,l,w,'NOT FOUND','')); continue
    best=None
    for b,_ in votes.most_common(6):
        a=max(0,b*8-12); z=min(len(B),b*8+len(nw)+30)
        seg=[x[0] for x in B[a:z]]
        sm=difflib.SequenceMatcher(None,nw,seg,autojunk=False); m=sum(t.size for t in sm.get_matching_blocks())
        if best is None or m>best[0]: best=(m,a,z,sm)
    m,a,z,sm=best; mb=[t for t in sm.get_matching_blocks() if t.size]
    pg=B[a+mb[0].b]; d=[]
    lo,hi=mb[0].b,mb[-1].b+mb[-1].size
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for x,y in zip(range(i1,i2),range(j1,j2)):
                o=B[a+y][1]
                if ws[x].lower().replace('ǽ','æ')!=o.lower() and not o.isupper() and not(x==0): d.append('acc:%s|%s'%(ws[x],o))
        else:
            s1=' '.join(ws[i1:i2]); s2=' '.join(B[a+q][1] for q in range(max(j1,lo),min(j2,hi)))
            if s1 or s2: d.append('%s ≠ %s'%(s1 or '∅',s2 or '∅'))
    if d: out.append((m/len(nw),l,w,'v%s p%d'%(pg[2],pg[3]),'; '.join(d)))
out.sort(key=lambda x:x[2][0])
for r,l,w,p,d in out:
    print('%.2f %s %s (x%d)\n   %s\n   %s'%(r,p,w[0],len(w),l[:160],d[:900]))
