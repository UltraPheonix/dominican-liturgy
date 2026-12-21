import sys,re; from L import *
for d in sys.argv[1:]:
    D=day(d); ls=[re.sub('⟦[^⟧]*⟧','',x) for x in hour(D,'Matutinum').split('\n')]
    print('##',d,D['t'][0][:50])
    k=None
    for i,x in enumerate(ls):
        m=re.match(r'<h>(Lectio|Responsorium) ([ivxj]+)',x)
        if m:
            b=[re.sub('<[^>]+>','',y).strip() for y in ls[i+1:i+14] if '<n>' not in y and y.strip()]
            b=[y for y in b if not re.match(r'(℣\. Jube|Benedictio|℟\. Amen)',y)]
            print('   ',m[1][:3],m[2],'|',' | '.join(y[:75] for y in b[:2]))
