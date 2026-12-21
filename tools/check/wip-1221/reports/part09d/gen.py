import json,re
d=json.load(open('/tmp/qc/part/list_09d.json')); dd={r[0]:r for r in json.load(open('dedup.json'))}
V={}
for l in open('led.txt'):
    l=l.rstrip('\n')
    if not l or l.startswith('#'): continue
    ids,verd,days,ev=(l.split('|',3)+['']*4)[:4]
    for p in ids.split(','):
        a,b=(p.split('-')+[p])[:2] if '-' in p else (p,p)
        for i in range(int(a),int(b)+1): V[i]=(verd.strip(),days.strip(),ev.strip())
out=[];miss=[]
for i,x in enumerate(d):
    w=' '.join(x['t'].split()[:8])
    if i in V: v=V[i]
    else:
        r=dd[i]
        if (x['p']<240 or x['p']>=1125) and r[2]>=.8:
            v=('not-checked','-','same as vol. 1'+(' (vol. 1 pdf %s)'%r[4] if r[4] else ' (word for word but for page references or slips of the reader)'))
        else: v=('TODO','',''); miss.append(i)
    out.append('\t'.join(['pdf %d (#%d)'%(x['p'],i),w,v[1],v[0],v[2]]))
ex=[]
try:
    for l in open('extra_led.txt'):
        if l.strip() and not l.startswith('#'): ex.append('\t'.join(['pdf '+l.split('|')[0]+' (not on the list)']+[q.strip() for q in l.rstrip('\n').split('|')[1:]]))
except FileNotFoundError: pass
open('ledger.tsv','w').write('page\tfirst words of the rubric\tdays governed\tverdict\thow checked / evidence\n'+'\n'.join(out+ex)+'\n')
import collections
print(collections.Counter(o.split('\t')[3] for o in out),'extra',collections.Counter(o.split('\t')[3] for o in ex)); print('todo',miss)
