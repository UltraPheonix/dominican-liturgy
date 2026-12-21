import json,re,al,glob,collections,difflib,unicodedata,pickle,cv2,numpy as np
import dag
ps=json.load(open('/tmp/wt-qc/tools/office/b24/psalms24.json'))
TOK=re.compile(r"[^\W\d_]+|[*†]")
tpl=cv2.imread('tpl.png',0)
def blocks(p):
    try: bl=json.loads(open('%s/p%04d.json'%(al.RAW,p),encoding='utf-8').read(),strict=False)
    except Exception: return []
    return [b for b in bl if isinstance(b,dict) and 'bbox' in b]
cache={}
def stream(pages):
    tok=[];loc=[]
    for p in pages:
        for bi,b in enumerate(blocks(p)):
            t=re.sub(r'[-­¬]\s*\n\s*','',b.get('text',''))
            for w in TOK.findall(unicodedata.normalize('NFC',t)): tok.append(w);loc.append((p,bi))
    return tok,loc
# count daggers in a block bbox
def detect_box(p,bbox,thr=0.76):
    im=dag.page_img(p); H,W=im.shape
    x0,y0,x1,y1=[int(v) for v in bbox]; x0=max(0,x0-6);y0=max(0,y0-6);x1=min(W,x1+6);y1=min(H,y1+6)
    reg=im[y0:y1,x0:x1]; pts=[]
    for s in (0.6,0.75,0.9,1.0,1.1,1.25):
        t=cv2.resize(tpl,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        if reg.shape[0]<t.shape[0] or reg.shape[1]<t.shape[1]: continue
        r=cv2.matchTemplate(reg,t,cv2.TM_CCOEFF_NORMED); ys,xs=np.where(r>thr)
        for y,x in zip(ys,xs): pts.append((float(r[y,x]),int(x)+x0,int(y)+y0))
    pts.sort(reverse=True); out=[]
    for sc,x,y in pts:
        if all(abs(x-a)>20 or abs(y-b)>20 for _,a,b in out): out.append((sc,x,y))
    return out
used=set()
for f in glob.glob('/tmp/wt-qc/data/office/20*/*.json'):
    d=json.load(open(f))
    if d.get('src')!='b24a': continue
    for t in d['b'].values():
        for m in re.finditer(r'^§(\S+)',t,re.M): used.add(m.group(1))
bykey={v.get('la'):k for k,v in ps.items()}
keys=[bykey[u] for u in used if u in bykey]
S=collections.defaultdict(list)   # (page,block) -> list of (key,verseidx)
for k in keys:
    e=ps[k]; pages=e['pages']; pp=sorted(set(pages+[pages[-1]+1]))
    tok,loc=stream(pp); tn=[al.pl(t) if t not in '*†' else t for t in tok]
    pos=collections.defaultdict(list)
    for j,x in enumerate(tn): pos[x].append(j)
    for vi,v in enumerate(e['verses']):
        vt=TOK.findall(v); vn=[al.pl(t) if t not in '*†' else t for t in vt]
        votes=collections.Counter()
        for i,x in enumerate(vn):
            if x in '*†': continue
            for j in pos.get(x,()): votes[j-i]+=1
        if not votes: continue
        off,_=votes.most_common(1)[0]
        for i,t in enumerate(vt):
            if t=='†':
                # block of preceding word
                jj=min(len(loc)-1,max(0,off+i-1)); S[(loc[jj])].append((k,vi))
print('blocks with site daggers',len(S))
res=[]
bcache={}
for (p,bi),lst in sorted(S.items()):
    b=blocks(p)[bi]
    try: det=detect_box(p,b['bbox'])
    except Exception as ex: det=None
    res.append(dict(p=p,bi=bi,site=len(set(lst)) if False else len(lst),det=None if det is None else len(det),lst=lst[:6],bbox=b['bbox'],text=b['text'][:80]))
pickle.dump(res,open('dag_blocks.pkl','wb'))
c=collections.Counter((r['det']==r['site']) for r in res); print(c)
