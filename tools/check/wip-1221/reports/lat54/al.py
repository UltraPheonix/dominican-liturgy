import json,re,os,unicodedata,collections,difflib,sys,glob
RAW='/home/claude/b1924/breviarium_1924'; VIS='/home/claude/b1924/vision_breviarium_1924'
WORD=re.compile(r"[^\W\d_]+")
def pl(w):
    w=w.lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i').replace('v','u')
    return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
def lo(w): return unicodedata.normalize('NFC',w.lower()).replace('ǽ','ǽ')
_cache={}
def raw_words(p):
    try: bl=json.loads(open('%s/p%04d.json'%(RAW,p),encoding='utf-8').read(),strict=False)
    except Exception: return []
    t=' \n '.join(b.get('text','') for b in bl if isinstance(b,dict))
    t=re.sub(r'[-­¬]\s*\n\s*','',t)
    return WORD.findall(unicodedata.normalize('NFC',t))
def vis_words(p):
    try: J=json.load(open('%s/p%04d.json'%(VIS,p),encoding='utf-8'))
    except Exception: return []
    if not J: return []
    mx=max(j['box'][0] for j in J)*.5
    t='\n'.join(x[2] for x in sorted((0 if i['box'][0]<mx else 1,i['box'][1],i['text']) for i in J))
    t=re.sub(r'[-­¬–]\s*\n\s*','',t)
    return WORD.findall(unicodedata.normalize('NFC',t))
def page(kind,p):
    k=(kind,p)
    if k not in _cache:
        if len(_cache)>600: _cache.clear()
        w=(raw_words if kind=='r' else vis_words)(p)
        _cache[k]=(w,[pl(x) for x in w])
    return _cache[k]
_sc={}
def stream(kind,p):
    k=(kind,p)
    if k not in _sc:
        if len(_sc)>300: _sc.clear()
        a=page(kind,p); b=page(kind,p+1)
        N=a[1]+b[1]; pos=collections.defaultdict(list)
        for j,x in enumerate(N): pos[x].append(j)
        _sc[k]=(a[0]+b[0],N,pos)
    return _sc[k]
def align(lw,ln,kind,pages):
    """best window over candidate pages. returns dict or None"""
    best=None
    for p in pages:
        W,N,pos=stream(kind,p)
        if not N: continue
        votes=collections.Counter()
        for i,x in enumerate(ln):
            if len(x)<2 and len(ln)>3: continue
            for j in pos.get(x,()): votes[j-i]+=1
        if not votes: continue
        off,v=votes.most_common(1)[0]
        # merge neighbours (+-2)
        v=sum(votes.get(off+d,0) for d in (-1,0,1)) if len(ln)>6 else v
        sc=v/len(ln)
        if best is None or sc>best[0]: best=(sc,p,off)
    if best is None: return None
    sc,p,off=best
    W,N,_=stream(kind,p)
    a=max(0,off-4); b=min(len(N),off+len(ln)+4)
    return dict(score=sc,page=p,off=off,W=W[a:b],N=N[a:b],start=a)
def compare(lw,ln,al):
    """diffs between line words and window"""
    sm=difflib.SequenceMatcher(None,ln,al['N'],autojunk=False)
    ops=sm.get_opcodes(); diffs=[]
    # trim reading edge inserts
    for idx,(tag,i1,i2,j1,j2) in enumerate(ops):
        if tag=='equal':
            for x,y in zip(range(i1,i2),range(j1,j2)):
                if lo(lw[x])!=lo(al['W'][y]): diffs.append(('acc',x,lw[x],al['W'][y]))
        elif tag=='replace':
            diffs.append(('sub',i1,' '.join(lw[i1:i2]),' '.join(al['W'][j1:j2])))
        elif tag=='delete':
            diffs.append(('del',i1,' '.join(lw[i1:i2]),''))
        elif tag=='insert':
            if i1==0 or i1==len(lw): continue   # reading continues beyond the line: ok
            diffs.append(('ins',i1,'',' '.join(al['W'][j1:j2])))
    return diffs
