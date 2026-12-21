import sys;sys.path.insert(0,'/tmp/qc/out/part09d')
from comp import *
def c1(l,w):
    return cl(l,w)
def hour(d,h,w=60,wr=200):
    D=load(d); o=[]
    for i,r in enumerate(D['h'].get(h,[])):
        L=lines(txt(D,r[0])); hd=head(L) or ''
        if hd=="Te Deum": o.append("[%d]■Te Deum"%i); continue
        if hd and DR.search(hd) and not re.search('Hymn|Noct|Lect|Resp|Mem|Anti',hd): continue
        if re.search('Commemoratio def|Ad Pretiosa',hd) : continue
        inv='Invit' in hd; s=[]; hy=[]; seen=set()
        for f,l in L:
            if l.startswith('<h>'): s.append('■'+cl(l,40)); continue
            if '⟨' in l and '<n>' in l: continue
            if '<br>' in l: hy.append(re.sub(r'\s*<br>\s*',' / ',l)); continue
            if SK.search(l) or not l.strip() or l.startswith('§') or 'Dómine exáudi' in l or 'Et clamor' in l or l=='Amen.' : continue
            if inv and not re.match(r'<r>Ant|<n>',l): continue
            if '<n>' in l: s.append('«%s%s»'%(f and f+':',cl(l,wr))); continue
            t=cl(l,w)
            if t in seen: continue
            seen.add(t)
            if '℟.br' in l: t=cl(l,110)
            s.append((f and '('+f+')')+t)
            if '℟.br' in l:
                v=[cl(x,60) for _,x in L if x.startswith('<r>℣')]; s+=v[:1]; break
        if hy: s.append('HY[%d]: %s … %s'%(len(hy),hy[0][:45],' // '.join(x[:40] for x in hy[-2:])))
        if s: o.append('[%d]%s'%(i,' | '.join(s)))
    return '\n'.join(o)
if __name__=='__main__':
    ds=sys.argv[1].split(','); hs=sys.argv[2].split(',') if sys.argv[2]!='all' else H
    ab=dict(M='Matutinum',L='Laudes',P='Prima',T='Tertia',S='Sexta',N='Nona',V='Vespera',C='Completorium')
    w=int(sys.argv[3]) if len(sys.argv)>3 else 60
    for d in ds:
        print('=====',d,title(load(d)))
        for h in hs: h=ab.get(h,h); print('###',h); print(hour(d,h,w))
