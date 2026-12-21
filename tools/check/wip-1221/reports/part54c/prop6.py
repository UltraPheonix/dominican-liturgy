import re,glob
from hom import na
t=open('book.txt').read()
pages=re.split(r'@@@ (\d+)\n?',t)
P=[(int(pages[i]),pages[i+1]) for i in range(1,len(pages)-1,2)]
def norm(s): return re.sub(r'[^a-zæœ ]','',re.sub(r'\s+',' ',na(re.sub('<[^>]*>',' ',s)).replace('j','i'))).strip()
want={}
for n,x in P:
    if not 725<=n<=1034: continue
    for m in re.finditer(r'(Ant\.|R\.|V\.|ANTIPHONÆ|\[Text\] [1-5I]\.)\s+((?:[A-ZÆ][^:;?!*]{18,}))',x):
        w=norm(m.group(2)).split()[:9]
        if len(w)>=4: want.setdefault((n,m.start()),(m.group(1)[-4:],m.group(2)[:80],w))
found=set()
for f in sorted(glob.glob('d/2027-*.txt')+glob.glob('d/2026-1[12]*.txt')):
    a=' '+re.sub(r'\s+',' ',norm(open(f).read()))+' '
    for k,(s,x,w) in want.items():
        if k in found: continue
        if any(' '+' '.join(w[i:i+4])+' ' in a for i in range(0,min(4,len(w)-3))): found.add(k)
miss=[(k,want[k]) for k in want if k not in found]
print(len(want),len(miss))
for k,(s,x,w) in miss: print(k[0],s,x.replace('\n',' '))
