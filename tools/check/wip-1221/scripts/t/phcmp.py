import json,subprocess,re
R='/tmp/wt-push2'
CH=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:data/office1909/common.json']))
CW=json.load(open(R+'/data/office1909/common.json'))
def cnt(D,C):
    n=[]
    for h,rows in D['h'].items():
        for r in rows:
            for x in r[:1]:
                t=D.get('b',{}).get(x) or C.get(x,'')
                n+= [h+':'+re.sub('<[^>]+>','',m.group(0))[:60] for m in re.finditer(r'[^\n]*in præparatione[^\n]*',t)]
    return n
for f in subprocess.check_output(['git','-C',R,'status','--short']).decode().split('\n'):
    f=f[3:]
    if 'office1909/20' not in f: continue
    a=cnt(json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:'+f])),CH); b=cnt(json.load(open(R+'/'+f)),CW)
    new=[x for x in b if x not in a]
    print(f[-15:-5],len(a),'->',len(b),('NEW: '+str(new[:3])) if new else '')
