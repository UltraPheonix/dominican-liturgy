from mat import *
def ptuple(x,h):
    o=[]
    for r in x.h[h]:
        L=[l for f,l in lines(r)]
        for l in L:
            m=re.match(r'<r>(Psalmus|Canticum|Cant\.)(.*?)</r>',l)
            if m:
                t=re.sub(r'\s+',' ',(m.group(1)[:1]+m.group(2)).strip()); o.append(t.replace('P ','').strip())
    return tuple(o)
FEST=re.compile(r'Apost|Evangel|Michael|Angelor|Gabriel|Raphael|Joannis Bapt|S\. Joseph Sp|Solemnitas S\. Jos|Sponsi|S\. Petri$|ad Vincula')
def festive(d):
    x=day(d); c=cls(d); t=x.title
    if c in('TD1','TD2'): return True
    if 'Salle' in t or 'Calas' in t: return False
    if c in('TD','D','SD','S') and (LORD.search(t) or FEST.search(t) or (BVM.search(t) and not re.search('Fundatorum',t))): return True
    if c in('OCTPR','OCTPS','OCTCC','INPR','INSS') : return True
    if 'Pascha' in t or 'Pentec' in t and c.startswith('IN'): return True
    if c in('VIGP',): return True
    if c=='SUN' and re.search('infra Octavam (Nativ|Asc|Corp|SS)',t): return True
    return False
if __name__=='__main__':
    for h in('Laudes','Tertia','Sexta','Nona','Completorium'):
        g=defaultdict(list)
        for d in dates():
            if day(d).src!='b24a': continue
            f=festive(d); 
            g[(('FEST' if f else d.strftime('%a')),ptuple(day(d),h))].append(d)
        print('=====',h)
        for k,v in sorted(g.items(),key=lambda q:(q[0][0],-len(q[1]))): print(k[0],len(v),k[1],[f'{str(q)[2:]} {cls(q)}' for q in v[:5]] if len(v)<9 else '')
