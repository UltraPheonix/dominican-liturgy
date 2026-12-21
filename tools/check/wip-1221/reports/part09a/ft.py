import sys,re,collections,json
sys.path.insert(0,'/tmp/qc/out/part09a')
from load import *
st=lambda l:re.sub(r'\s+',' ',re.sub('<.*?>',' ',l)).strip()
def feats(D,h):
    """ordered list of (name,value) for an Hour; choir/alone-only lines dropped; notes kept under name 'note'"""
    out=[];sec='';nl=0;nv=0
    for r in D['h'].get(h,[]):
        L=[(f,l) for f,l in lines(txt(D,r[0])) if not('c' in f or 'a' in f)]
        hd=head(L)
        if hd: sec=hd
        body=[(f,l) for f,l in L if l.strip() and not l.startswith('<h>')]
        notes=[('{%s}'%f if f else '')+st(l) for f,l in body if l.startswith('<n>')]
        T=[l for f,l in body if not l.startswith('<n>') and f not in('l','n')]
        if hd=='Invitatorium':
            a=[st(l) for l in T if l.startswith('<r>Ant')];out.append(('inv',a[0] if a else '-'))
        elif hd and hd.startswith('Hymnus'):
            s=[];cur=[]
            tx='\n'.join(l for l in [x for f,x in L if not x.startswith('<')])
            sts=[re.sub(r'\s*<br>\s*','/',x).strip() for x in re.split(r'\n\s*\n',tx) if x.strip() and x.strip()!='Amen.']
            sts=[x.replace('\n',' ') for x in sts]
            if sts: out.append(('hymn',sts[0][:40]));out.append(('hymn.ult','%s'%(sts[-1][:75])));out.append(('hymn.pen',sts[-2][:40] if len(sts)>1 else '-'))
            for l in T:
                if l.startswith('<r>℣'): out.append(('V.hymn',st(l)[:70]))
        elif any(re.match(r'<r>(Psalmus|Canticum|Symbolum)',l) for l in T) and not (hd or '').startswith('Canticum:') and hd!='Commemoratio defunctorum':
            ps=[]
            for l in T:
                m=re.match(r'<r>Psalmus (.*?)</r>',l)
                if m: ps.append(m.group(1).strip('.'));continue
                m=re.match(r'<r>((Canticum|Symbolum).{0,24})',l)
                if m: ps.append(m.group(1));continue
                if l.startswith('Glória Patri'): ps.append('+')
                if l.startswith('<r>Ant'): ps.append('«'+st(l)[5:45]+'»')
            out.append(('ps',' '.join(ps)))
        elif re.match(r'(Lectio|Responsorium [ivj])',hd or ''):
            if hd.startswith('Lectio') and hd!='Lectio':
                bl=[st(l) for l in T];b=[x for x in bl if x.startswith('Benedictio')]
                rest=[x for x in bl if not re.match('Benedictio|℟|Tu autem|℣',x)]
                out.append((hd,(b[0][12:40] if b else 'NOBEN')+' | '+' / '.join(x[:50] for x in rest[:3])))
                out.append((hd+'.end',' '.join(st(l)[:40] for l in T if re.match('Tu autem|Hæc dicit',l)) or st(T[-1])[-40:]))
            elif hd=='Lectio': out.append(('Lectio',' / '.join(st(l)[:60] for l in T)[:260]))
            else: out.append((hd,'¦'.join(st(l)[:60] for l in T)))
        elif (hd or '').startswith('Memoria'):
            a=[st(l)[5:50] for l in T if l.startswith('<r>Ant')];v=[st(l)[3:35] for l in T if l.startswith('<r>℣')]
            o=[l for l in T if not l.startswith('<')and l!='Orémus.' and len(l)>30]
            out.append(('mem',hd+' ['+(a[0] if a else 'NO ANT')+'¦'+(v[-1] if v else 'NO V')+'¦'+(o[-1][:25]+'…'+o[-1][-35:] if o else 'NO OR')+']'))
        elif hd in('Capitulum','Oratio','Responsorium breve','Responsorium','Confiteor'):
            o=[st(l) for f,l in body if not l.startswith('<n>') and f not in('l','n','s') and not re.match('Orémus|Amen',l) ]
            out.append((hd,'¦'.join((x if len(x)<75 else x[:45]+'…'+x[-28:]) for x in o)))
        elif hd and hd.startswith('Canticum:'):
            a=[st(l)[5:] for l in T if l.startswith('<r>Ant')];out.append((hd,(a[0][:70] if a else 'NO ANT')+(' ..%d'%len(a))))
        elif hd in('Incipit',):
            out.append(('Incipit','¦'.join(st(l)[:45] for l in T if not l.startswith('Glória'))))
        elif hd in('Conclusio','Salve Regina','Martyrologium','Ad Pretiosa','Commemoratio defunctorum','Ante Matutinum','Te Deum'):
            out.append((hd,'present'))
        else:
            out.append(('row:'+(hd or 'V'),'¦'.join(st(l)[:70] for l in T)[:300]))
        for n in notes: out.append(('note:'+(sec or ''),n[:230]))
    return out
def short(ds):
    ds=sorted(ds);return ','.join(x[2:] for x in ds) if len(ds)<=14 else '%d days: '%len(ds)+','.join(x[2:] for x in ds[:12])+'…'
def table(dd,h,skip=(),only=None,w=230):
    T=collections.OrderedDict()
    for d in dd:
        c=collections.Counter()
        for k,v in feats(load(d),h):
            c[k]+=1;kk='%s#%d'%(k,c[k])
            if skip and re.match(skip,k): continue
            if only and not re.match(only,k): continue
            T.setdefault(kk,collections.OrderedDict()).setdefault(v,[]).append(d)
    for k,vv in T.items():
        for v,ds in vv.items(): print(h[:4],k,'|',v[:w],'|',('ALL' if len(ds)==len(dd) else short(ds)))
SUN='2026-11-29 2026-12-06 2026-12-13 2026-12-20 2027-01-24 2027-01-31 2027-02-07 2027-02-14 2027-02-21 2027-02-28 2027-03-14 2027-03-21 2027-04-04 2027-06-20 2027-06-27 2027-09-12 2027-10-17 2027-10-31 2027-11-28 2027-12-05 2027-12-12 2027-12-19'.split()
if __name__=='__main__':
    dd=SUN if sys.argv[1]=='SUN' else sys.argv[1].split(',')
    for h in (H if sys.argv[2]=='all' else sys.argv[2].split(',')):
        table(dd,h,skip=(sys.argv[3] if len(sys.argv)>3 and sys.argv[3] else ()),only=(sys.argv[4] if len(sys.argv)>4 else None))
