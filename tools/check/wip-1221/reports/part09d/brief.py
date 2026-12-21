# very short view: lessons and responsory lines dropped unless asked
import sys;sys.path.insert(0,'/tmp/qc/out/part09d')
from c import *
ab=dict(M='Matutinum',L='Laudes',P='Prima',T='Tertia',S='Sexta',N='Nona',V='Vespera',C='Completorium')
def b(d,hs,w=60):
    print('=====',d,title(load(d)))
    for h in hs.split(','):
        print('###',h)
        for l in hour(d,ab[h],w).split('\n'):
            l=l.replace('(a)℣. Jube Dómine benedícere. | ','')
            if h in 'PTSNC' and re.search(r'^\[\d+\](Psalmus|℣\. (Adjut|Custod))',l): continue
            if h=='P' and re.search('Hymnus',l): l=l[-60:]
            if h in 'TSN' and re.search('Hymnus',l): l=l[-60:]
            if h=='C' and 'Lectio' in l: continue
            print(l[:w*5])
if __name__=='__main__':
    for d in sys.argv[1].split(','): b(d,sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 60)
