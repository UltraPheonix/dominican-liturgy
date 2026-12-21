import sys;sys.path.insert(0,'/tmp/qc/out/part09d')
from facts import *
def mems(d,h):
    """list of (heading, ant, V, prayer, ending) of the Memoriae"""
    o=[]
    for L in rws(load(d),h):
        hd=head(L) or ''
        if hd.startswith('Memoria') or 'Commem' in hd:
            a=v=p=e='';al=[]
            for f,l in L:
                if '<h>' in l or '<n>' in l or 'exáudi or' in l or 'Et clamor' in l: continue
                s=strip(l)
                if l.startswith('<r>Ant') : a=a or s[5:]
                elif l.startswith('<r>℣') and not re.search('Dóminus vob|exáudi',l): v=v or s[3:]
                elif l.startswith('<r>℟'): pass
                elif s and not re.match('Orémus|Amen',s): al.append(s)
            p=al[0] if al else ''
            e=p[-90:] if len(al)<2 else ' '.join(al[1:])[-90:]
            o.append((hd,a,v,p,e))
    return o
def main(d,h):
    """main antiphon at canticle, V, prayer"""
    for L in rws(load(d),h):
        pass
if __name__=='__main__':
    a,b=sys.argv[1],sys.argv[2]; hs=sys.argv[3] if len(sys.argv)>3 else 'LV'; w=int(sys.argv[4]) if len(sys.argv)>4 else 38; rx=re.compile(sys.argv[5]) if len(sys.argv)>5 else None
    for d in days(a,b):
        for h in hs:
            M=[m for m in mems(d,h) if not rx or rx.search(m[0])]
            if M: print(d,h,title(load(d))[:26],'||',' || '.join('%s: %s / %s / %s'%(m[0].replace('Memoria ','')[:26],m[1][:w],m[2][:w-10],m[3][:w]) for m in M))
