import sys,re,collections
OLD54={'2026-11-08','2026-11-10','2026-11-22','2026-11-27','2026-11-28','2026-12-16'}
def rng(D): 
    return ' '.join(x[2:] for x in sorted(D)) if len(D)<=45 else '%d: %s ...'%(len(D),' '.join(x[2:] for x in sorted(D)[:12]))
def days(rite):
    cur=None;H={}
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if d!=cur:
            if cur: yield cur,H
            cur=d;H={}
        H.setdefault(h,{}).setdefault(int(i),[]).append((f,re.sub(r'</?[rn]>',' ',x).strip()))
    yield cur,H
R=collections.defaultdict(lambda:collections.defaultdict(set))
def rec(rite,test,res,d): R[(rite,test)][res].add(d)
for rite in('1954','1909'):
    for d,H in days(rite):
        if rite=='1954' and d in OLD54: continue
        for h,cells in H.items():
            seq=[(i,f,re.sub(r'\s+',' ',x)) for i in sorted(cells) for f,x in cells[i]]
            notes=[x for i,f,x in seq if '⟨' in x]
            for k,(i,f,x) in enumerate(seq):
                prev=[y for _,_,y in seq[max(0,k-4):k]]
                m=re.match(r'Psalmus (\d+)',x)
                if m:
                    n=m.group(1)
                    if n in('112','110'): rec(rite,'Ps%s 749 @%s'%(n,h[:4]),'note' if any('⟨749⟩' in y for y in prev) else 'NONE',d)
                    if n=='116': rec(rite,'Ps116 652 @%s'%h[:4],'note' if any('stant omnes. ⟨652⟩' in y for y in prev) else 'NONE',d)
                    if n in('148','149','150'): rec(rite,'Ps%s @%s'%(n,h[:4]),'note' if any('stant omnes. ⟨652⟩' in y for y in prev) else 'NONE',d)
                if re.match(r'Canticum trium Puer',x): rec(rite,'Benedicite @%s'%h[:4],'note' if any('penultimum' in y for y in prev) else 'NONE',d)
                if '<br>' in x or re.search('hymn',x,re.I):
                    y=re.sub(r'<br>',' ',x)
                    for w in ('Veni,? Cre[aá]tor','Tantum ergo','O Crux,? ave','Ave,? maris stella','Adsumus et nos','S[aá]nguine merc[aá]tus','Te ador[aá]ntes f[aá]muli'):
                        if re.search(w,y,re.I) and not y.startswith('<') and '⟨' not in y:
                            hn=[z for z in notes if '⟨770⟩' in z and 'Te ergo' not in z]; rec(rite,'hymn "%s" @%s'%(w,h[:4]),(hn[0][33:75] if hn else 'NONE'),d)
                if x=='<h>Lectio j</h>' : pass
            txt='\n'.join(x for _,_,x in seq)
            # gospel at matins
            if h=='Matutinum':
                g=any(re.match(r'L[eé]ctio sancti Evang',x) for _,_,x in seq) ; g2=any(re.match(r'(In illo t[eé]mpore|L[eé]ctio (s\.|S\.|sancti) Ev|Sequ[eé]ntia|Homil[ií]a)',x) for _,_,x in seq); n=any('⟨665c⟩' in x for x in notes)
                rec(rite,'Mat gospel','title=%s homily/illo=%s note=%s'%(g,g2,n),d)
                rec(rite,'Mat TeDeum','h=%s note=%s'%('<h>Te Deum' in txt or 'Canticum Te Deum' in txt,any('Te ergo' in x for x in notes)),d)
                rec(rite,'Mat Pater notes n=',str(sum('⟨665⟩' in x for x in notes))+' of lectio groups '+str(sum(bool(re.match(r'<h>Lectio (j|iv|vij)<',x)) for _,_,x in seq)),d)
            if h in('Matutinum','Laudes','Vespera','Completorium'):
                n=any('⟨664⟩' in x for x in notes); rec(rite,'664 @'+h[:4],str(n),d)
            if h in('Laudes','Vespera'):
                hm='<h>Memoria' in txt or '<h>Commemoratio' in txt; rec(rite,'Memoriae @'+h[:4],'head=%s note=%s'%(hm,any('memorias' in x for x in notes)),d)
            kc=sum(bool(re.search(r'K[yý]rie,? el[eé]ison',x)) and '⟨' not in x for _,_,x in seq); kn=sum('Kýrie, eléison, et chorus' in x for x in notes)
            pn=sum(bool(re.search(r'⟨67[234]⟩',x)) and 'Cantor' not in x for x in notes)
            if kc and h not in('Matutinum',): rec(rite,'Kyrie @'+h[:4],'K lines %d cantor-note %d bow-note %d'%(kc,kn,pn),d)
            rec(rite,'Benedicamus @'+h[:4],'line=%s note=%s'%(any(re.match(r'℣\. Benedic[aá]mus D',x) for _,_,x in seq),any('⟨668⟩' in x for x in notes)),d)
            rec(rite,'Fidelium @'+h[:4],'line=%s note=%s'%(any(re.match(r'℣\. Fid[eé]lium [aá]n',x) for _,_,x in seq),any('⟨669⟩' in x for x in notes)),d)
            rec(rite,'collect @'+h[:4],'note=%s'%any(re.search('⟨(667b|783)⟩',x) and 'memorias' not in x for x in notes),d)
            # Gloria Patri absent
for (rite,t),v in sorted(R.items(),key=lambda x:(x[0][1],x[0][0])):
    print(rite,t); 
    for r,D in sorted(v.items(),key=lambda x:-len(x[1])): print('     ',r,len(D),'' if len(D)>330 else rng(D))
