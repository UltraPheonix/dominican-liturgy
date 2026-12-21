import sys,os,json,re,collections,difflib,pickle
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/wt-qc/tools/chant')
import match_offices as m
R=m.R
M=json.load(open('/tmp/wt-qc/data/chant/office.json'))
P=m.pieces()
pickle.dump({k:(v[0],v[1],v[2],sorted(v[3]),v[4],v[5]) for k,v in P.items()},open('P.pkl','wb'))
gf='/tmp/wt-qc/tools/gregobase/gb_op.json'
GB={str(x['id']):x for x in json.load(open(gf))}
nf='/tmp/wt-qc/tools/chant/nocturnale/nocturnale.json'
res=collections.defaultdict(list)
for k,v in M.items():
    kk=k.split('_')[0] if re.match(r'^(re|rb)',k) and '_' in k else k
    if kk not in P: res['tie text not on any page'].append((k[:70],v[0])); continue
    kind,w,t,hs,n,f=P[kk]
    i=v[0]; base,_,nm=i.partition('~')
    fn='/tmp/wt-qc/data/chant/op/'+base.split('!')[0]+'.gabc'
    if not os.path.exists(fn): res['score file missing'].append((k[:60],i)); continue
    g=m.mended(base,open(fn,encoding='utf-8').read())
    if nm: g=m.NAME.sub(nm,g)
    y=m.Y(w)
    if kind in('re','rb'):
        z=next((z for z in range(len(y)//2,3,-1) if y.endswith(y[:z])),0); y=y[:len(y)-z] if z else y
    L=m.Y(m.lyrics(g)); NT=m.Y(m.noTP(g)); EL=m.Y(m.lyrics(g,True))
    if kind=='iv':
        strip=lambda q:re.sub('(ps)?venite$','',q)
        ok=any(strip(a)==strip(y) or m.tp(a)==m.tp(y) if hasattr(m,'tp') else strip(a)==strip(y) for a in (L,NT,EL))
    else: ok=None
    tp=lambda q:re.sub(r'(alleluia)+$','',q)
    def eq(a,b):
        if kind=='iv': a=re.sub('(ps)?venite$','',a); 
        if kind in('re','rb'): return len(b)>12 and a.startswith(b)
        if kind=='hy': return len(a)>40 and (b.startswith(a) or a.startswith(b) or a.startswith(b[:len(a)-4]))
        return a==b or tp(a)==tp(b)
    cands=[L,NT,EL]
    exact=any(eq(a,y) for a in cands)
    sp=any(eq(m.SPELL(a),m.SPELL(y)) for a in cands)
    var=kk in m.VARIANT
    ad=bool(re.search(r'_\d+$',base))
    if exact: st='exact'
    elif sp: st='spelling'
    elif var: st='variant'
    elif ad: st='adapted'
    else: st='MISMATCH'
    res['status:'+st].append(k)
    if st in('MISMATCH',):
        s=difflib.SequenceMatcher(None,y,L); d=[(y[a:b],L[c:d_]) for tag,a,b,c,d_ in s.get_opcodes() if tag!='equal']
        res['MISMATCH'].append(dict(key=k[:60],id=i,kind=kind,text=t[:90],diff=d[:4],hours=sorted(hs),first=f))
    # kind of score
    gk=(GB.get(base.split('!')[0]) or {}).get('op')
    if gk and kind=='an' and gk in('re','rb'): res['antiphon under a responsory score'].append((k[:60],i,gk))
    if gk and kind in('re','rb') and gk=='an': res['responsory under antiphon score'].append((k[:60],i,gk))
    if gk and kind=='iv' and gk!='iv' and gk!='an': res['invitatory score kind'].append((k[:60],i,gk))
    if gk and kind=='an' and gk=='iv': res['antiphon under invitatory score'].append((k[:60],i,gk))
for k,v in res.items(): print(k,len(v),v[:3] if not k.startswith('status') else '')
json.dump(res,open('tie.json','w'),ensure_ascii=False,indent=0)
