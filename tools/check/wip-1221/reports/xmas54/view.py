# show a dump leaving out what a reviewer has no need to read twice: Venite, psalm bodies
import sys,re
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if re.match(r'\s+(Veníte, exsultémus|Quóniam Deus magnus|Quóniam ipsíus est mare|Hódie, si vocem|Quadragínta annis|Come let us praise|For the Lord is a great|For the sea is his|Today if you shall|Forty years long)',l): continue
    if re.match(r'\s+~',l): continue
    if re.search(r'=12-24 (Matu14|Prim(0|3|5|7|8|9|10|12|14|15|16)|Tert(0|3|9)|Sext3|Nona3|Laud(2|13)|Comp(0|1|2|3|5|7|10|12|13|14)) ',l): 
        print('   =std',re.search(r'\w+\d+ \|',l)[0]) ; continue
    if re.search(r'=12-25 (Matu(0|38)|Prim(1|6)|Tert1|Sext1|Nona1) ',l): print('   =std25',re.search(r'\w+\d+ \|',l)[0]); continue
    if re.match(r'\s+(℟\. (Amen|Deo grátias|Thanks be to God)|Amen\.|Orémus|Let us pray)\.?$',l): continue
    l=re.sub(r'(§\d+)\.\w+\s+(.{25}).*',r'\1 \2',l)
    print(l)
