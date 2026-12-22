# applies my corrections to orig/commendation.py -> commendation.py ; every replacement must hit as often as stated
s=open('orig/commendation.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# 1. the end of the psalms: "eis", as both books print it at the end of every psalm, also at the burial of one friar
r("X('Réquiem ætérnam[+ dona ei Dómine: et lux perpétua lúceat ei].', 'Réquiem ætérnam[+ dona ei, Dómine: et lux perpétua lúceat ei].')",
  "X('Réquiem ætérnam[+ dona eis Dómine: ⁎ et lux perpétua lúceat eis].', 'Réquiem ætérnam[+ dona eis, Dómine: ⁎ et lux perpétua lúceat eis].')   # the end of a psalm (1913 p. 199, 1930 p. 197)")
r("NR = 'The book prints only “Réquiem ætérnam...”. The words are those which it uses for the dead ' + FR + ' in this same Office (p. %d).' % X(183, 180)",
  "NR = 'The book prints only “Réquiem ætérnam...”. As the end of a psalm the same book writes it out with “eis” (them), even at the burial of one friar (p. %d).' % X(199, 197)")
r("note='The book prints only “Réquiem”; the words are those which it uses for the dead person in this same Office (p. %d).' % X(183, 180)","note='The book prints only “Réquiem”; as the end of a psalm the same book writes it out with “eis” (them), even at the burial of one friar (p. %d).' % X(199, 197)")
r("REST = 'Eternal rest give to ' + HIM + ', O Lord; and let perpetual light shine upon ' + HIM + '.'","REST = 'Eternal rest give to ' + HIM + ', O Lord; and let perpetual light shine upon ' + HIM + '.'\nRESTS = 'Eternal rest give to them, O Lord; and let perpetual light shine upon them.'   # at the end of the psalms")
r("L('T', RE, REST, f0,","L('T', RE, RESTS, f0,")
r("L('T', RE, REST, e1, ve=1, note=re.sub(r'\\{([^|]*)\\|.*?\\}', 'person', NR))","L('T', RE, RESTS, e1, ve=1, note=NR)")
# 2. the Creed of 1924 prints both words of "Maria Virgine" without accents: both are set right
r(".replace('Vírgine', 'Virgine')","")
r("and “Maria” without its accent.'","and “Maria Virgine” without the accents.'")
# 3. the stole of 1913
r("'The book of 1913 does not give the colour of the stole; that of 1930 says violet.'","'The book of 1913 does not give the colour of the stole. The Order’s Cæremoniale (1869, n. 567) asks for violet at the Commendation of the soul, and so does the book of 1930.'")
# 4. short rubric: how Psalm 118 is said
r("sh='If the agony still goes on, Psalms 117 and 118 are said, without *Glória Patri*:'","sh='If the agony still goes on, Psalm 117 and the whole of Psalm 118, divided as at the Hours, are said, without *Glória Patri*:'")
# 5. the English
r("there is none that can do thy works","there is none according to thy works",2)      # Ps. 85:8, Douay-Rheims
r("I protest also over and above this petition, which I offer in humble prayer:","I protest also upon this petition, which I offer in humble prayer:")
r("with an unseen love, and can never be parted from thee","with an unseen love, which can never be parted from thee")
r("through the fire of the love of his Passion;","through the fire of his love and of his Passion;")
r("' + HE + ', sighing, may be so received into that bosom,","' + HE + ' may be so received into that sorrowing bosom,")
open('commendation.py','w',encoding='utf-8').write(s)
