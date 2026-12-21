exec(open('/tmp/f09/edit1.py').read().split('# --- finish24')[0])
B='tools/b09/build.py'
sub(B,[("""        x = COMPR9[compr9(d)]; H['Completorium'][i]""","""        f_ = compr9(d)
        if f_ == 'al' and '* Allelúia, allelúia' in la: return      # printed so on the day's own page (Corpus Christi, vol. 2 pdf 258)
        x = COMPR9[f_]; H['Completorium'][i]"""),
("""    if md >= '1224' or md <= '0113' or -54 <= n <= -6: return 'al'
""","""    if md >= '1224' or md <= '0113' or -54 <= n <= -6: return 'al'
    if -67 <= n <= -60: return 'al'      # Corpus Christi and its octave: printed so, and 'Eodem modo dicatur Completorium per totam Octavam, etiam in festis Sanctorum' (vol. 2 pdf 258)
"""),
("""    dicatur tantum in""","""    dicatur tantum in""") if False else ("""    Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)';
""","""    Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)' (Completorium 1911, pdf 33: 'quando de Tempore agitur'; Ordo 1916, 8 Apr.: 'In Compl.
    R. In manus. cum Gloria Patri. usque ad Dom. Palmarum exclus. (quia non agitur de Tempore)');
"""),
("""    (3) p. 153, 'A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN': with the double Allelúia;
""","""    (3) p. 153, 'A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN' ('exclusive', Completorium 1911, pdf 19): with the double Allelúia;
""")])
f=R+'tools/b09/fix/tempora_pasch.json'; s=open(f,encoding='utf-8').read(); assert s.count('In manus tuas Dómine commendo spíritum meum,')==1
open(f,'w',encoding='utf-8').write(s.replace('In manus tuas Dómine commendo spíritum meum,','In manus tuas Dómine comméndo spíritum meum,'))
