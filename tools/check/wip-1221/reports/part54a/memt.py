import sys
from feat import *
A,B=[D.date.fromisoformat(z) for z in sys.argv[1:3]]
def row(d):
        x=day(d); print(d.strftime('%m-%d %a'),x.title[:34],'~',x.rank)
        for h in('Laudes','Vespera'):
            t=sec(x,h,'Canticum: (Bene|Magn)') or ['Ant. ?????']; o=[z for z in (sec(x,h,'Oratio') or []) if not re.match(r'[℣℟]|Orémus|Oratio',z)]
            hy=[ (t2[0][:20],t2[-2][:24]) if len(t2)>1 else t2 for hh,t2 in hymns(x) if hh==h]
            cp=(sec(x,h,'Capitulum') or ['-'])
            print('  ',h[:4],'cap',[z for z in cp if len(z)>25][0][:24] if [z for z in cp if len(z)>25] else '-','|',hy,'|',([z for z in t if z.startswith('Ant')]or['Ant. ?'])[0][5:36],'|',o[0][:32] if o else '', '…',o[0][-22:] if o else '')
            for n,m in mems(x,h):
                a=([z for z in m if z.startswith('Ant')]or['Ant. ?'])[0][5:42]; v=([z for z in m if z.startswith('℣')]or['?'])[0][3:34]; p=[z for z in m if not re.match(r'[℣℟]|Orémus|Memoria|Ant',z)] or ['?']
                print('        M:',n[11:41],'|',a,'|',v,'|',p[0][:32],'…',p[0][-24:])
d=A
while d<=B: row(d); d+=D.timedelta(1)
