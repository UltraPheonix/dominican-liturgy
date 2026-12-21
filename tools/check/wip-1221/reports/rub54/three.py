from mat import *
for d in dates():
    x=day(d)
    if x.src!='b24a' or cls(d) not in('3L','BVM','OCT3L','INSO','INSI','INPR','INSS','VIG','VIGP','FER','FERM'): continue
    L,R=lessons(x)
    r=[re.sub('<.*?>','',[l for f,l in q[1] if l.startswith('<r>')][0])[3:40] for q in R]
    b=[re.sub('<.*?>','',l)[12:40] for q in L for f,l in q[1] if 'Benedictio.' in l]
    h=['H' if re.search('Homil',' '.join(l for f,l in q[1])) else 'S' for q in L]
    v=[re.sub('<.*?>','',l)[3:40] for rr in x.h['Matutinum'] for f,l in lines(rr) if l.startswith('<r>℣') and not re.search('mea apéries|adjutórium|Et ne nos|Jube|Glória Patri',l)]
    print(d,d.strftime('%a'),cls(d),x.title[:24],'|',h,r,b[0][:14],'| V:',v[0][:30])
