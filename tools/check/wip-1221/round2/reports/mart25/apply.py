import json,sys,re
S='/tmp/claude-0/s/397270239298/scratchpad/'
T=json.load(open(S+'orig.json')); n=0; bad=0
def rd(f): return [l.rstrip('\n').split('|') for l in open(S+f) if l.strip() and l[0]!='#']
C=rd('c1.txt')
for r in C:
    k,a,b=r[:3]; a=a.replace('\\n','\n'); b=b.replace('\\n','\n'); all_=len(r)>3 and r[3]=='*'
    t='\n'.join(T[k]['paras']); c=t.count(a)
    if c==0 or (c>1 and not all_): print('!!',k,repr(a),c); bad+=1; continue
    T[k]['paras']=t.replace(a,b).split('\n'); n+=1
for k,a in rd('s1.txt'):
    T[k]['paras'].insert(0,a); T[k].setdefault('notes',[]).append('the first line (%s) is blotted or erased in this copy; supplied from the Martyrology of 1890%s'%(a,', 15 September' if k=='09-25' else ''))
for k,a,b in rd('n1.txt'):
    t='\n'.join(T[k]['paras'])
    if '...' not in a and a not in t: print('note not in text',k,a)
    T[k].setdefault('notes',[]).append('%s: the page prints %s'%(a,b))
open('/tmp/wt-mart/tools/office/mart25/mart1925.json','w').write(json.dumps(T,ensure_ascii=False,indent=0))
print(n,'applied',bad,'bad')
