"""hrest.py DATE HOUR...: put the hour(s) of a day back as in HEAD (rows and their blocks)"""
import json,subprocess,sys
R='/tmp/wt-push2'; d=sys.argv[1]; f='data/office1909/%s/%s.json'%(d[:4],d[5:])
H=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:'+f])); CH=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:data/office1909/common.json']))
W=json.load(open(R+'/'+f)); cp=R+'/data/office1909/common.json'; CW=json.load(open(cp))
for h in sys.argv[2:]:
    W['h'][h]=H['h'][h]
    for r in H['h'][h]:
        for x in r:
            if x in H.get('b',{}): W.setdefault('b',{})[x]=H['b'][x]
            elif x not in CW and x in CH: CW[x]=CH[x]
json.dump(W,open(R+'/'+f,'w'),ensure_ascii=False,separators=(',',':')); json.dump(CW,open(cp,'w'),ensure_ascii=False,separators=(',',':'))
print('restored',d,sys.argv[2:])
