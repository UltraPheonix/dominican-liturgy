import sys,json; from mt import files,num
ed,ns=sys.argv[1],[int(x) for x in sys.argv[2].split(',')]
for n in ns:
    k=n+16 if ed=='13' else (n-n%2+26)//2
    f=[f for f in files(ed) if num(f)==k][0]; j=json.load(open(f)); 
    L=j if isinstance(j,list) else j.get('lines') or j.get('results') or next(v for v in j.values() if isinstance(v,list))
    if ed=='30':
        W=max(l['box'][0]+l['box'][2] for l in L); mid=(j.get('width') or j.get('w') or 2*W/1.9)/2 if not isinstance(j,list) else W/2
        L=[l for l in L if (l['box'][0]+l['box'][2]/2<mid)==(n%2==0)]
    print('-- p.%d (pdf %d)'%(n,k)); print('\n'.join(l['text'] for l in L))
