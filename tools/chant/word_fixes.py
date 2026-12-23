#!/usr/bin/env python3
"""Slips in the words of the scores (23 Dec 2026, from Joseph's screenshot of "Judæa et Jerusalem" and his "Do a QC on chants").
Found by tools/chant/word_check.py: every word of every score against the words of the Latin the site prints. Here each slip with its notes,
as it stood and as it stands now; the notes are not touched, but for three, read again on the page: 6927 (Antiphonarium
1933, p. 105), 11358 (p. 335), 16730 (Matutinum 1936, p. 32). Run once with --write; run again it changes nothing.   python3 tools/chant/word_fixes.py [--write]"""
import re, sys, os
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
F = '''
10001|cú(i)bi(h)to(g)|cú(i)bi(h)tu(g)
11339|cum(fgv)il(g!e!f!gv)la.(fe)|cum(fgv) il(g!e!f!gv)la.(fe)
16730|re(e)par(de)a(e)ra(e)ti(e)|re(e)pa(de)ra(e)ti(e)
18528|on(hV!ghg)ci(gf)pe|con(hV!ghg)ci(gf)pe
18453|sæ<sp>'ae</sp>(f!hvGEhv)|s<sp>'ae</sp>(f!hvGEhv)
18473|D<sc>e</sc>(ffvEC)ex(df)|D<sc>e</sc>(ffvEC) ex(df)
18521|ta(hvGFg)est(gf)|ta(hvGFg) est(gf)
4593|vis(d)in(fg>)|vis(d) in(fg>)
4946|a(dg)cí(ixhi)pe(h)re(h)|ac(dg)cí(ixhi)pe(h)re(h)
5015|fú(ij)ri(ih)tas(i)|fú(ij)ri(ih)as(i)
5094|per(fc)di(ef)é(fe)runt(ghg)|per(fc)di(ef)dé(fe)runt(ghg)
5470|læ(f)tí(f)ti(f)cet(f)|læ(f)tí(f)fi(f)cet(f)
5486|A(gxg)ga(fege)tæ(e)|A(gxg)ga(fege)thæ(e)
5551|le(hg)ú(g>)|le(hg)lú(g>)
5823|ha(gf)bans(gh)|ha(gf)bens(gh)
6291|Sa(ge/fd)cto.(d)|San(ge/fd)cto.(d)
5061|<sp>'ae</sp>(h)te(g)re(f)|<sp>'ae</sp>(h)the(g)re(f)
6026|cá(e)li(f)di:(f)|cál(e)li(f)di:(f)
6851|pu(f)pí(df)lo(f)|pu(f)píl(df)lo(f)
6927|pu(h)pí(h)li(h)am(h)|pu(h)píl(h)lam(h)
8043|sa(ih)gí(ihh)tæ(f)|sa(ih)gít(ihh)tæ(f)
9975|Al(i)tí(ihi)si(fh)mi|Al(i)tís(ihi)si(fh)mi
Nc57c|ta(h)e(fe)jus(fe)|ta(h) e(fe)jus(fe)
Nc196b|In(f)no(hg)vís|In(f) no(hg)vís
Ta3-231|in(j)pleré(jkj)tur|im(j)pleré(jkj)tur
Ta2a-706|tede(h/hg)pre(f)|te(h) de(hg)pre(f)
Ta2b-42|Pa(h)treet(hih)|Pa(h)tre et(hih)
Ta1-234|le(d)su,(e)|Ie(d)su,(e)
Ta1-234|Pa(hjk)treet(j)|Pa(hjk)tre et(j)
Ta3-373|ci(j)rú(i)i(h)tu(ef)|cir(j)cú(i)i(h)tu(ef)
Ta3-529|o(f)mnesvo(d/e)lun(f)|o(f)mnes(d) vo(e)lun(f)
4801|cæ(j)pit(i)|cœ(j)pit(i)
15240|su(gxe@h!g!h!iv)-i,(h)|su(gxe@h!g!h!iv)i,(h)
4282|e(h)ná(h)rant(h)|e(h)nár(h)rant(h)
5043|de(i)dú(i)is(i)|de(i)dú(i)cis(i)
5072|fd//efee)ris(d)|fd//efee)tis(d)
5083|con(h)vá(hiHF)li(h)um.|con(h)vál(hiHF)li(h)um.
5226|di(f)mí(gfhg)te(fe)|di(f)mít(gfhg)te(fe)
5285|psá(f/hih)li(h)te(f)|psál(f/hih)li(h)te(f)
5471|sán(h)cti(j)as,(jjv)|sán(h)cti(j)tas,(jjv)
5592|Al(g!hi)tí(hg)si(fe)mi,|Al(g!hi)tís(hg)si(fe)mi,
5601|di(h)mí(kxjkj)te(i)re(hg)|di(h)mít(kxjkj)te(i)re(hg)
5630|pu(f)tá(fe)vi(h)mis(h!ij)|pu(f)tá(fe)vi(h)mus(h!ij)
5680|lon(e)gá(gh)mi(f)nis(f)|lon(e)gá(gh)ni(f)mis(f)
5710|pól(hv//|púl(hv//
5773|déx(g/iii)ter(g)ram(ghf~)|déx(g/iii)te(g)ram(ghf~)
5877|cru(f)có(g)re(g)|cru(f)ó(g)re(g)
5879|pla(h!jk)té(jk)ris(j)|pla(h!jk)té(jk)is(j)
5983|pau(ig)dá(hi)te(i)|lau(ig)dá(hi)te(i)
6095|mi(dffv)tet(ed//evDC/dc)|mit(dffv)tet(ed//evDC/dc)
6112|psá(h!jk)le(jk)re(j)|psál(h!jk)le(jk)re(j)
6149|pu(hg)pí(h)los,(g)|pu(hg)píl(h)los,(g)
6300|re(g)sti(ixigi)tú(f)te(fgf)re,(f)|re(g)sti(ixigi)tú(f)e(fgf)re,(f)
6304|co(hg)let(h)|vo(hg)let(h)
6357|po(hjij)sit(g)|pos(hjij)sit(g)
6359|in(ixhi)pu(hg~)gnán|im(ixhi)pu(hg~)gnán
6370|ju(g)cun(hg~)ti(f)tá|ju(g)cun(hg~)di(f)tá
6410|psá(hj/kj)li(jjv)te(h)|psál(hj/kj)li(jjv)te(h)
6415|man(g)gnus(h!ij)|ma(g)gnus(h!ij)
6440|ser(hf~)vó(ghg)um(h)|ser(hf~)vó(ghg)rum(h)
6514|sor(g)ror(g)|so(g)ror(g)
6545|pro(h)pí(j)tu(kj)us(j)|pro(h)pí(j)ti(kj)us(j)
6602|i(hf//hi)te.(i)|i(hf//hi) te.(i)
6617|re(iivHG)dé(gf)tur|red(iivHG)dé(gf)tur
6637|tu(hggf//ghg)mí(f)|tu(hggf//ghg) mí(f)
6735|po(hg~)lu(gh)é(h)runt(h)|pol(hg~)lu(gh)é(h)runt(h)
6792|fé(h)ce(g)rum(f)|fé(h)ce(g)rim(f)
6893|á(hj)ni(g)me(f)|á(hj)ni(g)mæ(f)
6924|quá(ef)tor(de/feed~)|quá(ef)tur(de/feed~)
7057|mó(ded)tu(cd!fvEDe)us.(ed)|mór(ded)tu(cd!fvEDe)us.(ed)
7068|lá(fhg)ti(gf)bur(fefd)|lá(fhg)bi(gf)tur(fefd)
7070|óc(h)cu(h)los(h)|ó(h)cu(h)los(h)
7091|e(j)ná(jk)rem(ji/jkj)|e(j)nár(jk)rem(ji/jkj)
7096|sán(gfh)qui(hjg)ne(fhg)|sán(gfh)gui(hjg)ne(fhg)
7242|psá(gjjv//kl)le(ji)re(jjhhg)|psál(gjjv//kl)le(ji)re(jjhhg)
9867|sí(de)si(dc)mam,(c)|sís(de)si(dc)mam,(c)
op-hw-improperia-3|sí(de)si(dc)mam,(c)|sís(de)si(dc)mam,(c)
op-exsultet-1|per(ef)so(h)á(gfg)re.(f)|per(ef)so(h)ná(gfg)re.(f)
op-g28-angeli-al|i(cd/efd)to(d)|i(cd/efd)tu(d)
op13-collegerunt|con(fhiGF,hGF) cí(e)li(ec,eDCB) um,(cb)|con(fhiGF,hGF)cí(e)li(ec,eDCB)um,(cb)
op13-collegerunt|e(ghGFE)um(f/g/h/g/g)sic,(f)|e(ghGFE)um(f/g/h/g/g) sic,(f)
5195|in(f)vé(f)ni(hh)á|in(f)ve(f)ni(hh)á
11358|re(e) *(:)|re:(e) *(:)
11358|te(g): (:)|te:(g) (:)
11358|vos.(h/fge) (,1) –(dec/de)|vos.(h/fge) (,1) (dec/de)
11358|cto.(h!fge)  (,1) –(dec/de)|cto.(h!fge) (,1) (dec/de)
11358|*(::) Cras(de) (::)|*(::) Cras.(de) (::)
11358|Dóm.(h/hvGEfved/f!gh)|Dom.(h/hvGE)
11336|hv) (,) -(egff)mi(f)ne|hv)(,)(egff)mi(f)ne
11337|mus,(iVh) (;) –(ivh/hVFEfgf)|mus,(iVh) (;) (ivh/hVFEfgf)
11337|re(h!i!jvIHhvGF) (;) –(hivHGh)|re(h!i!jvIHhvGF) (;) (hivHGh)
11338|de(ed)- (iy/g/h/i/jv)dit(j)|de(ed)(iy/g/h/i/jv)dit(j)
11338|am(h), (;)|am,(h) (;)
11339|lu(jj!ghg)-(;) (h/jkjj)tem|lu(jj!ghg)(;)(h/jkjj)tem
11339|(gf/gf/fd)(;) –(f!gvFEg)ti|(gf/gf/fd)(;)(f!gvFEg)ti
11339|(;) -(ikjj)su(j)i|(;)(ikjj)su(j)i
11339|ro(j)r me(jv)a|ror(j) me(jv)a
11339|æ :(hg) (;)|æ:(hg) (;)
15298|i(h) :(:)|i:(h) (:)
16059|so(d) :(:)|so:(d) (:)
16392|tur(h) :(:)|tur:(h) (:)
18452|nis(i), (:)|nis,(i) (:)
15242|ma(e) !(:)|ma!(e) (:)
7311|tris.(g). (::)|tris.(g) (::)
'''
# a word cut in two by a space (a long group of notes, or a bar, in the middle of it): the hyphen comes back
JOIN = '''11338:qualem 11338:charitátem 11338:dedit 11339:salutem 11339:sapientiam 11339:proposui 11342:cinctorium 11359:Gloria 15191:alleluia 4931:allelúia
J1-276-0:Ædificávit J2-440-9:Apostolatum Nc12b:Allelúja Nc49a:Dábitur Ta3-946:Dóminus Ta3-946:tibi Ta3-959:mari Ta3-962:consummávi Ta4-1014:Ludovícus Ta4-169:terræ
op-abl-r06:vivéntium op-exsultet-1:illuminatióne op-exsultet-1:caritátis op-abl-a11:elégit op-abl-a14:suæ op-abl-a25:suis op-ten-h-t09:tribulatiónis
op-hy-adoro-te:veritátis op-hy-adoro-te:Jesu Ta3-838:domum Ta3-255:ignis Ta3-255:missi J2-185-5:Allelúia'''.split()
def path(i):
    for p in (W + 'data/chant/op/%s.gabc' % i, W + 'gabc/%s.gabc' % i):
        if os.path.exists(p): return p
