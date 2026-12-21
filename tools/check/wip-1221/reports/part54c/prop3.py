import re,os,glob
from hom import na,seq
def norm(s): return re.sub(r'[^a-zæœ ]','',re.sub(r'\s+',' ',na(re.sub('<[^>]*>',' ',s)).replace('j','i'))).strip()
want={}
for n,t in seq:
    if not 1035<=n<=1905: continue
    for m in re.finditer(r'(Ant\.|R\.|V\.|ANTIPHONÆ|\[Text\] [1-5I]\.)\s+((?:[A-ZÆ][^:;?!*]{18,}))',t):
        w=norm(m.group(2)).split()[:9]
        if len(w)<4: continue
        want.setdefault((n,m.start()),(m.group(1)[-4:],m.group(2)[:70],w))
found={}
for f in sorted(glob.glob('d/*.txt')):
    a=' '+re.sub(r'\s+',' ',norm(open(f).read()))+' '
    for k,(s,x,w) in want.items():
        if k in found: continue
        for i in range(0,min(4,len(w)-3)):
            if ' '+' '.join(w[i:i+4])+' ' in a: found[k]=f; break
miss=[(k,want[k]) for k in want if k not in found]
print(len(want),len(miss))
for k,(s,x,w) in miss: print(k[0],s,x.replace('\n',' '))
