# rd.py DATE HOURS [W] : compact reading view, new version; marks lines not in live (+)
import sys,re
from s import Day
d,hs=sys.argv[1:3]; w=int(sys.argv[3]) if len(sys.argv)>3 else 90
N=Day('new',d);L=Day('live',d)
H=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium'] if hs=='all' else hs.split(',')
print('TITLE',N.D['t'])
import json,os,collections,glob
F='/tmp/claude-0/s/397270239298/scratchpad/freq.json'
if not os.path.exists(F):
    c=collections.Counter()
    for f in glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json'):
        D=json.load(open(f)); c.update({r[0] for R in D['h'].values() for r in R})
    json.dump(c,open(F,'w'))
Q=json.load(open(F))
for h in H:
    old=set(l for r in L.D['h'].get(h,[]) for l in L.g(r[0]).split('\n'))
    print('######',h); 
    for r in N.D['h'].get(h,[]):
        ls=N.g(r[0]).split('\n'); o=[]
        if ls[0].startswith('<h>Invitatorium'): print('- INV',[l for l in ls if 'Ant.' in l][0]); continue
        if Q.get(r[0],0)>=80: continue
        if Q.get(r[0],0)>=25: print('- (%d) %s'%(Q[r[0]],re.sub('<.*?>','',' / '.join(l for l in ls if not re.match(r'^⟦(c|cf|f|a)⟧',l)))[:60])); continue
        for l in ls:
            if re.match(r'^⟦(c|cf)⟧<n>',l): continue
            if '<n>' in l and len(l)>70: l=l[:70]
            if re.match(r'^(Glória Patri, et Fílio, \* et Spir|Sicut erat in prin)',l): 
                if l.startswith('Gl'): o.append('GP'); 
                continue
            m='' if l in old else '+'
            t=re.sub(r'<(/?)(r|n|h)>',lambda z:{'h':'##','n':'~','r':''}[z.group(2)],l).replace('Allelúia','All').replace('allelúia','all')
            o.append(m+(t if len(t)<=w else t[:w-25]+'…'+t[-24:]))
        x=' / '.join(o)
        x=re.sub(r'⟦s⟧℣\. Dóminus vobíscum\. / ⟦s⟧℟\. Et cum spíritu tuo\. / ⟦l⟧℣\. Dómine exáudi oratiónem meam\. / ⟦l⟧℟\. Et clamor meus ad te véniat\. / Orémus\. / ','DV… ',x)
        x=x.replace(' / GP',' GP').replace('⟦a⟧℣. Jube Dómine benedícere. / ','').replace('⟦c⟧℣. Jube Domne benedícere. / ','').replace(' / Tu autem, Dómine, miserére nostri. / ℟. Deo grátias.','').replace(' / ℟. Amen.','').replace('<br>','')
        a=re.match(r'^(?:##Psalmi## / |##In Nocturno## / |##In \w+ Nocturno## / |##Canticum: \w+## / )?(\+?Ant\. .*?) / .* / (\+?Ant\. .*)$',x)
        if a and a.group(1)==a.group(2) and '℣' not in x: x=x[:-len(a.group(2))]+'Ant.=' 
        print('- '+x)
