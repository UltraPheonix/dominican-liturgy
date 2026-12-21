import sys
from lib import *
def sk(x,h,w=48,full=False):
    out=[]
    for r in x.h[h]:
        cur=[]; n=0
        for f,l in lines(r):
            if l.startswith('<n>') and re.search(r'⟨',l): continue
            if 'c' in f and l.startswith('<n>') and not full: 
                pass
            m=re.search(r'§(\d+)\.',l)
            if m and not l.startswith('<n>'): cur.append(re.sub(r'§\S+','',l)[:30].strip()+'#'+m.group(1)); continue
            if l.startswith('<n>'):
                t=re.sub(r'</?n>','',l); cur.append('['+(f+':' if f else '')+(t if full else t[:70])+']'); continue
            t=re.sub(r'</?[hr]>','',l)
            if re.match(r'(Glória Patri, et Fílio|Sicut erat|Tu autem)',t): cur.append(t[:6]); continue
            cur.append((('{'+f+'}') if f else '')+(t if len(t)<=w+8 else t[:w]+'…'))
        # compress long rows
        if len(cur)>14 and not full: cur=cur[:9]+['(+%d)'%(len(cur)-12)]+cur[-3:]
        out.append(' | '.join(cur))
    return out
if __name__=='__main__':
    a=sys.argv[1:]; w=int(a[2]) if len(a)>2 else 48
    for ds in a[0].split(','):
        x=day(D.date.fromisoformat(ds)); print('#####',ds,' / '.join(x.t))
        for h in (a[1].split(',') if len(a)>1 and a[1]!='all' else HRS):
            print('==',h)
            for r in sk(x,h,w,len(a)>3): print('  ',r)
