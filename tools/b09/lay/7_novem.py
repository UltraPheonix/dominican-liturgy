"""7_novem.py TREE [--write]: at the Pretiosa of the eve of an Anniversary 'Novem Lectiones.' is a rubric (vol. 1 p. xxxiv, pdf 38: no accents), not words of the Lector; 'of the Fathers and Mothers',
'familiars'. A second run changes nothing."""
import json,glob,re,hashlib,sys
T=sys.argv[1]+'/data/office1909'; C=json.load(open(T+'/common.json')); n=[]
for f in sorted(glob.glob(T+'/20??/*.json')):
    s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{}); m=0
    for r in X['h'].get('Prima',[]):
        la,en=[b.get(k,C.get(k,'')) for k in r[:2]]
        if not re.search(r'(?m)^Anniversárium .*\. (<n>)?Novem Lectiones\.',la): continue
        t=re.sub(r'(?m)^(Anniversárium .*\.) Novem Lectiones\.$',r'\1 <n>Novem Lectiones.</n>',la); e=re.sub(r'(?m)^(Anniversary .*\.) Nine lessons\.$',r'\1 <n>Nine lessons.</n>',en).replace('Anniversary of our Fathers and Mothers','Anniversary of the Fathers and Mothers').replace('household and benefactors','familiars and benefactors')
        for i,o,x in ((0,la,t),(1,en,e)):
            if o!=x: k=hashlib.sha1((('en' if i else '')+x).encode()).hexdigest()[:10]; b[k]=x; r[i]=k; m=1
    if m:
        n.append(f[-15:-5]); use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
        if '--write' in sys.argv: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print('Novem Lectiones on',n)
