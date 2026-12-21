from mcomm import *
from vmodel3 import *
FAMS={'CONF':{'v1':'confessor domini','v2':'similabo eum viro','l':'euge serve bone'},
'MART':{'v1':'hic est vere martyr','v2':'iste est qui pro lege','l':'qui vult venire post'},
'MMS':{'v1':'gaudent in caelis','v2':'absterget deus','l':'isti sunt sancti qui pro'},
'VIRG':{'v1':'ista est virgo sapiens','v2':'accinxit fortitudine','l':'veni electa mea'},
'NV':{'v1':'veni electa mea','v2':'accinxit fortitudine','l':'manum suam aperuit'}}
A['MART']['Lv1']=[('Iste est qui','Gloria et honore'),('','Posuisti Domine super'),('','Magna est gloria')]
def fam_of(t,h,v=''):
    r=[]
    for f,s in FAMS.items():
        for k,i in s.items():
            if (h=='Laudes')==(k=='l') and t.startswith(i): r.append((f,k))
    # list ants
    for f in A:
        for L in(['Ll'] if h=='Laudes' else ['Lv1','Lv2']):
            for n,(a,vv) in enumerate(A[f][L]):
                if a and t.startswith(nk(a)): r.append((f,L+str(n+1)))
    return r
def st(hd):
    s=re.sub(r'^Memoria (de )?','',hd); s=nk(s); return s
def main_ant(x,h):
    for hd,ls in blocks(x,h):
        if hd.startswith('Canticum: '+('Benedictus' if h=='Laudes' else 'Magnificat')):
            for f,l in ls:
                if l.startswith('<r>Ant.'): return nk(l).replace('ant ','',1)
    return ''
if __name__=='__main__':
    al=[d for d in dates()]
    mem={}
    for d in al:
        x=day(d)
        if x.src!='b24a': continue
        for h in('Laudes','Vespera'): mem[(d,h)]=[(hd,nk(a[0]).replace('ant ','',1) if a else '',nk(v[0]).replace('v ','',1) if v else '') for hd,a,v,r,c,ls in memo(x,h)]
    def key(s): return ' '.join(s.split()[:3])
    for d in al:
        if (d,'Laudes') not in mem: continue
        x=day(d)
        for h in('Laudes','Vespera'):
            m=main_ant(x,h); mf=fam_of(m,h); off=''
            if mf: off=mf[0][0]
            rows=[]
            for hd,a,v in mem[(d,h)]:
                f=fam_of(a,h)
                if not f: continue
                s=st(hd); w=''
                if h=='Vespera':
                    nx=d+D.timedelta(1)
                    ismor=any(key(st(q[0]))==key(s) for q in mem.get((d,'Laudes'),[])) or key(nk(x.title))==key(s) or key(s) in nk(x.title)
                    isnx=(nx,'Laudes') in mem and (any(key(st(q[0]))==key(s) for q in mem[(nx,'Laudes')]) or key(s) in nk(day(nx).title))
                    w='v2' if ismor else 'v1' if isnx else '?'
                rows.append((hd[8:45],w,f,a[:28],v[:22]))
            # report natural mismatches
            fs=[set(q[0] for q in r[2]) for r in rows]
            for i,r in enumerate(rows):
                F=r[2][0][0]
                same=[j for j,r2 in enumerate(rows) if any(q[0]==F for q in r2[2]) or (F in('VIRG','NV') and any(q[0] in('VIRG','NV') for q in r2[2]))]
                offsame=off==F or (off in('VIRG','NV') and F in('VIRG','NV'))
                nat=None
                if h=='Vespera' and r[1] in('v1','v2'):
                    nat=any(q[1]==r[1] for q in r[2])
                if offsame or len(same)>1:
                    print('LIST ',d,h[:4],'office:',off if offsame else '-', m[:22] if offsame else '',' #%d/%d'%(same.index(i)+1,len(same)),r[0],r[1],'|',r[3],'|',r[4])
                elif nat is False: print('NATUR',d,h[:4],r)
