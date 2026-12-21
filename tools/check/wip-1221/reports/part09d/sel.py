from facts import *
def psa(D):
    o=[];cur=None
    for L in rws(D,'M'):
        hd=head(L) or ''
        if hd.startswith(('In I','In II','In Noct')): o.append('<%s>'%hd[3:12])
        a=[strip(l)[5:33] for f,l in L if l.startswith('<r>Ant')]; p=[strip(l)[8:] for f,l in L if l.startswith('<r>Psalmus')]
        v=[strip(l)[3:30] for f,l in L if l.startswith('<r>℣')]
        if p: o.append('/'.join(p)+(':'+a[0] if a else ''))
        elif v and hd=='' : o.append('V '+v[0])
        if hd.startswith('Lectio ') and hd.split()[-1] in('j','iv','vij'):
            x=[strip(l)[:45] for f,l in L if '<n>' not in l and not l.startswith('<h>') and 'Jube' not in l and 'Benedictio' not in l and 'Amen' not in l]
            o.append('L.%s %s'%(hd.split()[-1],' ~ '.join(x[:2])))
        if hd.startswith('Responsorium ') and hd.split()[-1] in ('j','iv','vij'): o.append('R '+[strip(l)[3:35] for f,l in L if l.startswith('<r>℟')][0])
        if hd=='Invitatorium': o.append('INV '+a[0])
        if hd=='Hymnus': o.append('HY '+dox(D,'M')[0][:30])
    return ' | '.join(o)
for d in sys.argv[1].split(','):
    D=load(d); print('##',d,title(D)[:45]); print(' M:',psa(D)[:1000])
