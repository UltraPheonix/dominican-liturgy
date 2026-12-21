import sys;sys.path.insert(0,'.')
from mem import *
a,b,hs,w=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
def mainv(d,h):
    pv=''
    for L in rws(load(d),h):
        hd=head(L) or ''
        if hd.startswith('Canticum: Bened') or hd.startswith('Canticum: Magn'):
            return pv,([strip(l)[5:] for f,l in L if l.startswith('<r>Ant')]+['-'])[0]
        for f,l in L:
            if l.startswith('<r>℣') : pv=strip(l)[3:]
    return pv,''
for d in days(a,b):
    for h in hs:
        v,an=mainv(d,h); M=mems(d,h)
        print(d[5:],h,title(load(d))[:22],'| %s / %s'%(an[:w],v[:w-8]),'||',' || '.join('%s: %s / %s'%(re.sub('Memoria (de |diei )?','',m[0])[:20],m[1][:w],m[2][:w-8]) for m in M))
