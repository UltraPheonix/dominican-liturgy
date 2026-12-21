import re,os,datetime
from hom import na,MO,seq
cur=None; blocks={}
P=re.compile(r'\[(?:Text|Sect|Titl|List)\]\s*(?:#+\s*)?(?:Die|DIE)\s+(\d+)\s+(\w+)')
for n,t in seq:
    pos=0
    for m in P.finditer(t):
        mo=MO.get(na(m.group(2)).strip())
        if not mo: continue
        if cur: blocks.setdefault(cur,[]).append((n,t[pos:m.start()]))
        cur=(mo,int(m.group(1))); pos=m.start()
    if cur: blocks.setdefault(cur,[]).append((n,t[pos:]))
def norm(s): return re.sub(r'\s+',' ',na(s).replace('j','i')).strip()
site={}
def S(d):
    if d not in site:
        p='d/%s.txt'%d; site[d]=norm(re.sub('<[^>]*>',' ',open(p).read())) if os.path.exists(p) else ''
        if len(site)>6: site.pop(next(iter(site)))
    return site[d]
import sys
tot=0
for k in sorted(blocks,key=lambda z:(z[0]<11 or (z[0]==11 and z[1]<30),z)):
    y=2027; d='%d-%02d-%02d'%((2026 if k[0]==12 and k[1]>20 else 2027,)+k)
    if not os.path.exists('d/%s.txt'%d): continue
    p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1)); a=S(p)+' '+S(d); miss=[]
    title=open('d/%s.txt'%d).readline()[6:60].strip()
    for n,t in blocks[k]:
        for m in re.finditer(r'(Ant\.|R\.|V\.|ANTIPHONÆ|\[Text\] [1-5I]\.)\s+((?:[A-ZÆ][^.:;?!*]{18,}))',t):
            x=norm(m.group(2)); w=x.split()[:6]
            if len(w)<4: continue
            tot+=1
            if not any(' '.join(x.split()[i:i+3]) in a for i in range(0,max(1,min(9,len(x.split())-2)))): miss.append('%d %s %s'%(n,m.group(1)[-4:],m.group(2)[:46]))
    if miss: print(d,title,len(miss),'||',' ## '.join(miss[:80]))
print(tot)
