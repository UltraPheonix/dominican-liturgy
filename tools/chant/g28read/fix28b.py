"""fix28b.py: the strokes that the reader laid elsewhere, read on the page (Graduale 1928)"""
W='/tmp/wt-push2/gabc/op-g28-'
def ed(f,*L):
    p=W+f+'.gabc'; s=open(p,encoding='utf-8').read()
    for a,b,*n in L:
        assert s.count(a)==(n[0] if n else 1),(f,a,s.count(a)); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('ky-I-gloria',('Je(gffd)su(d) (;) Chri','Je(gffd)su(d) (;4) Chri'))
ed('ky-I-sanctus',('(c4) San(gjHG) (;) (ef','(c4) San(gjHG) (;4) (ef'),('De(e)us(d) (;) Sá','De(e)us(d) (;1) Sá'))
ed('ky-V-gloria',('ri(de)a(e) (;) in','ri(de)a(e) (;1) in'))
ed('ky-X-gloria',('De(j)us,(ih) (;) A(i)','De(j)us,(ih) (;6) A(i)'))
ed('ky-X-sanctus',('na(dc) in(f)','na(dc) (;4) in(f)'),('na(gf) (;) in(gh)','na(gf) (;1) in(gh)'),('cél(dc/f/gh','cél(dc;f/gh'))
ed('teresia-al',('o(fe/fgf/fe) ser','o(fe/fgf/fe) (;) ser'))
ed('ky-III-agnus',('lis(d) (;) pec(eg)','lis(d) (;1) pec(eg)'),('ré(hjIHG)re(h) (;) no','ré(hjIHG)re(h) (;4) no'))
ed('ky-IV-kyrie',('ste,(gfh) (;) (fh','ste,(gfh) (;3) (fh'),('ri(fe)e,(e) (;) (eg','ri(fe)e,(e) (;4) (eg'))
ed('ky-VI-ite',('(;)','(;4)',4))
ed('ky-X-ite',('te,(h) (;) (iv','te,(h) (;6) (iv'),('o(h) (;) (iv','o(h) (;6) (iv'))
ed('c44cor-in',('ti(g)æ(g) (;) cor','ti(g)æ(g) (;3) cor'))
ed('pent0s-al5',('rum:(e) (;) (fhg','rum:(e) (;4) (fhg'),('lis(e) (;) (fgf','lis(e) (;4) (fgf'),('la.(gefe) (;) (fh','la.(gefe) (;4) (fh'))
print('ok')
