# addflats.py : in each file, a flat in every syllable (and after every bar inside a syllable) that a printed flat still governs on its printed staff
import sys,re,os
sys.argv=['x']
src=open('ov.py').read().rsplit('run(sys.argv',1)[0].replace("    F=ImageFont","    return want,pos,crops\n    F=ImageFont",1); exec(src)
Bpos={'c4':'i','c3':'g','c2':'e','f3':'k'}
SRC=G; OUT='/tmp/qc/out/revproc/gabc/'
def do(name,pages,before='',after=''):
    import io,contextlib
    path=OUT+name+'.gabc' if os.path.exists(OUT+name+'.gabc') else SRC+name+'.gabc'
    globals()['G']=SRC
    if path.startswith(OUT): # read the corrected one
        globals()['G']=OUT
    spec=name; 
    with contextlib.redirect_stdout(io.StringIO()): 
        want,pos,crops=run('x',pages,spec)
    globals()['G']=SRC
    want=want[1:]; pos={i-1:v for i,v in pos.items()}
    raw=open(path,encoding='utf8').read(); hd,body=raw.split('%%',1)
    groups=[m for m in re.finditer(r'([^()]*)\(([^)]*)\)',body)]
    # token -> group, offset
    tk=[]
    for gi,m in enumerate(groups):
        g=m.group(2); s=re.sub(r'<[^>]*>','',m.group(1))
        if re.match(r'^[cf]b?[1-4]$',g.strip()): tk.append(('clef',g,gi,0,s)); continue
        if g.strip() in(';',':','::',',',';1',';2',';3',';4',';5',';6',"'"): tk.append(('bar',g.strip(),gi,0,s)); continue
        for u in re.finditer(r'([a-mA-M])([xy])?|(;\d?|:)',g):
            if u.group(3): tk.append(('ibar',u.group(3),gi,u.start(),s))
            elif u.group(2): tk.append(('acc',u.group(1).lower()+u.group(2),gi,u.start(),s))
            else: tk.append(('n',u.group(1).lower(),gi,u.start(),s))
    assert len(tk)==len(want),(name,len(tk),len(want))
    st=[pos[i][0] if i in pos else None for i in range(len(want))]
    nxt=None
    prev=[None]*len(st); p=None
    for i in range(len(st)):
        if st[i] is not None: p=st[i]
        prev[i]=p
    for i in range(len(st)-1,-1,-1):
        if st[i] is not None: nxt=st[i]
        elif prev[i]==nxt or prev[i] is None: st[i]=nxt
        else: st[i]=(prev[i],nxt)
    B=Bpos[tk[0][1][:2]]; printed=None; eff=None; cur=None; ins=[]; segstart=0; lastg=None; amb=[]
    for i,(k,v,gi,off,s) in enumerate(tk):
        sti=st[i]
        if isinstance(sti,tuple):
            if k=='acc': sti=sti[1]
            else: amb.append((s,v)) if (k=='n' and v==B) else None; sti=cur if cur in sti else sti[0]
        if sti!=cur: cur=sti; printed=None
        if gi!=lastg:
            lastg=gi; segstart=0
            if re.match(r'\s',groups[gi].group(1)) : eff=None
        if k=='bar': eff=None
        elif k=='ibar': eff=None; segstart=off+len(v)
        elif k=='acc' and v[0]==B: printed=v[1]; eff=v[1]
        elif k=='n' and v==B:
            want_flat=printed=='x'; is_flat=eff=='x'
            if want_flat and not is_flat: ins.append((gi,segstart,B+'x',crops[cur][4:6],s)); eff='x'
            elif not want_flat and is_flat: ins.append((gi,segstart,B+'y',crops[cur][4:6],s)); eff='y'
    nb=body
    for gi,off,t,_,_ in sorted(ins,key=lambda a:(-a[0],-a[1])):
        p=groups[gi].start(2)+off; nb=nb[:p]+t+nb[p:]
    if ins:
        c='flats: the book prints a flat once and it holds to the end of the printed staff (Regulae Cantus, p. 329), here it stands again in every syllable it governs'
        if re.search(r'commentary:',hd): hd=re.sub(r'(commentary:[^\n]*?);\n',lambda m:m.group(1)+'. '+c[0].upper()+c[1:]+';\n',hd,count=1)
        else: hd=hd.rstrip('\n')+'\ncommentary:'+c[0].upper()+c[1:]+';\n'
    open(OUT+name+'.gabc','w',encoding='utf8').write(hd+'%%'+nb)
    print('##',name,len(ins),'signs', 'AMBIGUOUS '+str(amb) if amb else ''); print('  ',' '.join('%s@%d:%d%s'%(s.strip(),st_[0],st_[1],'' if t[1]=='x' else '(y)') for _,_,t,st_,s in ins))
if __name__=='__main__':
    # bars first
    def bar(n,a,b):
        t=open(SRC+n+'.gabc',encoding='utf8').read(); assert t.count(a)==1,(n,a,t.count(a)); open(OUT+n+'.gabc','w',encoding='utf8').write(t.replace(a,b))
    bar('asp_vidi','cí(h)pi(h)o,(h) (;4) et(hg)','cí(h)pi(h)o,(h) (;3) et(hg)')
    bar('ass_felix','brant(h) (;4) tu(h)am','brant(h) (;) tu(h)am')
    bar('bmv_virgoparens','(dc!df;1efd;c!df;f!hj','(dc!df;1efd/c!df;f!hj')
    bar('ani_quando','ris(dc) (;3) ju','ris(dc) (;) ju')
    bar('ani_libera','mus,(f) (;2) mi','mus,(f) (;) mi')
    bar("bmv_recordare","i,(df) (;) ut(f!hj)","i,(df) (:) ut(f!hj)"); bar("bmv_speciosa","tes(fef) (;3) fí","tes(fef) (;) fí")
    t=open(SRC+'regina_caeli.gabc',encoding='utf8').read(); h,b=t.split('%%'); b=b.replace(';3',';4').replace(';5',';6'); open(OUT+'regina_caeli.gabc','w',encoding='utf8').write(h+'%%'+b)
    for n,p in (('regina_caeli','44:2-3,45:0-2'),('dom_ospem','74:6-7,75:0-5'),('ass_felix','77,78:0-3'),('bmv_dumesset','82:0-3'),('bmv_avemaria','82:4-6,83:0-1'),('bmv_virgoparens','83:2-8,84:0'),
                ('bmv_alma','86:0-6'),('bmv_speciosa','88:0-5'),('bmv_averegina','88:6-8,89:0-2'),('ani_nerecorderis','254:0-4'),('ani_libera','285:4-6,286,287,288:0-1')): do(n,p)
