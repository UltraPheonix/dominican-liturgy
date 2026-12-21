import json,subprocess,sys,difflib
R='/tmp/wt-push2'
def G(rev,path):
    try: return json.loads(subprocess.check_output(['git','-C',R,'show','%s:%s'%(rev,path)],stderr=subprocess.DEVNULL))
    except Exception: return None
Ch=G('HEAD','data/office1909/common.json'); Cc=json.load(open(R+'/data/office1909/common.json'))
for k in sys.argv[1:]:
    p='data/office1909/%s.json'%k; a=G('HEAD',p); b=json.load(open(R+'/'+p))
    for h in sorted(set(a['h'])|set(b['h'])):
        la=lambda d,C,i: (d.get('b',{}).get(i) or C.get(i) or '?')
        A='\n'.join(la(a,Ch,r[0]) for r in a['h'].get(h,[])).split('\n'); B='\n'.join(la(b,Cc,r[0]) for r in b['h'].get(h,[])).split('\n')
        D=[l for l in difflib.unified_diff(A,B,lineterm='',n=0) if not l.startswith(('@@','---','+++'))]
        AE='\n'.join(la(a,Ch,r[1]) for r in a['h'].get(h,[])); BE='\n'.join(la(b,Cc,r[1]) for r in b['h'].get(h,[]))
        if D or AE!=BE: print('==',k,h,'latin lines changed:',len(D),'english changed:',AE!=BE); [print('  ',l[:150]) for l in D[:6]]
