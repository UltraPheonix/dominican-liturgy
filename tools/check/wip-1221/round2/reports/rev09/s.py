#!/usr/bin/env python3
# s.py show new|live DATE HOUR[,HOUR] [la|en|both] [W]; s.py diff DATE [HOUR..]
import sys,json,subprocess,difflib,re
N='/tmp/r09a/D1bfinal/data/office1909/2027/%s.json'
import os
C=json.loads(subprocess.run(['git','-C','/tmp/wt-push2','show','HEAD:data/office1909/common.json'],capture_output=True).stdout)
def load(which,d):
    if which=='new' and os.path.exists(N%d[5:]): D=json.load(open(N%d[5:]))
    else:
        D=json.loads(subprocess.run(['git','-C','/tmp/wt-push2','show','HEAD:data/office1909/%s/%s.json'%(d[:4],d[5:])],capture_output=True).stdout)
    return D
def rows(D,h):
    B=D.get('b') or {}; P=D.get('p') or {}
    g=lambda i: B.get(i) or P.get(i) or C.get(i) or '?%s'%i
    return [(g(r[0]) if r and r[0] else '', g(r[1]) if len(r)>1 and r[1] else '') for r in D['h'].get(h,[])]
def lines(D,h,l='la'):
    o=[]
    for la,en in rows(D,h):
        o+= (la if l=='la' else en).split('\n')
    return o
HS=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium']
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='show':
        D=load(a[1],a[2]); l=a[4] if len(a)>4 else 'la'; w=int(a[5]) if len(a)>5 else 100000
        print('TITLE',D.get('t'))
        for h in a[3].split(','):
            print('######',h)
            for i,(la,en) in enumerate(rows(D,h)):
                if l in('la','both'): print('[%d] '%i+'\n    '.join(x[:w] for x in la.split('\n')))
                if l in('en','both'): print('[%d EN] '%i+'\n    '.join(x[:w] for x in en.split('\n')))
    elif a[0]=='diff':
        A=load('live',a[1]);B=load('new',a[1]); l='la'
        if a[-1]=='en': l='en'; a=a[:-1]
        if A.get('t')!=B.get('t'): print('TITLE',A.get('t'),'=>',B.get('t'))
        for h in (a[2:] or HS):
            x,y=lines(A,h,l),lines(B,h,l)
            if x==y: continue
            print('######',a[1],h)
            for t in difflib.unified_diff(x,y,lineterm='',n=0):
                if t[:3] in('---','+++'): continue
                print(t[:600])
    elif a[0]=='title':
        import datetime
        d=datetime.date.fromisoformat(a[1]);e=datetime.date.fromisoformat(a[2])
        while d<=e:
            A=load('live',str(d)).get('t');B=load('new',str(d)).get('t')
            print(d,d.strftime('%a'),'|',' / '.join(B)[:260],'' if A==B else '   <<< LIVE: '+' / '.join(A)[:260]); d+=datetime.timedelta(1)
