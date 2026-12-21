import sys; from L import *; from C import blocks,hymn
for a in sys.argv[1:]:
    d,*h=a.split(','); D=day(d)
    for H in (h or ['Vespera']):
        out=[]
        for b,ls in blocks(D,H):
            if b=='Psalmi' or b.startswith('In ') : out.append('PS '+next((x[5:55] for x in ls if x.startswith('Ant.')),'-'))
            elif b.startswith('Capit'): out.append('CAP '+' '.join(x for x in ls if not x.startswith('℟'))[:60]); r=[x for x in ls if x.startswith('℟.')]; 
            elif b.startswith('Resp'): out.append('R '+ls[0][3:45])
            elif b.startswith('Hymn'):
                out.append('HY '+(hymn(D,H) or ['-'])[0][:30]+' V '+next((x[3:45] for x in ls if x.startswith('℣')),'-'))
            elif b.startswith('Canticum: ') : out.append('CAN '+next((x[5:50] for x in ls if x.startswith('Ant.')),'-'))
        print(d,H[:4],D['t'][0][:36],'\n    ','\n     '.join(out))
