"""apply.py FIXES.json WORKTREE [part,part]: replaces old by new, count checked; whole files copied. Skips tools/rites and B-JOSEPH."""
import json,sys,os,re,shutil,glob
f,W=sys.argv[1:3]; only=sys.argv[3].split(',') if len(sys.argv)>3 else None
n=bad=0
for x in json.load(open(f,encoding='utf8')):
    part=x.get('part','1')
    if only and part not in only: continue
    if part=='B-JOSEPH': print('NOT PUT IN (Joseph):',x['file']); continue
    if x['file'].startswith('tools/rites/') and os.environ.get('RITES')!='1': print('LATER (rites):',x['file'],x['place']); continue
    if '*' in x['file']:
        c=0
        for nm in re.search(r'\((.*)\)',x['file']).group(1).split():
            p=W+'/tools/proc/gabc/'+nm+'.gabc'; s=open(p,encoding='utf8').read(); c+=s.count(x['old']); open(p,'w',encoding='utf8').write(s.replace(x['old'],x['new']))
        print('æ in gabc files:',c); n+=1; continue
    p=W+'/'+x['file']
    if x['old'].startswith('(whole file'):
        shutil.copyfile(x['new'],p); n+=1; continue
    s=open(p,encoding='utf8').read(); c=s.count(x['old']); want=x.get('count',1)
    if c!=want: bad+=1; print('BAD',c,'instead of',want,x['file'],x['place'],'|',x['old'][:90]); continue
    open(p,'w',encoding='utf8').write(s.replace(x['old'],x['new'])); n+=1
print(f,'put in:',n,'not:',bad)
