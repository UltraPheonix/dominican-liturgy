"""fix28c.py: small (liquescent) notes and three wrong notes, read enlarged on the page of the Graduale 1928"""
W='/tmp/wt-push2/gabc/op-g28-'
def ed(f,*L):
    p=W+f+'.gabc'; s=open(p,encoding='utf-8').read()
    for a,b,*n in L:
        assert s.count(a)==(n[0] if n else 1),(f,a,s.count(a)); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('purcordis-in',('a(iwki)','a(iyki)'))
ed('ky-IX-gloria',('Lau(ghj)','Lau(ghj~)'),('in(fe) ter','in(fd~) ter'),('tol(fg)lis','tol(fg~)lis',2),('ram(ji)','ram(ji~)'))
ed('resp-praefatio-ferialis',('Sur(fh~)','Sur(fh>)'))
ed('angeli-in',('in(fe/ed)','in(fe/ed~)'))
ed('bertrand-in',('ver(ed)','ver(ed~)'),('con(ed)','con(ed~)'))
ed('ky-IX-agnus',('/dwe)','/de~)',3)); ed('ky-IX-sanctus',('et(dwe)','et(de~)'),('Sanc(g/gf)','Sanc(g/gf~)'))
ed('ky-X-agnus',('tol(fd)','tol(fd~)',2)); ed('ky-X-sanctus',('Sanc(fe)','Sanc(fe~)'),('sán(fe)','sán(fe~)'),('et(jwk)','et(jk~)'))
ed('raphael-co',('in(fh/ih)','in(fh/ih~)'))
print('ok')
