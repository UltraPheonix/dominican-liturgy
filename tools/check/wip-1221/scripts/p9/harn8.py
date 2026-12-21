exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
P=G['PFIX'].get('Apparítio S. Michaélis Archángeli'); print(sorted(P) if P else None)
print('fix file', [k for k in G['PFIX'] if 'Custódum' in k], sorted(G['PFIX']['SS. Angelórum Custódum'])[:50])
