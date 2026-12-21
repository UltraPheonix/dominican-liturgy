import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from load import *
SK=re.compile(r'Jube d|<r>Benedictio|^Tu autem|Deo grátias|^Glória Patri, et Fílio|^Sicut erat|Et ne nos|Sed líbera nos|Post ℣. dicto Pater|Pater noster, secreto|Dómine lábia|Et os meum|Deus in adjut|Dómine ad adjuv|^Allelúia\.$|A Septuagesima vero usque|Dóminus vobíscum|Et cum spíritu|Orémus|^<r>℟\.</r> Amen')
DR=re.compile(r'Ante |^Incipit|Pater|Confit|Conclus|Post Hor|Salve|Pie Pater|Martyrol|Finis|Terminat')
def cl(l,w): 
    l=re.sub(r'</?(r|n|h|b|i|sup)>','',l); l=l.replace('Ant.','A.'); return l[:w]+('…' if len(l)>w else '')
def comp(d,h,w=95,rub=170,full=False):
    D=load(d); o=[]
    for i,r in enumerate(D['h'].get(h,[])):
        L=lines(txt(D,r[0])); hd=head(L) or ''
        if not full and hd and DR.search(hd) and not re.search('Hymn|Noct|Lect|Resp|Mem|Anti',hd): o.append('{%s}'%hd); continue
        s=[]
        hy=[]
        for f,l in L:
            if l.startswith('<h>'): s.append('■'+cl(l,60)); continue
            if '⟨' in l and '<n>' in l and not full: continue
            if '<br>' in l:
                hy.append(re.sub(r'\s*<br>\s*',' / ',l)); continue
            if SK.search(l) and not full: continue
            if not l.strip(): continue
            m=re.match(r'§(\d+)\.L(.*)',l)
            if l.startswith('§'): continue
            if '<n>' in l: s.append('«%s%s»'%(f and f+':',cl(l,rub))); continue
            s.append((f and '('+f+')')+cl(l,w))
        if hy:
            s.append('HY['+str(len(hy))+']: '+hy[0][:60]+' … '+' // '.join(x[:70] for x in hy[-2:]))
        if s: o.append('[%d] '%i+' | '.join(s))
    return '\n'.join(o)
if __name__=='__main__':
    d=sys.argv[1]; hs=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else H
    w=int(sys.argv[3]) if len(sys.argv)>3 else 95
    print('=====',d,title(load(d)))
    for h in hs: print('###',h); print(comp(d,h,w))
