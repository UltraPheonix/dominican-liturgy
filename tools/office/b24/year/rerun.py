# usage: rerun.py DATES... | --all-status STATUS[,STATUS]  -> dry build (sancti, tempora, paschal, season) + check54 + præparatione; updates /tmp/yr/status.json
import json,subprocess,sys,os,glob,collections
W='/tmp/wt-j'; B=W+'/tools/office/b24'; os.makedirs('/tmp/yr/tout',exist_ok=True)
E={d['date']:d for d in json.load(open('/tmp/h2d/engine2027.json'))}
ST=json.load(open('/tmp/yr/status.json')) if os.path.exists('/tmp/yr/status.json') else {}
args=sys.argv[1:]
if args and args[0]=='--all-status': want=args[1].split(','); dates=sorted(d for d,v in ST.items() if v['st'] in want)
elif args and args[0]=='--months': dates=sorted(d for d in E if d[:7] in args[1].split(','))
else: dates=args
qk=open(B+'/questions.json').read(); xk=open(B+'/xcheck.json').read()
def run(cmd): r=subprocess.run(cmd,capture_output=True,text=True,cwd=W); return r.returncode,(r.stdout+r.stderr).strip()
for date in dates:
    e=E[date]; cls=e['cls'] if e['kind'] in('feast','tfeast') else 't:'+e['cls']; got=None; reasons=[]
    for name,cmd,dry in [('sancti',[sys.executable,B+'/sancti24.py',date],B+'/dry/%s/%s.json'),
                         ('tempora',[sys.executable,B+'/tempora24.py','build',date,'--out','/tmp/yr/tout'],'/tmp/yr/tout/dry/%s/%s.json'),
                         ('paschal',[sys.executable,B+'/paschal24.py',date],B+'/dry/%s/%s.json'),
                         ('season',[sys.executable,B+'/season24.py',date],B+'/dry/%s/%s.json')]:
        f=dry%(date[:4],date[5:])
        if os.path.exists(f): os.remove(f)
        rc,out=run(cmd)
        if rc==0 and os.path.exists(f) and 'NOT BUILT' not in out and 'not handled' not in out.lower(): got=(name,f); break
        reasons.append(name+': '+out.split('\n')[-1].replace(date+': ','')[:140])
    if not got: ST[date]={'cls':cls,'st':'NOT BUILT','by':'','why':reasons[0]}; continue
    rc,out=run([sys.executable,W+'/tools/check/check54.py',date,'--file',got[1]])
    errs=sorted(set(l.split()[1] for l in out.split('\n')[1:] if l.strip().startswith('ERROR') and 'EN-LATIN' not in l))
    prep=open(got[1]).read().count('præparatione')
    st='FAILING' if errs else ('INCOMPLETE' if prep else 'CLEAN')
    ST[date]={'cls':cls,'st':st,'by':got[0],'why':','.join(errs) or ('%d in præparatione'%prep if prep else ''),'file':got[1]}
open(B+'/questions.json','w').write(qk); open(B+'/xcheck.json','w').write(xk)
json.dump(ST,open('/tmp/yr/status.json','w'),indent=0,sort_keys=True)
c=collections.Counter(v['st'] for v in ST.values()); print('ALL:',dict(c))
c=collections.Counter(ST[d]['st'] for d in dates); print('these:',dict(c))
