import json,collections,difflib,re,sys
from util import *
# corpus: sequence of (exact word, norm word, vol, page)
cw=[];cn=[];cp=[]
for l in open('readings.jsonl'):
    v,p,t=json.loads(l)
    t=re.sub(r'-\s+(?=[a-zà-ÿæœ])','',t)  # hyphen+space joins
    for w in WR.findall(t):
        cw.append(w);cn.append(na(w));cp.append((v,p))
print(len(cw),file=sys.stderr)
idx=collections.defaultdict(list)
for k in range(len(cn)-2): idx[(cn[k],cn[k+1],cn[k+2])].append(k)
L=json.load(open('lines.json'))
out=[]
for ln,ids in L.items():
    ws=WR.findall(ln)
    if len(ws)<2: continue
    ns=[na(w) for w in ws]
    # candidate positions via trigrams
    cand=collections.Counter()
    for k in range(max(1,len(ns)-2)):
        key=tuple(ns[k:k+3]) if len(ns)>=3 else None
        if key and key in idx and len(idx[key])<60:
            for pos in idx[key]: cand[pos-k]+=1
    if not cand and len(ns)<3:
        key=None
    best=None
    for start,c in cand.most_common(12):
        a=max(0,start-1);b=min(len(cn),start+len(ns)+2)
        sm=difflib.SequenceMatcher(None,ns,cn[a:b],autojunk=False)
        r=sum(m.size for m in sm.get_matching_blocks())/len(ns)
        if best is None or r>best[0]: best=(r,a,b,sm)
    if not best: out.append((ln,len(ids),None,'NOHIT',[]));continue
    r,a,b,sm=best
    diffs=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for x,y in zip(range(i1,i2),range(j1,j2)):
                if ws[x]!=cw[a+y] and ws[x].lower()!=cw[a+y].lower() and not cw[a+y].isupper(): diffs.append(('acc',ws[x],cw[a+y]))
        elif tag=='replace': diffs.append(('rep',' '.join(ws[i1:i2]),' '.join(cw[a+j1:a+j2])))
        elif tag=='delete': diffs.append(('site+',' '.join(ws[i1:i2]),''))
        elif tag=='insert':
            # ignore reading-only extras at the edges
            if i1>0 and i1<len(ws): diffs.append(('read+','',' '.join(cw[a+j1:a+j2])))
    out.append((ln,len(ids),round(r,3),cp[a],diffs))
json.dump(out,open('align.json','w'),ensure_ascii=False)
print(len(out),sum(1 for o in out if o[2] is None or o[3]=='NOHIT'))
