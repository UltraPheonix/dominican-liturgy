# site: titles and incipits of lessons i,ii,iii per day
import sys; from L import *
for d in dates(sys.argv[1],sys.argv[2]):
    D=day(d); t=hour(D,'Matutinum').split('\n'); out=[]; 
    for i,l in enumerate(t):
        m=re.match(r'(?:⟦[^⟧]*⟧)?<h>Lectio (j|ij|iij)</h>',l)
        if m:
            seg=[]
            for x in t[i+1:]:
                if re.match(r'(?:⟦[^⟧]*⟧)?<h>',x) or x.startswith('Tu autem'): break
                if re.search(r'Jube|Benedictio|℟|⟦c⟧<n>|⟦cf⟧<n>',x) or not x.strip(): continue
                seg.append(re.sub(r'<[^>]+>|⟦[^⟧]*⟧','',x))
            out.append(m.group(1)+': '+' | '.join(s[:60] for s in seg[:4]))
    print(d,(D.get('t') or [''])[0][:55],'=>',' ## '.join(out)[:330])
