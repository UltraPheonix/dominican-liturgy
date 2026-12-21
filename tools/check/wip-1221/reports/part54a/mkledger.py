import json,re,collections
from mkA import A
from mkB import B
L=[json.load(open('/tmp/qc/part/list_54%s.json'%k)) for k in 'ab']
out=['page\trubric (first 8 words)\tdays governed\tverdict\tevidence']; C=collections.Counter(); per=[collections.Counter(),collections.Counter()]
for n,(l,M) in enumerate(zip(L,(A,B))):
    assert len(l)==len(M)
    for i,r in enumerate(l):
        d,v,e=M[i]; w=' '.join(re.sub(r'[*¶\t\n]',' ',r['t']).split()[:8])
        out.append('\t'.join(['54%s #%d pdf %s'%('ab'[n],i,r['p']),w,d,v,e])); C[v]+=1; per[n][v]+=1
X=[('p. 53, pdf 131','Et omisso Gloria Patri, reincipitur R. In manus','2027-03-13, 14, 15, 20, 21, 22, 23, 24, Compline','BROKEN','P7 (B): the R. is not said again. Image seen'),
('p. 511, pdf 589','bis ex integro repetatur Invitatorium (Passion Sunday)','2027-03-14, Matins','BROKEN','P6 (B): once at the end. Image seen'),
('p. 598, pdf 676','Dominus vobiscum. Benedicamus Domino (Compline of Easter)','2027-03-28 to 04-02','BROKEN','P10 (B): printed once, shown twice. Image seen'),
('p. 1064, pdf 1140','Omissa resumptione, statim dicatur ab utroque choro Prosa','2027-02-01, Vespers','BROKEN','P14 (A): the Prosa is missing. Image seen. Sanctoral, outside my lists'),
('pdf 374','In Completorio R. In manus cum duplici Alleluia','28 Dec 2026 and 2027, Compline','ok','viewer'),
('pdf 423','Vigil of the Epiphany, Memoriae','5 Jan 2027','ok','commemoration table; Pretiosa is known (xmas54 B2)'),
('p. 248, pdf 326','Non fiant Prostrationes','24 Dec 2026 and 2027, Matins','known','xmas54 A3'),
('pdf 614','Non fiat aliqua Memoria (Wednesday of Holy Week, Vespers)','2027-03-24','ok','commemoration table: none')]
for x in X: out.append('\t'.join(('EXTRA '+x[0],)+x[1:]))
open('ledger.tsv','w').write('\n'.join(out)+'\n')
print(C,sum(C.values()),per)