def spans(s, w):
    h = s.rfind('%%'); k = h + 2 if h >= 0 else 0; L = []
    while k < len(s):
        c = s[k]
        if c == '(': k = s.find(')', k) + 1; continue
        if c == '<':
            e = s.find('>', k); t = s[k:e + 1]
            if t in ('<sp>', '<v>', '<alt>'):
                e2 = s.find('</', e); q = s[e + 1:e2]; z = s.find('>', e2) + 1
                if q in ("'ae", "'æ"): L.append(('ǽ', k, z))
                k = z; continue
            k = e + 1; continue
        if c.isalpha(): L.append((c, k, k + 1))
        k += 1
    T = ''.join(x[0] for x in L); j = T.find(w); out = []
    while j >= 0: out.append((L[j][1], L[j + len(w) - 1][2])); j = T.find(w, j + 1)
    return out
def main(write):
    n = same = 0; bad = []
    notes = lambda s: re.sub(r'\s', '', ''.join(re.findall(r'\(([^()]*)\)', s)))
    G = {}
    for l in F.strip().split('\n'):
        i, a, b = l.split('|'); s = G.get(i) or open(path(i), encoding='utf-8').read()
        if b in s and (a in b or a not in s): same += 1
        elif a in s: s = s.replace(a, b); n += 1
        else: bad.append((i, a))
        G[i] = s
    # "saéculum": the accent stands on the whole of æ
    import glob
    for f in glob.glob(W + 'gabc/*.gabc') + glob.glob(W + 'data/chant/op/*.gabc'):
        i = os.path.basename(f)[:-5]
        try: s = G.get(i) or open(f, encoding='utf-8').read()
        except UnicodeDecodeError: continue
        t = re.sub(r"(?<![A-Za-z])(s|h|qu|QU|c|C|l|pr|pl|d|t|ch|dh|sth|gr|m|b|t)aé(?=\()", r"\1<sp>'ae</sp>", s); t = re.sub(r"(?<![A-Za-z])(pr|f|p|c)oé(?=\()", r"\1<sp>'oe</sp>", t)
        if 'op-passio-en' not in f:                            # "caeli", "coena": æ and œ in one, as everywhere on the site
            h = t.rfind('%%') + 2 if '%%' in t else 0; lig = lambda m: m[1] + m[2].replace('ae', 'æ').replace('oe', 'œ').replace('Ae', 'Æ')
            t = t[:h] + re.sub(r'(^|[\s)}>])([A-Za-zÀ-ÿ]*?[aoA]e[a-zà-ÿ]*[,.;:!?]*)(?=\()', lig, t[h:])
        if t != s and path(i) == f: G[i] = t; n += 1
    for x in JOIN:
        i, w = x.split(':'); s = G.get(i) or open(path(i), encoding='utf-8').read(); did = False; there = spans(s, w)
        for a, z in reversed(there):
            p = s[a:z]; q = re.sub(r'\)\s+', ')', p)
            q = re.sub(r'(</?\w+>)\s+', r'\1', q)
            if q != p: s = s[:a] + q + s[z:]; did = True
        if not there: bad.append((i, w))
        n += did; same += not did; G[i] = s
    for i, s in G.items():
        old = open(path(i), encoding='utf-8').read()
        if notes(old) != notes(s): print('notes changed:', i)
        if write and old != s: open(path(i), 'w', encoding='utf-8').write(s)
    print(n, 'mended,', same, 'as they should be already,', len(bad), 'not found', bad)
if __name__ == '__main__': main('--write' in sys.argv)
