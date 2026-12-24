import re,sys,json
sys.path.insert(0,'/tmp/qc/w50'); sys.argv=['x']
import realign as RA
W='/tmp/wt-push2/data/chant/op/'
def liq(s): return re.sub('([a-m])~([a-m])',lambda m:m[2]+m[1]+'~' if m[2]>m[1] else m[0],s)
OKS='Ta1-169 Ta1-267 Ta1-328 Ta1-39 Ta1-701 Ta1-703 Ta1-780 Ta1-83 Ta2a-728 Ta2a-766 Ta2a-778 Ta2b-569 Ta3-131 Ta3-248 Ta3-286 Ta3-343 Ta3-502 Ta3-67 Ta3-775 Ta3-848 Ta3-946 Ta4-1014 Ta4-169 Ta4-72 Ta3-109 Ta1-305 Ta3-959'.split()
SW={ # set by hand from the page: the whole score
'Ta3-305':"(c4) Dó(f)mi(f)num(fg) qui(g) fe(gf)cit(g) nos,(gh) (::) ve(h)ní(f)te(gh) a(gf)do(g)ré(g)mus.(f) (::)",
'Ta1-352':"(c4) Dó(g)mi(g)ne(g) (::) ab(h)stra(h)xí(g)sti(gf) (;) ab(fh) ín(jIH)fe(j)ris(i) (;) á(hfgh)ni(h)mam(h) me(g)am.(g) (::)",
'Ta1-394':"(c4) Si(h)tí(fg)vit(g) (::) á(g)ni(g)ma(g) me(h)a(g) (;) ad(h) De(g)um(f) vi(gh)vum:(h) (:) quan(j)do(j) vé(jIH)ni(g)am(g) (;) et(g) ap(g)pa(g)ré(fe)bo(f) (;) an(d)te(ef) fá(gh)ci(h)em(h) Dó(g)mi(g)ni?(g) (::)",
'Ta1-498':"(c3) In(ig)clí(i)na,(ji) (::) Dó(hi)mi(i)ne,(i) (;) au(i)rem(g) tu(h)am(g) mi(e)hi,(e) (:) et(h) ex(h)áu(fh)di(gf) (;) ver(ef)ba(gf) me(e)a.(e) (::)",
'Ta2b-621':"(c4) Cæ(dc)lé(def)stis(ed) (::) ex(efg)ér(efED)ci(c)tus(d) (;) Re(e)gem(ghg) ad(fED)o(c)ré(def)mus:(ed) (::) Et(h) pro(gh) pal(jk)ma(k) (;) Mí(jIH)li(g)tis(ijh) e(gh)jus(h) (;) ju(dfgh)bi(fED)lé(cd)mus,(d) (::) al(gf~)le(hghd/fEDd)lú(dc~)ia.(d) (::)",
'Ta2b-70':"(f3) Chri(e)stus(fg) (::) re(gf)súr(fh/hg~)gens(f) (;) ex(fjji) mór(gfh)tu(feg)is(g) (;) jam(fjji/kxjkJIj) (;) non(gfh) mó(fe)ri(fh)tur,(ghiGFhFEf) (:) mors(f) il(ghi)li(ig) (;) ul(hiGFh/hg~)tra(g) (;) non(efg) do(gf)mi(h)ná(gf)bi(fgf)tur:(f) *(:) Quod(fghi) e(ihjhi)nim(ig)(;)(hiGFh) vi(hg)vit,(g) (;) vi(efg)vit(fh) De(gf)o,(f) (:) al(fghi)le(ihjhig)(;)(hiGFh)lú(hg~)ia,(g) (;) al(efg)le(fh)lú(gf~)ia.(f) (::)",
'Ta3-450':"(c3) De(h)us(h) me(h)us(hGF) (::) é(gh)ri(f)pe(de) me(e) (;) de(hi) ma(h)nu(hghih) (;) pec(f)ca(de)tó(e)ris.(e) (::)",
'Ta3-47':"(c4) Ló(dc)que(e)re(f) (::) Dó(gff)mi(d)ne,(dc) (;) qui(fh)a(ixhghih) (;) au(hGFE/fgfg)dit(gf) (;) ser(g)vus(fe) tu(d)us.(d) (::)",
'Ta3-736':"(f3) Be(h)á(h)ti(h) (::) om(hg)nes(f) (;) qui(gh) ti(g)ment(fe) Dó(fgg)mi(f)num.(f) (::)",
'Ta3-846':"(c4) Ec(d)ce(dfd) ve(f)nit(egff/ded) (::) ad(f) tem(dfe)plum(f) (;) sánc(g)tum(fd) su(efgFEf)um(ded) (;) Do(d)mi(dh)ná(h)tor(g) Dó(efgFEfe)mi(d)nus:(fdefe) *(::) Gau(c)de(df) et(f) læ(f)tá(f)re(fED) (;) Si(dgfghgh)on,(hg) (;) oc(c)cúr(df)rens(efED) De(fg)o(g)(;)(ixfghighg) (;) tu(egff)o.(fe) (::)",
'Ta4-1075':"(c4) Re(cd)gem(d) re(defd)gum(dc) (::) Dó(df)mi(e)num,(fdeddc) (;) ve(cd)ní(defd)te,(dc) ad(d)o(fe)ré(fgFE)mus:(e) (::) Qui(g)a(gh) i(ixhigh)pse(fe) est(e) (;) co(efg)ró(fED)na(d)(;)(efdeddc) (;) sanc(fe~)tó(dggf)rum(ed) óm(efd)ni(c)um.(cd) (::)",
'Ta4-997':"(f3) Ap(h)pre(h)hén(hg)dit(f) (::) Pi(f)lá(e)tus(f) Je(h)sum,(hiih) (;) et(fe) fla(c)gel(ef)lá(f)vit.(f) (::)",
'Ta4-998':"(c3) Cru(eh)cis(fe) (::) im(d)pé(ef)ri(fe)um(e) (;) su(g)per(h) hú(i)me(h)rum(fh) e(h)jus:(g) (:) re(h)gná(hih)vit(hgh) (;) a(f) li(hf)gno(gf) De(e)us.(e) (::)",
'Ta3-215':"(c4) In(g) ca(g)ri(g)tá(gj)te(h) per(gf~)pé(gh)tu(h)a(g) (::) di(g)lé(h)xit(g) nos(gh) De(f)us,(f) (;) í(g)de(f)o(g) ex(h)al(j)tá(k)tus(i) a(j) ter(hg)ra,(g) (;) at(g)trá(g)xit(fe~) nos(d) (;) ad(ef) Cor(gf~) su(gh)um,(h) mí(g)se(fg)rans.(g) (::)",
'Ta3-220':"(c4) I(defd~)gnem(d) (::) ve(de)ni(d) mít(d)te(c)re(d) in(fe) ter(de)ram,(ddc) (;) et(fgh) quid(hghih) vo(hGFEfgfg)lo(gf) (;) ni(f)si(f) ut(ef) ac(g)cen(fe)dá(d)tur?(d) (::)",
'Ta3-231':"(c4) Fac(ghj)ta(h) sunt(gf~) e(gh)nim(h) hæc(g) (::) ut(f) Scri(h)ptú(j)ra(j) im(j)ple(j)ré(jkj)tur(jij) quæ(hji) di(g)cit:(g) (;) Vi(g)dé(fe)bunt(d) in(ef) quem(gf~) trans(gh)fi(h)xé(g)runt.(g) (::)",
'Ta3-221':"(c4) Cor(cdf/ef) Je(e)su,(efgfeefded) (::) a(d)mó(dfe)re(fg) nos(gh)tri(g) vul(g)ne(f)rá(ghGF)tum,(efEDd) (:) ve(c)ní(cdef)te,(ed) ad(dfe)o(fg)ré(ghGFg)mus.(fe) (::)",
'Ta3-211':"(c4) Ex(f) al(gh)tá(f)ri(f) (::) tu(f)o,(d) Dó(cdf)mi(f)ne,(f) (;) Chri(ixfgihij)stum(iHGF) sú(gh)mi(g)mus,(f) (;) in(fhj) quem(j) cor(ixkJI) et(j) ca(ixih)ro(gf) nos(fe)tra(dc) (;) ex(gfghGF)súl(ef)tant.(f) (::)",
'Ta3-374':"(c3) Cla(g)ma(h)vé(ihij)runt(i) (::) ju(ih)sti,(f) (;) et(h) Dó(g)mi(f)nus(e) (;) ex(f)au(eDe)dí(f)vit(f) e(e)os.(e) (::)",
'Ta3-962':"(f3) Bo(ff)num(e) (::) cer(f)tá(gh)men(i) cer(hg)tá(f)vi,(fe) (:) cur(h)sum(i) con(j)sum(i)má(hi)vi,(h) (;) fi(hi)dem(g) ser(hg)vá(f)vi.(f) (::)",
}
RP={ # places set from the page: old, new
'Ta1-194':[('ante(h/i)','an(h)te(i)'),('no(h)ster','nos(h)ter'),('na(ef)sci','nas(ef)ci')],
'Ta2b-187':[('Christum(fg/f)','Chri(fg)stum(f)'),('ihjIHGhf) (;)','ihjIHG/hf) (::)'),('cæ(h)lum:(gf) (:)','cæ(h)lum:(gf) (::)')],
'Ta2b-930':[('e(g)ius(g) <i>,</i>(;) alle(hi/h)lú(g)ia.(g) (::)','e(g)ius,(gFD) al(fe~)le(fg)lú(g)ia.(g) (::)')],
'Ta2b-936':[('Adi(f)u(f)vá(f)bit','Ad(f)iu(f)vá(f)bit')],
'Ta1-163':[('Dó(hi)mi(h)ni(h) ap','Dó(hi)mi(h)ni(h) (;) ap'),('eius,(hi/h) et','e(hi)ius,(h) (;) et')],
'Ta3-399':[('noster,(gh/hg)','nos(gh)ter,(hg)'),('Et(g/f) magna(gh) virtus(gFD/fg)','Et(g) ma(f)gna(gh) vir(gFD)tus(fg)'),('Et(g/f) magna(gh) vir','Et(g) ma(f)gna(gh) vir'),('ius.(ixhi) Glóri(h)a.(h) (::) a.(f) Magnus.(f)','Gló(ixhi)ri(h)a.(h) (::) Ma(f)gnus.(f)'),('e(gh)iusnon(g/g) est(f/g) nú(gh)merus.(hg)','e(gh)ius(g) non(g) est(f) nú(g)me(gh)rus.(hg)')],
'Ta4-165':[('sum(h/ihij) Christum,(ij/ji)','sum(h) Chri(ihij/ij)stum,(ji)'),('gem(ih/hijhhg) regum:(efghefeed)','gem(ih) re(hijhhg)gum:(efghefeed)')],
'Ta1-703':[('i(g)nar(f)dés(g)ci(fe)te','in(g)ar(f)dés(g)ci(fe)te')],'Ta2a-736':[('rábat(f/df/ggh/fe)','rá(fdf/ggh)bat(fe)')],'Ta2b-598':[('pone(f/ed)','po(f)ne(ed)')],
'Ta3-67':[('se(ghg) dens','se(ghg)dens')],'Ta1-334':[('mi(j)nus(j) in(j)','mi(j)nus(j) (;) in(j)')],
'Ta1-429':[('adi(f)u(e)tó','ad(f)iu(e)tó')],'Ta1-475':[('Adi(f)u(g)tó','Ad(f)iu(g)tó')],'Ta1-510':[('adi(i)u(hf)ván','ad(i)iu(hf)ván')],'Ta1-617':[('adi(d)ú(fe)tor','ad(d)iú(fe)tor')],
'Ta1-654':[('Adi(i)úvit(i/g)','Ad(i)iú(i)vit(g)')],'Ta2a-772':[('cóni(f)u(e)gem','cón(f)iu(e)gem')],'Ta2a-101':[('subi(f)e(g)cí','sub(f)ie(g)cí')],
'Ta1-1074':[('co(h)ram(h/h) Dómi(h)no(h)','co(h)ram(h) Dó(h)mi(h)no(h)')],'Ta2b-42':[('solú(hg/j)tis','so(hg)lú(j)tis'),('Pa(h)tre et(hih)','Pa(h)tre et(hih)')],
}
def words(s): 
    s=re.sub(r'<sp>.?(ae|æ).?</sp>','æ',s); s=re.sub(r'<[^>]*>[^<]*</[^>]*>|\([^)]*\)|[^A-Za-zÀ-ÿǽǼæœœ́ ]','',s); return re.sub(' +',' ',s).strip()
