import json,sys,collections
R=json.load(open('/tmp/qc/jd2/res%s.json'%(sys.argv[1] if len(sys.argv)>1 else ''))); D=R['/']
for c in ('1862/','/old','1862/old'):
    C=collections.Counter(); ex=collections.defaultdict(list)
    def bad(k,f,*x): C[k]+=1; ex[k].append((f,)+x)
    for f,v in R[c].items():
        for w in (0,1):
            if w>=len(v) or w>=len(D[f]) or isinstance(v[w],str) or isinstance(D[f][w],str): bad('err',f,str(v)[:80]); break
            a,b=D[f][w],v[w]
            if b[6] and not a[6]: bad('msg',f)
            if a[1]!=b[1]: bad('notes',f,a[1],b[1])
            if a[2]!=b[2]: bad('words',f,a[2][:50],b[2][:50],len(a[2]),len(b[2]))
            if b[3]>max(3,a[3]): bad('wide',f,w,a[3],b[3])
            if c.endswith('old') and not b[4]: bad('not old',f)
            if a[7] and not .6<b[7]/a[7]<1.7: bad('height',f,w,a[7],b[7])
            C['ok']+=1; C['note line']+=b[5]
    print(c,dict(C))
    for k in ex: print('   ',k,ex[k][:6])
