"""ta_check.py: the notes of a score against the chant reader's reading of the page of the Antiphonary of 1862 (needs /tmp/r3/m2). NEW: scores copied from the page on 22 Dec 2026."""
import json,re,difflib,sys
NEW={ # transcribed from the page image; book, pdf
'Ta3-226':('33',1215,"(c3) Stans(igij) Ie(i)sus(ijji) (::) cla(g)má(hi)bat(g) di(e)cens:(e) (;) Si(e) quis(g) si(ef)tit,(f) (;) vé(g)ni(hi)at(i) ad(hhf~) me(ghi) et(g) bi(e)bat.(e) (::)"),
'Ta3-278':('2',820,"(c4) Ne(h)quán(fg)do(g) (::) rá(h)pi(g)at(g) ut(g) le(h)o(g) (;) á(h)ni(g)mam(f) me(gh)am,(h) (:) dum(h) non(j) est(ji) qui(hg) ré(hih)di(g)mat,(g) (;) ne(g)que(g) qui(f) sal(gh)vum(h) fá(g)ci(g)at.(g) (::)"),
'Ta3-935':('2',417,"(c3) Pó(i)su(i)it(i) (::) os(g) me(i)um(ji) Dó(hi)mi(i)nus(i) (;) qua(i)si(i) glá(i)di(g)um(hi) a(hg)cú(e)tum:(e) (:) sub(h) um(h)bra(h) ma(h)nus(f) su(h)æ(gf) (;) pro(ef)té(g)xit(f) me.(e) (::)"),
'Ta3-952':('2',442,"(c4) Tu(h) es(hf) vas(gh) (::) e(h)le(h)cti(g)ó(h)nis,(g) (;) san(g)cte(hj) Pau(j)le(ji) A(hg)pó(hg)sto(f)le,(g) (:) præ(j)di(j)cá(ji)tor(h) ve(ji)ri(hg)tá(h)tis(g) (;) in(g) u(e)ni(f)vér(gh)so(h) mun(g)do.(g) (::)"),
'Ta4-803':('2',497,"(c3) Be(e)á(eh)tus(f) (::) Lau(e)rén(fvED)ti(e)us(ef) di(e)xit:(e) (:) Me(e)a(ghi) nox(i) (;) ob(i)scú(j)rum(i) non(h) ha(gfge)bet,(e) (:) sed(e) ó(ge)mni(f)a(f) (;) in(gh) lu(ivHF)ce(g) cla(f)ré(e)scunt.(e) (::)"),
'Ta4-1079':('2',657,"(c4) Dó(fgh)mi(h)nus(h) (::) San(h)ctis(g) su(h)is(ghg) (;) no(e)tam(f) fe(g)cit(e) vi(gh)am(fe) vi(d)tæ,(d) (:) et(g) ad(g)im(e)plé(gh)vit(fe) e(df)os(fc) (;) læ(dc)tí(fgh)ti(h)a(ghg) (;) cum(ef) vul(g)tu(fe) su(d)o.(d) (::)"),
'Ta3-487':('1',391,"(c4) Ab(d) in(d)sur(d)gén(f)ti(g)bus(f) in(g) me,(h) (::) lí(ixi)be(h)ra(g) me,(g) Dó(hf)mi(e)ne:(d) (;) qui(g)a(e) oc(g)cu(h)pa(g)vé(fg)runt(f) (;) á(fg)ni(e)mam(fe) me(d)am.(d) (::)"),
'Ta4-109':('2',440,"(c4) Sci(h)o(hg) (::) cu(h)i(hf) cré(ghf)di(e)di,(d) (:) et(ef) cer(g)tus(fe) sum,(d) (;) qui(f)a(g) po(h)tens(g) est(f) (;) de(f)pó(fg)si(f)tum(f) me(fg)um(f) (;) ser(f)vá(fe)re(c) (;) in(ef) il(g)lum(f) di(fe)em,(dc) (;) iu(d)stus(efe) iu(d)dex.(d) (::)"),
'Ta3-947':('2',415,None),'Ta3-526':('1',298,None),'Ta4-942':('2',579,None),'Ta2a-735':('1',566,None)}
def seq(g):
    g=re.sub(r'<[^>]+>','',g); out=''
    for m in re.findall(r'\(([^)]*)\)',g):
        if re.match(r'^[cf]\d$',m) or re.match(r'^[:;,]',m): continue
        m=m.replace('ixi','i').replace('ix',''); out+=''.join(c.lower() for c in m if c.lower() in 'abcdefghijkl' )
    return out
if __name__=='__main__':
    L='defghijklm'
    for i,(b,p,g) in NEW.items():
        if g is None: g=open('/tmp/wt-push2/data/chant/op/%s.gabc'%i).read().split('%%')[-1]
        s=seq(g)
        if b=='33': print(i,'1933',len(s)); continue
        d=json.load(open('/tmp/r3/m2/r%s_%04d.json'%(b,p))); t=''; 
        for st in d: t+=''.join((L[h['r']] if h['r']>=0 else 'cba'[-h['r']-1]) for h in sorted(st['H'],key=lambda h:h['x']))+'|'
        best=None; T=t.replace('|','')
        for a in range(len(T)-5):
            w=T[a:a+len(s)+3]; r=difflib.SequenceMatcher(None,s,w,autojunk=False); q=sum(x.size for x in r.get_matching_blocks())
            if best is None or q>best[0]: best=(q,a,w)
        ops=[(o,s[x1:x2],best[2][y1:y2],x1) for o,x1,x2,y1,y2 in difflib.SequenceMatcher(None,s,best[2],autojunk=False).get_opcodes() if o!='equal']
        print(i,len(s),'agree',best[0],ops)
