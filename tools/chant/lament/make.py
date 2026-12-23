#!/usr/bin/env python3
"""The Lamentations of Good Friday and Holy Saturday with the notes printed in the book of the Order
"Triduum ante Pascha" (Rome 1927), pp. 139-145 and 217-223. Transcribed from the page images by the lead
(23 Dec 2026). A syllable without a note is sung on LA (h); I = ixi, P = ixhi, X = the letter's melisma.
Lessons ij and iij: the book prints only "Jerusalem, Jerusalem" at the end; the rest is the ending it
prints in full in lesson j (p. 141 and p. 219).   python3 tools/chant/lament/make.py  -> gabc/op-ten-h-l04..09"""
import re, sys
END = 'Je:f-rú:g-sa-lem, Je-rú:I-sa:g-lem, ; con:f-vér:g-te-re ad Dó-mi-num:P De:g-um:fe tu:g-um.:ghFEDfggf ::'
L = {
 4: ('Lamentatio, Feria VI in Parasceve, Lectio I', 'pp. 139-141', '''
De:f la:g-men-ta:I-ti-ó:g-ne , Je-re-mí:P-æ:g Pro:fe-phé:gf-tæ.:f :: A-leph.:X ::
Quó:f-mo:g-do ob-té-xit ca-lí-gi-ne in fu-ró-re su-o Dó-mi-nus fí:I-li-am Si:g-on: ; pro:f-jé:g-cit de cæ-lo in ter-ram ín-cly-tam Is:I-ra:g-ël, ; et:f non:g est re-cor-dá-tus sca-bél-li pe-dum su-ó-rum , in di-e fu:P-ró:g-ris:fe su:g-i.:f :: Beth.:X ::
Præ:f-ci:g-pi-tá-vit Dó-mi-nus, nec pe-pér-cit , óm-ni-a spe-ci-ó:I-sa Ja:g-cob: ; de:f-strú:g-xit in fu-ró-re su-o mu-ni-ti-ó-nes vír:I-gi-nis Ju:g-da, ; et de-jé:hi-cit:g in:fe ter:g-ram:f : pól:I-lu-it re:g-gnum, ; et prín:hi-ci:g-pes:fe e:g-jus.:f :: Ghi-mel.:X ::
Con:f-fré:g-git in i-ra fu-ró-ris su-i , om-ne cor-nu Is:I-ra:g-ël; ; a:f-vér:g-tit re-trór-sum déx-te-ram su-am a fá-ci-e in:I-i-mí:g-ci:f ; et:f suc:g-cén-dit in Ja-cob , qua-si i-gnem flam-mæ de-vo-rán:P-tis:g in:fe gy:g-ro.:f ::
''' + END),
 5: ('Lamentatio, Feria VI in Parasceve, Lectio II', 'pp. 142-143', '''
Da-leth.:X :: Te:f-tén:g-dit ar-cum su-um qua-si in:I-i-mí:g-cus, ; fir:f-má:g-vit déx-te-ram su-am qua:I-si ho:g-stis:f ; et:f oc:g-cí-dit om-ne, quod pul-chrum e-rat vi-su , in ta-ber-ná-cu-lo fí:I-li-æ Si:g-on, ; ef:f-fú:g-dit qua-si i-gnem , in-di-gna-ti:P-ó:g-nem:fe su:g-am.:f :: He.:X ::
Fac:f-tus:g est Dó-mi-nus ve-lut in:I-i-mí:g-cus: ; præ-ci-pi:P-tá:g-vit:fe Is:g-ra:f-ël,:f : præ:f-ci:g-pi-tá-vit óm-ni-a mœ́:I-ni-a e:g-jus,:f ; dis:f-si:g-pá-vit mu-ni-ti-ó:I-nes e:g-jus, ; et:f re:g-plé-vit in fí-li-a Ju-da , hu-mi-li-á-tum et hu:P-mi:g-li:fe-á:g-tam.:f :: Va-u.:X ::
Et:f dis:g-si-pá-vit qua-si hor-tum ten-tó:I-ri-um su:g-um, ; de:f-mo:g-lí-tus est ta-ber-ná:hi-cu:g-lum:fe su:g-um:f : ob:f-li:g-vi-ó-ni trá-di-dit Dó-mi-nus in Si-on , fe-sti-vi-tá:I-tem et sáb:g-ba:g-tum: ; et:f in:g op-pró-bri-um, et in in-di-gna-ti-ó-nem fu-ró-ris su-i , re-gem et:P sa:g-cer:fe-dó:g-tem.:f ::
''' + END),
 6: ('Lamentatio, Feria VI in Parasceve, Lectio III', 'pp. 144-145', '''
Za-in.:X :: Ré:f-pu:g-lit Dó-mi-nus al-tá:I-re su:g-um,:f ; ma:f-le:g-dí-xit sanc-ti-fi-ca-ti-ó:I-ni su:g-æ: ; trá:f-di:g-dit in ma-nu in-i-mí-ci mu-ros túr:P-ri:g-um:fe e:g-jus:f : vo:f-cem:g de-dé-runt in do:I-mo Dó:g-mi:g-ni, ; si-cut in di:P-e:g so:fe-lém:g-ni.:f :: Heth.:X ::
Co:f-gi:g-tá-vit Dó-mi-nus dis-si-pá-re mu-rum fí:I-li-æ Si:g-on: ; te:f-tén:g-dit fu-ní-cu-lum su-um, , et non a-vér-tit ma-num su-am a per:P-di:g-ti:fe-ó:g-ne:f : lux:f-ít:g-que an-te:I-mu-rá:g-le, ; et:f mu:g-rus pá-ri-ter:hi dis:g-si:fe-pá:g-tus:f est.:f :: Teth.:X ::
De:f-fí:g-xæ sunt in ter-ra por:I-tæ e:g-jus:f ; pér:f-di:g-dit, et con-trí-vit vec:I-tes e:g-jus: ; re:f-gem:g e-jus et prín-ci-pes e:hi-jus:g in:fe gén:g-ti:f-bus:f : Non:I est:g lex, ; et:f Pro:g-phé-tæ e-jus non in-ve-né-runt vi-si-ó:P-nem:g a:fe Dó:g-mi:f-no.:f ::
''' + END),
 7: ('Lamentatio, Sabbato Sancto, Lectio I', 'pp. 217-219', '''
De:f la:g-men-ta:I-ti-ó:g-ne , Je-re-mí:P-æ:g Pro:fe-phé:g-tæ.:f :: A-leph.:X ::
Quó:f-mo:g-do ob-scu-rá-tum est au-rum, , mu-tá-tus co:I-lor óp:g-ti:g-mus, : dis-pér-si sunt lá-pi-des sanc-tu-á-ri-i , in cá-pi-te óm-ni-um:P pla:g-te:fe-á:g-rum?:f :: Beth.:X ::
Fí:f-li:g-i Si-on ín-cly-ti, , et a-míc-ti au:I-ro pri:g-mo: ; quó:f-mo:g-do re-pu-tá-ti sunt in va-sa tés-te-a, , o-pus má:P-nu:g-um:fe fí:g-gu:f-li?:f :: Ghi-mel.:X ::
Sed:f et:g lá-mi-æ nu-da-vé:I-runt mam:g-mam, ; lac:f-ta:g-vé-runt cá:P-tu:g-los:fe su:g-os:f : fí:f-li:g-a pó-pu-li me:I-i cru-dé:g-lis, ; qua:f-si:g strú-thi-o:hi in:g de:fe-sér:g-to.:f :: Da-leth.:X ::
Ad:f-hǽ:g-sit lin-gua lac-tén-tis ad pa-lá-tum e:P-jus:g in:fe si:g-ti:f : pár:f-vu:g-li pe-ti-é:I-runt pa:g-nem, ; et:f non:g e-rat qui frán:hi-ge:g-ret:fe e:g-is.:f ::
''' + END),
 8: ('Lamentatio, Sabbato Sancto, Lectio II', 'pp. 220-221', '''
He.:X :: Qui:f ve:g-sce-bán-tur vo-lup-tu-ó-se, , in-te-ri-é:I-runt in vi:g-is: ; qui:f nu:g-tri-e-bán-tur in cró-ce-is, , am-ple-xá:P-ti:g sunt:fe stér:g-co:f-ra.:f :: Va-u.:X ::
Et:f ma:g-jor ef-féc-ta est in-í-qui-tas fí-li-æ pó-pu-li me-i pec-cá-to So-do-mó-rum, , quæ sub-vér-sa est in:I mo-mén:g-to, ; et:f non:g ce-pé-runt in:P e:g-a:fe ma:g-nus.:f :: Za-in.:X ::
Can:f-di:g-di-ó-res Na-za-rǽ-i e-jus ni-ve, , ni-ti-di-ó:I-res lac:g-te,:f ; ru:f-bi:g-cun-di-ó-res é:I-bo-re an-tí:g-quo, ; sap-phí-ro:P pul:g-chri:fe-ó:g-res.:f :: Heth.:X ::
De:f-ni:g-grá-ta est su-per car-bó-nes fá:I-ci-es e-ó:g-rum, ; et:f non:g sunt có-gni-ti:P in:g pla:fe-té:g-is:f : ad:f-hǽ:g-sit cu-tis e-ó:I-rum ós:g-si:g-bus: ; á:f-ru:g-it, , et fac-ta est:P qua:g-si:fe li:g-gnum.:f ::
''' + END),
 9: ('Lamentatio, Sabbato Sancto, Lectio III', 'pp. 222-223', '''
Teth.:X :: Mé:f-li:g-us fu-it oc-cí-sis glá-di-o, quam in-ter-féc:I-tis fa:g-me: ; quó:f-ni:g-am i-sti ex-ta-bu-é-runt, , con-súmp-ti a ste-ri-li:P-tá:g-te:fe ter:g-ræ.:f :: Jod.:X ::
Ma:f-nus:g mu-lí-e-rum mi-se-ri-cór-di-um co-xé-runt fí:I-li-os su:g-os: ; fac:f-ti:g sunt ci-bus e-á-rum , in con-tri-ti-ó-ne fí-li-æ pó:P-pu:g-li:fe me:g-i.:f :: Caph.:X ::
Com:f-plé:g-vit Dó-mi-nus fu-ró:I-rem su:g-um, ; ef:f-fú:g-dit i-ram in-di-gna-ti:P-ó:g-nis:fe su:g-æ:f : et:f suc:g-cén-dit i-gnem in:I Si:g-on, ; et:f de:g-vo-rá-vit fun-da:P-mén:g-ta:fe e:g-jus.:f :: La-med.:X ::
Non:f cre:g-di-dé-runt re-ges ter-ræ, et u-ni-vér-si ha-bi-ta-tó:I-res or:g-bis, ; quó:f-ni:g-am in-gre-de-ré-tur ho-stis et in-i-mí-cus per por:P-tas:g Je:fe-rú:g-sa:f-lem.:f ::
''' + END),
}
SYM = {'I': 'ixi', 'P': 'ixhi', 'X': 'hvGFgf'}
def gabc(t):
    out = []
    for w in t.split():
        if w in (',', ';', ':', '::'): out.append('(%s)' % (',3' if w == ',' else w)); continue
        s = ''
        for k in w.split('-'):
            m = re.match(r'^(.*?[^:]):([A-Za-z]+)$', k)
            a, n = (m.group(1), m.group(2)) if m else (k, 'h')
            s += '%s(%s)' % (a, SYM.get(n, n))
        out.append(s)
    return '(c4) ' + ' '.join(out)
if __name__ == '__main__':
    for n, (name, pp, t) in L.items():
        g = gabc(t)
        open('gabc/op-ten-h-l%02d.gabc' % n, 'w', encoding='utf-8').write('name:%s;\noffice-part:Lectio;\ncommentary:Triduum ante Pascha O.P. (Romæ 1927), %s;\n%%%%\n%s\n' % (name, pp, g))
        print(n, len(re.findall(r'\([^)]*\)', g)))
