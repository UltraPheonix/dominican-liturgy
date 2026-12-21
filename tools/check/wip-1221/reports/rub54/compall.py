from cmp2 import *
SEPT=D.date(2027,1,23); EAS=D.date(2027,3,27); TRI=D.date(2027,5,21)
def ter_al(d):
    x=day(d)
    for hd,ls in blocks(x,'Tertia'):
        if hd.startswith('Responsorium'):
            t=' '.join(l for f,l in ls if not l.startswith('<n>'))
            return 'llelúia, allelúia' in t or 'llelúja' in t
    return None
def winner(d):
    n=d+T1
    v,l,m=orat_vesp_winner(d); w='prec' if v==l and v!=m else 'seq' if v==m and v!=l else expected(d)[0]
    return 'seq' if w=='cap' else w
SOL=('INSO','INSS','OCTSO','OCTPS','OCTCC')
def solemn(d):
    """d lies within a solemn or most solemn octave (by the feast's own date), own list from the 1924 calendar / rubrics"""
    for a,b in((D.date(2026,11,1),D.date(2026,11,8)),(D.date(2026,12,8),D.date(2026,12,15)),(D.date(2027,5,27),D.date(2027,6,3)),(D.date(2027,6,4),D.date(2027,6,11)),(D.date(2027,6,29),D.date(2027,7,6)),(D.date(2027,8,4),D.date(2027,8,11)),(D.date(2027,8,15),D.date(2027,8,22)),(D.date(2027,10,3),D.date(2027,10,10)),(D.date(2027,11,1),D.date(2027,11,8)),(D.date(2027,12,8),D.date(2027,12,15))):
        if a<=d<=b: return True
    return False
if __name__=='__main__':
    out=[]; ok=0
    for d in dates():
        x=day(d); n=d+T1
        if x.src!='b24a': continue
        if n<=D.date(2027,12,31) and day(n).src=='b24a': w=winner(d)
        else: w='?'
        who=d if w=='prec' else n if w=='seq' else d
        o=comp(x); rb=o.get('Responsorium breve') or o.get('Responsorium') or []
        site='llel' in rb[0] if rb else None
        c=cls(who) if day(who).src else '?'
        rank=c in('TD','TD1','TD2') or (solemn(who) and not c.startswith('SUN')) or c=='OCT3L'
        if SEPT<=d<=EAS: exp=False; why='Sept-Easter'
        elif D.date(2027,3,28)<=d<=TRI: exp=True; why='Paschal'
        elif (d.month,d.day)>=(12,24) or (d.month,d.day)<=(1,13): exp=None; why='Christmas (settled)'
        else: exp=rank; why=c+(' in solemn octave' if solemn(who) else '')
        t=ter_al(who)
        if exp is not None and why[:4] not in('Sept','Pasc') and t is not None and t!=exp: print('TERCE differs',d,w,who,c,t,exp)
        r=re.sub('<.*?>','',rb[0])[3:30] if rb else 'none'
        if exp is not None and site is not None and site!=exp: out.append((d,w,day(who).title,why,r,site))
        else: ok+=1
    for q in out: print(q[0],q[0].strftime('%a'),q[1],q[2][:44],'|',q[3],'|',q[4],'| site',q[5])
    print(len(out),'wrong;',ok,'ok/skipped')
    import csv
    with open('compline_alleluia.tsv','w') as f:
        f.write('date\tweekday\tVespers of\tOffice\tclass\n')
        for q in out: f.write('\t'.join([str(q[0]),q[0].strftime('%a'),'II Vesp. of the day' if q[1]=='prec' else 'I Vesp. of the next day',q[2],q[3]])+'\n')
