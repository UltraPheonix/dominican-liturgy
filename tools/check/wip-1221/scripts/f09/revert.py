# the delivery up to 13 January 2027: later days back to HEAD, common.json = HEAD's pieces still used + the new ones used
import json,glob,os,subprocess,shutil
W='/tmp/wt-f09/'; R=W+'data/office1909/'; LIM='2027-01-13'
if not os.path.exists('/tmp/f09/fullyear'): shutil.copytree(R,'/tmp/f09/fullyear')
cur=json.load(open('/tmp/f09/fullyear/common.json')); head=json.loads(subprocess.run(['git','-C',W,'show','HEAD:data/office1909/common.json'],capture_output=True).stdout)
late=[f for f in sorted(glob.glob(R+'20*/*.json')) if f[-15:-5].replace('/','-')>LIM]
subprocess.run(['git','-C',W,'checkout','-q','HEAD','--']+[os.path.relpath(f,W) for f in late],check=True)
use=set(); miss=[]
for f in sorted(glob.glob(R+'20*/*.json')):
    D=json.load(open(f)); b=D.get('b') or {}
    for h,rows in D['h'].items():
        for r in rows:
            for i in r:
                if i and i not in b:
                    use.add(i)
                    if i not in cur and i not in head: miss.append((f[-15:-5],h,i))
clash=[i for i in use if i in cur and i in head and cur[i]!=head[i]]
out=dict(head)      # HEAD's pieces all stay (another branch may use them); posture.py prunes them at its next run
out.update({k:cur[k] for k in cur if k in use and k not in out})
json.dump(out,open(R+'common.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(late),'later days restored; missing',miss[:5],'clash',clash[:5],'common head',len(head),'now',len(out),'new',len([k for k in out if k not in head]),'dropped',len([k for k in head if k not in out]))
