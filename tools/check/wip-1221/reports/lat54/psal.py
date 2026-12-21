import json,re,al,glob,collections,difflib,unicodedata,pickle
import corr
CORR=corr.CORR
ps=json.load(open('/tmp/wt-qc/tools/office/b24/psalms24.json'))
# ids used on b24a days
used=collections.Counter(); first={}
for f in sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json')):
    d=json.load(open(f))
    if d.get('src')!='b24a': continue
    dt=re.search(r'(\d{4})/(\d\d-\d\d)',f); dt=dt.group(1)+'-'+dt.group(2)
    for hr,rows in d['h'].items():
        for r in rows:
            t=d['b'].get(r[0],'')
            for m in re.finditer(r'^§(\S+)',t,re.M):
                used[m.group(1)]+=1; first.setdefault(m.group(1),(dt,hr))
print('used refs',len(used))
bykey={v.get('la'):k for k,v in ps.items()}
miss=[u for u in used if u not in bykey]; print('refs not in psalms24',len(miss),miss[:5])
TOK=re.compile(r"[^\W\d_]+|[*†]")
_c={}
def rawtok(p):
    if p in _c: return _c[p]
    try: bl=json.loads(open('%s/p%04d.json'%(al.RAW,p),encoding='utf-8').read(),strict=False)
    except Exception: return []
    t=' \n '.join(b.get('text','') for b in bl if isinstance(b,dict)); t=re.sub(r'[-­¬]\s*\n\s*','',t)
    _c[p]=TOK.findall(unicodedata.normalize('NFC',t)); return _c[p]
def stream(pages):
    out=[]
    for p in pages: out+=rawtok(p)
    return out
out=[]
for ref,n in used.items():
    k=bykey.get(ref)
    if not k: continue
    e=ps[k]; pages=e['pages']; pp=sorted(set(pages+[pages[-1]+1,pages[0]-1]))
    S=stream(pp); SN=[al.pl(t) if t not in '*†' else t for t in S]
    pos=collections.defaultdict(list)
    for j,x in enumerate(SN): pos[x].append(j)
    for vi,v in enumerate(e['verses']):
        vt=TOK.findall(v); vn=[al.pl(t) if t not in '*†' else t for t in vt]
        words=[i for i,t in enumerate(vn) if t not in '*†']
        votes=collections.Counter()
        for i in words:
            for j in pos.get(vn[i],()): votes[j-i]+=1
        if not votes: out.append(dict(key=k,ref=ref,verse=vi,n=e['nums'][vi] if vi<len(e['nums']) else None,status='notfound',site=v,pages=pages,places=n)); continue
        off,c=votes.most_common(1)[0]
        a=max(0,off-3); b=min(len(SN),off+len(vn)+3)
        sm=difflib.SequenceMatcher(None,vn,SN[a:b],autojunk=False)
        diffs=[]
        for t,i1,i2,j1,j2 in sm.get_opcodes():
            if t=='equal':
                for x,y in zip(range(i1,i2),range(j1,j2)):
                    if vt[x] not in '*†' and al.lo(vt[x])!=al.lo(S[a+y]): diffs.append(('acc',vt[x],S[a+y]))
            elif t=='insert':
                if i1==0 or i1>=len(vn): continue
                diffs.append(('ins','',' '.join(S[a+j1:a+j2])))
            else: diffs.append((t,' '.join(vt[i1:i2]),' '.join(S[a+j1:a+j2])))
        out.append(dict(key=k,ref=ref,verse=vi,n=e['nums'][vi] if vi<len(e['nums']) else None,score=c/max(1,len(words)),diffs=diffs,site=v,pages=pages,places=n,first=first[ref],nast=v.count('*')))
pickle.dump(out,open('psal_res.pkl','wb'))
c=collections.Counter()
for o in out:
    c['verses']+=1
    if o.get('status')=='notfound': c['notfound']+=1
    elif o['score']<.6: c['lowscore']+=1
    elif o['diffs']: c['diffs']+=1
print(c)
