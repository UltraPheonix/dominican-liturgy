import json,sys
sys.argv=['x']
import known as K2
from known import loc
K2.T.clear(); K2.T.update(json.load(open('orig.json')))
rd=lambda f:[l.rstrip('\n').split('|') for l in open(f) if l.strip() and l[0]!='#']
pg=lambda n,s:'p. %d (pdf %d %s)'%((n-17)*2+(s=='R'),n,s)
def where(k,a):
    t='\n'.join(K2.T[k]['paras']); i=t.find(a)
    if i<0: r=loc(k,a)
    else: r=loc(k,t[max(0,i-25):i+len(a)+25].replace('\n',' ')[:90])
    return pg(r[0],r[1]) if r else '?'
o=[]; key_=lambda r:(r[0]<'12-23',r[0])
o.append('# mart25: the Martyrology of 1925 as read at Prime of the 1954 Office (v615 = 73c0446e)\n')
o.append(open('head.md').read())
o.append('\n## Corrections (entry of the day named; read at Prime of the day before). Every one seen on the page image.\n| entry | old | new | page |\n|---|---|---|---|')
for r in sorted(rd('c1.txt'),key=key_): o.append('| %s | %s | %s | %s |'%(r[0],r[1].replace('\\n',' ¶ '),r[2].replace('\\n',' ¶ '),where(r[0],r[1].replace('\\n','\n'))))
o.append('\n## First lines blotted or erased in this copy, now supplied from the Martyrology of 1890\n| entry | line |\n|---|---|')
for r in sorted(rd('s1.txt'),key=key_): o.append('| %s | %s |'%tuple(r))
o.append('\n## Misprints of the page put right in the text, each with a note in the file ("notes")\n| entry | text of the site | the page prints | page |\n|---|---|---|---|')
for r in sorted(rd('n1.txt'),key=key_): o.append('| %s | %s | %s | %s |'%(r[0],r[1],r[2],where(r[0],r[1])))
open('/tmp/qc/out/mart25/report.md','w').write('\n'.join(o)+'\n')
