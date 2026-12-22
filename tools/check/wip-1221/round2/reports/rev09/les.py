import s,re,datetime,sys
def cl(x): return re.sub(r'<[^>]+>','',re.sub(r'^⟦\w+⟧','',x)).strip()
d=datetime.date.fromisoformat('2027-'+sys.argv[1]);e=datetime.date.fromisoformat('2027-'+sys.argv[2])
while d<=e:
    D=s.load('new',str(d)); print(str(d)[5:],D['t'][0][:34])
    for la,en in s.rows(D,'Matutinum'):
        L=[l for l in la.split('\n') if '<n>' not in l]
        m=re.match(r'<h>Lectio (\w+)',L[0]) if L else None
        if m and m.group(1) in('j','ij','iij','iv','vij'):
            b=[cl(l) for l in L[1:] if not re.search(r'Jube|Benedictio\.|>℟\.</r> (Amen|Deo)|Tu autem',l)]
            print('   ',m.group(1),' | '.join(x[:62] for x in b[:5]))
    P=[l for la,en in s.rows(D,'Prima') for l in la.split('\n') if re.search(r'Secúndum|Constitut|Cap[.]',l) and '⟦c⟧' in l]
    print('    Pret:',' | '.join(cl(x)[:60] for x in P[:3]))
    d+=datetime.timedelta(1)
