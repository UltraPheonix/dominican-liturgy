"""Every day of the 1909 Office reduced to facts that the rubrics speak of. Output facts.json (one dict per day)."""
from load import *
import sys
def body(row):  # visible Latin lines without rubrics (<n>) and choir-only posture notes
    return [(f,l) for f,l in row if not l.startswith('<n>')]
def strip(s): return re.sub(r'<[^>]+>',' ',s).replace('  ',' ').strip()
def facts(D):
    o={'t':title(D)}
    for h in H:
        R=rows(D,h);S=[];sec=None
        for r in R:
            hd=head(r)
            S.append((hd,r))
        x={'heads':[a for a,b in S if a]}
        # psalms, antiphons at the psalms, in order
        ps=[];ants=[];alltxt=[]
        last=None;mem=[];curm=None;prec=[]
        for hd,r in S:
            t=[l for f,l in r]
            if hd: last=hd
            alltxt+=t
            isps=any(re.match(r'<r>(Psalmus|Canticum|Symbolum)',l) for l in t)
            if isps and last not in('Canticum: Benedictus','Canticum: Magnificat','Canticum: Nunc dimittis','Commemoratio defunctorum'):
                for l in t:
                    m=re.match(r'<r>((?:Psalmus|Canticum|Symbolum)[^<]*)</r>',l)
                    if m: ps.append(m.group(1).replace('Psalmus ',''))
                a=[strip(l) for l in t if l.startswith('<r>Ant')]
                ants.append(a)
            if hd and hd.startswith('Memoria'):
                def g(p):
                    y=[strip(l) for l in t if l.startswith(p)]
                    return y
                pr=[strip(l) for f,l in r if not l.startswith('<')and strip(l) and strip(l)!='Orémus.']
                mem.append(dict(h=hd,ant=g('<r>Ant'),v=g('<r>℣'),r=g('<r>℟'),pr=pr))
        x['ps']=ps;x['psant']=ants;x['mem']=mem
        # hymn
        for hd,r in S:
            if hd=='Hymnus':
                L=[l for f,l in r if not l.startswith('<') and strip(l)]
                L2=[]
                for f,l in r:
                    if l.startswith('<h>') or l.startswith('<n>') or not strip(l) or l.startswith('<r>'): continue
                    L2.append(strip(l))
                am=[i for i,l in enumerate(L2) if l=='Amen.']
                st=L2[:am[0]] if am else L2
                x['hym']=st[0][:60] if st else None; x['dox']=st[-1] if st else None; x['nst']=len(st)
            if hd in('Capitulum',):
                x['cap']=' '.join(strip(l) for f,l in r if not l.startswith('<n>') and not l.startswith('<h>'))[:400]
                x['caplines']=[strip(l) for f,l in r if not l.startswith('<n>') and not l.startswith('<h>')]
            if hd in('Responsorium breve','Responsorium'):
                x['rb']=[strip(l) for f,l in r if not l.startswith('<n>') and not l.startswith('<h>')]
            if hd and hd.startswith('Canticum:'):
                x['canant']=[strip(l) for f,l in r if l.startswith('<r>Ant')]
            if hd=='Oratio':
                x['prayer']=[strip(l) for f,l in r if not l.startswith('<')and strip(l) and strip(l)!='Orémus.']
                x['preces_fer']=any('Preces feriales' in l for f,l in r)
            if hd=='Preces': x['preces']=True
            if hd=='Responsorium ix' or hd=='Responsorium iij':
                pass
            m=re.match(r'(Lectio|Responsorium) ([ivxj]+)$',hd or '')
            if m:
                k=('L' if m.group(1)[0]=='L' else 'R')+m.group(2)
                x[k]=[strip(l) for f,l in r if not l.startswith('<h>') and not l.startswith('<n>')]
        if h=='Matutinum':
            x['TD']='Te Deum' in x['heads']; x['noct']=sum(1 for a in x['heads'] if 'Nocturn' in a)
            x['nles']=sum(1 for a in x['heads'] if a.startswith('Lectio'))
            for hd,r in S:
                if hd=='Invitatorium': x['inv']=[strip(l) for f,l in r if l.startswith('<r>Ant')][:1]
        x['all0']=any('Allelúia' in l for l in alltxt)
        x['prep']=sum('præparatióne' in l or 'præparatione' in l for l in alltxt)
        # versicles rows without head
        x['vers']=[[strip(l) for f,l in r if re.match(r'<r>[℣℟]',l)] for hd,r in S if hd is None and any(l.startswith('<r>℣') for f,l in r) and not any(re.match(r'<r>(Psalmus|Ant)',l) for f,l in r)]
        o[h]=x
    return o
if __name__=='__main__':
    A={}
    for d in days(): A[d]=facts(load(d))
    json.dump(A,open('/tmp/qc/out/rub09/facts.json','w'),ensure_ascii=False)
    print(len(A))
