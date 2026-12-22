# r.py RITE DATE HOURS [alone] [full] [priest] [next] [en] [WIDTH] : the Hour as the site shows it (js/office.js roleOk)
import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *
rite,date,hs=sys.argv[1:4]; o=set(sys.argv[4:]); w=next((int(x) for x in o if x.isdigit()),100); full='full' in o; I=1 if 'en' in o else 0
def ok(f): return not any((c=='c' and 'alone' in o) or (c=='a' and 'alone' not in o) or (c=='s' and 'priest' not in o) or (c=='l' and 'priest' in o) or (c=='f' and not full) or (c=='n' and 'next' in o) for c in f)
for dt,d,X in days(rite):
    if dt!=date: continue
    print(dt,d.get('t'))
    for h in (hs.split(',') if hs!='all' else X):
        print('=====',h)
        for A,E in X[h]:
            for l in (E if I and E else A):
                m=re.match(r'^⟦(\w*)⟧',l); 
                if m and not ok(m.group(1)): continue
                l=re.sub(r'^⟦\w*⟧','',l)
                if not l.strip(): continue
                n=l.startswith('<n>'); t=re.sub(r'<[^>]+>','',l)
                if not full: t=re.sub(r' ⟨\w+⟩','',t)
                print(('   ** ' if n and '⟨' in l else '   ~~ ' if n else '## ' if l.startswith('<h>') else '      ')+(t if n and '⟨' in l else t[:w]))
