"""5_dead.py TREE [--write]: the Office of the Dead on the four Anniversaries (10 Nov. 2026; 2027: 4 Feb., 12 July, 6 Sept. for Sunday 5 Sept., 10 Nov.) as h['Defunctorum'], a section of its own after Compline, like the 1954
Office; rows and pages: defunctorum09.json (vol. 1 pp. 174*-193*, pdf 1480-1499). The note 'Hodie: Anniversárium ... (Officium Defunctorum, in præparatione)' at Lauds goes out on every day. A second run changes nothing."""
import json,sys,os,re,hashlib,glob
T=sys.argv[1]+'/data/office1909'; W='--write' in sys.argv; R=json.load(open(next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)),x) for x in ('../fix/defunctorum09.json','defunctorum09.json')) if os.path.exists(p))))['rows']; C=json.load(open(T+'/common.json')); PS={}
for r in R:
    assert r[0].count('\n')==r[1].count('\n')
    for t in r:
        for l in t.split('\n'):
            if l.startswith('§'):
                k=l[1:3]; PS.setdefault(k,json.load(open(T+'/psalter/%s.json'%k))); assert l in PS[k] or l[1:] in PS[k] or l[4:] in PS[k],l
n=m=0
for f in sorted(glob.glob(T+'/20??/*.json')):
    s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{}); had=bool(b)
    for h in X['h']:
        K=[r for r in X['h'][h] if 'Officium Defunctorum, in præparatione' in b.get(r[0],C.get(r[0],''))]
        for r in K: assert b.get(r[0],C.get(r[0])).count('\n')==0,r; m+=1
        X['h'][h]=[r for r in X['h'][h] if r not in K]
    if f[-15:-5] in ('2026/11-10','2027/02-04','2027/07-12','2027/09-06','2027/11-10'):
        k=[[hashlib.sha1((('en' if i else '')+t).encode()).hexdigest()[:10] for i,t in enumerate(r)] for r in R]
        n+=X['h'].get('Defunctorum')!=k; X['h'].pop('Defunctorum',None); X['h']['Defunctorum']=k
        for x,r in zip(k,R): b.update(zip(x,r))
    use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
    if not X['b'] and '"b":' not in s: del X['b']
    if W and json.loads(s)!=X: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(n,'days with the Office of the Dead changed;',m,'notes "in præparatione" taken out')
