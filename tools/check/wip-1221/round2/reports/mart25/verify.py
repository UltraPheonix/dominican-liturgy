import json,subprocess,re,sys
R='/tmp/wt-mart'; fs=[l[3:] for l in subprocess.run(['git','-C',R,'status','--short','data'],capture_output=True,text=True).stdout.splitlines()]
bad=0; la=0; en=0; prep0=prep1=0; days=[]
for f in fs:
    a=json.loads(subprocess.run(['git','-C',R,'show','HEAD:'+f],capture_output=True,text=True).stdout); b=json.load(open(R+'/'+f)); days.append(f[-15:-5])
    for h in set(a['h'])|set(b['h']):
        ra,rb=a['h'].get(h),b['h'].get(h)
        if ra==rb: continue
        if h!='Prima' or len(ra)!=len(rb): print('OTHER HOUR',f,h); bad+=1; continue
        for x,y in zip(ra,rb):
            if x==y: continue
            A,B=a['b'][x[0]].split('\n'),b['b'][y[0]].split('\n')
            if not A[0].startswith('<h>Martyrologium</h>'): print('NOT MART',f,A[0][:60]); bad+=1; continue
            i=next(i for i,l in enumerate(A) if 'Luna' in l); 
            if A[:i+1]!=B[:i+1] or A[-2:]!=B[-2:]: print('DATE/MOON/CLOSE',f,A[:i+1],B[:i+1]); bad+=1
            la+=sum(l not in A for l in B)
            EA,EB=a['b'][x[1]].split('\n'),b['b'][y[1]].split('\n')
            if len(B)!=len(EB): print('LINES',f,len(B),len(EB)); bad+=1
            prep0+=sum('English in preparation' in l for l in EA); prep1+=sum('English in preparation' in l for l in EB)
            for l in EA:
                if l not in EB and 'preparation' not in l: en+=1; print('EN changed',f,l[:90])
    for k in set(a)|set(b):
        if k not in('h','b','k') and a.get(k)!=b.get(k): print('FIELD',f,k); bad+=1
print(len(fs),'files; Latin lines changed',la,'; English lines changed',en,'; in preparation before/after on these days',prep0,prep1,'; bad',bad)
print(min(days),max(days))