def realigned(i,b):
    hold=[]
    def keep(m): hold.append(m[0]); return ''
    parts=re.split(r'(\(::\))',b); out=''
    for p in parts:
        if p=='(::)': out+=p+' '; continue
        m=re.match(r'\s*((?:\([cf]b?\d\)\s*)?)((?:<i>[^<]*</i>\(\))?\s*)(.*)$',p,re.S); clef,num,rest=m.groups()
        if not rest.strip(): out+=clef+num+rest; continue
        r,ok=RA.realign(rest); 
        if not ok: print('   not ok',i,rest[:80])
        out+=clef+num+r.strip()+' '
    out=re.sub(r'([a-zà-ÿæœǽ])\(([^)]*)\) \(([;:]+)\),',r'\1,(\2) (\3) ',out); out=re.sub(r'([a-zà-ÿæœǽ])\(([^)]*)\)([,;:])([a-zA-Zà-ÿ])',r'\1\3(\2) \4',out)
    return re.sub(' +',' ',out).strip()
if __name__=='__main__':
    n=0; CH=[]
    import glob,os
    for f in sorted(glob.glob(W+'Ta*.gabc')):
        i=os.path.basename(f)[:-5]; s=open(f,encoding='utf-8').read(); k=s.find('%%'); h,b=(s[:k+2]+'\n',s[k+2:]) if k>=0 else ('',s); o=b.strip().replace('\n',' '); b=o
        if i in OKS: b=realigned(i,b)
        if i in SW: b=SW[i]
        for a,c in RP.get(i,[]):
            assert b.count(a)>=1,(i,a); b=b.replace(a,c)
        if i=='Ta3-131': assert 'es(e)tis,(e)' in b,b; b=b.replace('es(e)tis,(e)','es(d)tis,(d)')
        if i=='Ta1-305': assert 'tra(de)dá(e)bit' in b,b; b=b.replace('tra(de)dá(e)bit','tar(de)dá(e)bit')
        if i=='Ta3-959': b=b.replace('Chris(j)te(j)','Chri(j)ste(i)').replace('san(i)ctæ(h)','sanc(i)tæ(h)')
        if i=='Ta2a-766': b=b.replace('no(ef)men(f)','no(ef)men(f)')
        b=liq(b)
        if b!=o:
            n+=1; CH.append(i); w0,w1=words(o).replace(' ',''),words(b).replace(' ','')
            if w0.lower()!=w1.lower(): print(i,'WORDS',w0[:300],'|',w1[:300])
            open(f,'w',encoding='utf-8').write(h+b+'\n')
    print(n); json.dump(CH,open('/tmp/qc/w50/tachanged.json','w'))
