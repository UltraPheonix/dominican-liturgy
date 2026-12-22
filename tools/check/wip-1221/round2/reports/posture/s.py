# s.py RITE DATE HOUR[,HOUR] [en] [base] : lines of an Hour with row.line; base default my worktree
import json,sys,os
rite,date,hs=sys.argv[1:4]; en='en' in sys.argv; live='live' in sys.argv; notes='notes' in sys.argv
B='/tmp/wt-live' if live else '/tmp/wt-posture'; w=0
for x in sys.argv[4:]:
    if x.isdigit(): w=int(x)
base=B+'/data/'+('office1909' if rite=='1909' else 'office')
d=json.load(open('%s/%s/%s.json'%(base,date[:4],date[5:]),encoding='utf-8')); C=json.load(open(base+'/common.json',encoding='utf-8')) if rite=='1909' else {}
b=d.get('b') or {}; print(date,d.get('t'))
for h in hs.split(','):
    print('=====',h)
    for c,r in enumerate(d['h'][h]):
        A=b.get(r[0],C.get(r[0],'')).split('\n'); E=b.get(r[1],C.get(r[1],'')).split('\n') if len(r)>1 else A
        for i,a in enumerate(A):
            if notes and '⟨' not in a: 
                if i==0: print('%d.%d %s'%(c,i,a[:60]))
                continue
            print('%d.%d %s'%(c,i,a[:w] if w else a)); 
            if en: print('      ',(E[i] if i<len(E) else '--')[:w or None])
