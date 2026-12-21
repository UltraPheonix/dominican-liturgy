import json,sys
T=sys.argv[1]; L='/tmp/wt-push2/data/office1909'
CT=json.load(open(T+'/common.json')); CL=json.load(open(L+'/common.json'))
for ds in sys.argv[2:]:
    y,md=ds[:4],ds[5:]; a=json.load(open('%s/%s/%s.json'%(L,y,md))); b=json.load(open('%s/%s/%s.json'%(T,y,md)))
    g=lambda d,C,i: d.get('b',{}).get(i) or C.get(i) or ''
    ch=[h for h in b['h'] if [g(a,CL,r[0]) for r in a['h'].get(h,[])]!=[g(b,CT,r[0]) for r in b['h'][h]]]
    pa=sum(g(a,CL,r[0]).count('in præparatione') for h in a['h'] for r in a['h'][h]); pb=sum(g(b,CT,r[0]).count('in præparatione') for h in b['h'] for r in b['h'][h])
    print(ds, a.get('t'), '->', b.get('t'), 'changed', ch, 'prep', pa, '->', pb)
