import sys;sys.path.insert(0,'/tmp/qc/out/part09d')
from c import *
ab=dict(M='Matutinum',L='Laudes',P='Prima',T='Tertia',S='Sexta',N='Nona',V='Vespera',C='Completorium')
def rws(D,h): return [lines(txt(D,r[0])) for r in D['h'].get(ab.get(h,h),[])]
def strip(l): return re.sub(r'<[^>]+>','',l).strip()
def dox(D,h):
    for L in rws(D,h):
        if (head(L) or '')=='Hymnus':
            hy=[re.sub(r'\s*<br>\s*',' / ',l) for _,l in L if '<br>' in l]
            return [strip(x) for x in hy]
    return []
def brev(D,h):
    for L in rws(D,h):
        for f,l in L:
            if '℟.br' in l: 
                return strip(l), [strip(x) for _,x in L if x.startswith('<r>℣')][0]
def ants(D,h):
    o=[]
    for L in rws(D,h):
        for f,l in L:
            if re.match(r'<r>Ant',l): 
                t=strip(l)
                if t not in o: o.append(t)
    return o
def hours(d,w=60):
    D=load(d); print('==',d,title(D)[:60])
    for h in 'PTSNC':
        a=ants(D,h); dx=dox(D,h); b=brev(D,h)
        vs=[strip(l) for L in rws(D,h) if head(L) is None for f,l in L if l.startswith('<r>℣')]
        print('  ',h,'| A:',(a[0][:45] if a else '-'),'| dox:',' // '.join(x[:38] for x in dx[-2:]) if dx else '-','| br:',(b[0][:75],b[1][:32]) if b else '-', '| V:',vs[-1][:40] if vs else '', ('| ND: '+a[-1][:45]) if h=='C' else '')
if __name__=='__main__':
    for d in sys.argv[1].split(','): hours(d)
