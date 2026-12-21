import sys,re
sys.path.insert(0,'/tmp/qc/out/part09a')
from load import *
# v.py DATE HOURS [W] : compact view; choir-only notes dropped, psalm verses collapsed
def view(d,hs,w=170,keepc=False):
    D=load(d);print('=====',d,title(D))
    for h in hs:
        print('######',h)
        for i,r in enumerate(D['h'].get(h,[])):
            L=lines(txt(D,r[0]));out=[];nv=0
            hd=head(L) or ''
            for f,l in L:
                if ('c' in f or 'a' in f) and not keepc: continue
                if re.match(r'^(Psalmus|Ps\.|Cant)',hd) and not l.startswith('<') : nv+=1; 
                if re.match(r'^(Psalmus|Ps\.|Cant)',hd) and not l.startswith('<') and nv>1: continue
                out.append(('{%s}'%f if f else '')+l[:w])
            print('[%d] '%i+' | '.join(out))
if __name__=='__main__':
    hs=sys.argv[2].split(',') if len(sys.argv)>2 else H
    if hs==['all']: hs=H
    view(sys.argv[1],hs,int(sys.argv[3]) if len(sys.argv)>3 else 170)
