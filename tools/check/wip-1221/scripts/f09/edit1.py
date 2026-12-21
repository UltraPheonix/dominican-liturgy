import re,json
R='/tmp/wt-f09/'
def sub(f,pairs):
    s=open(R+f,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(R+f,'w',encoding='utf-8').write(s)
# --- finish24: "a letter apart" is a word apart by a letter, not another word
sub('tools/office/b24/finish24.py',[(
"""            if flat[i][0] == c[0] and difflib.SequenceMatcher(None, ' '.join(w for w, _ in flat[i:i + len(c)]), ' '.join(c)).ratio() > .9: hits = [i]; break""",
"""            if flat[i][0] == c[0] and difflib.SequenceMatcher(None, ' '.join(w for w, _ in flat[i:i + len(c)]), ' '.join(c)).ratio() > .9 and \\
                    all(difflib.SequenceMatcher(None, w, x).ratio() > .8 for (w, _), x in zip(flat[i:i + len(c)], c)): hits = [i]; break     # word by word: the end of a verse, "Víndica Dómine sánguinem nostrum", is no cue of "Víndica Dómine sánguinem Sanctórum tuórum" (SS. Innocents, ℟. vij: 1909, vol. 1 p. 768, pdf 854)""")])
# --- posture: no prostrations at Matins of the Vigil of Christmas in 1909
sub('tools/office/posture.py',[(
"def prostrate(date, hour, day, nxt, text):","def prostrate(date, hour, day, nxt, text, rite='1954'):"),(
"""    if hour == 'Matutinum' and date[5:] == '12-24': return True     # the Vigil of Christmas: as a Duplex only from Lauds (Brev. 1924 p. 250)""",
"""    if hour == 'Matutinum' and date[5:] == '12-24': return rite != '1909'     # the Vigil of Christmas: as a Duplex only from Lauds (Brev. 1924 p. 250); 1909, vol. 1 p. 195 (pdf 281), "AD MATUTINUM. Non fiant Prostrationes." (Ordo 1913, 24 Dec.: "Prostr. et preces omitt.")"""),(
"day_(date, hour, cells, prostrate(date, hour, d, nx and nx[1], text), rite)","day_(date, hour, cells, prostrate(date, hour, d, nx and nx[1], text, rite), rite)")])
