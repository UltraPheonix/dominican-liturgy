from g import *
def mem(r,d):
    o=[]
    for h in('Laudes','Vespera'):
        for L in H(r,d).get(h,[]):
            t=plain(L[0]) if L else ''
            if t.startswith(('Memoria','Commem')):
                a=[plain(x)[:40] for x in L if plain(x).startswith('Ant')]
                o.append(h[0]+':'+t[8:44]+'|'+(a[0][5:] if a else '-'))
    return ' // '.join(o)
if __name__=='__main__':
    for d in sys.argv[1].split(','):
        for r in('1954','1909'): print(r,d,H(r,d) and '',mem(r,d))
