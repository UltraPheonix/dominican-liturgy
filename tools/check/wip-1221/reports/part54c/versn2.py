import re,glob
# all Vespers memories and offices whose versicle is the Common's though the day has 'Ora pro nobis' of the same saint anywhere
prev=None
for f in sorted(glob.glob('d/*.txt')):
    t=open(f).read(); d=f[2:12]
    v=re.search(r'^######Vespera(.*?)(?=^######|\Z)',t,re.S|re.M); l=re.search(r'^######Laudes(.*?)(?=^######|\Z)',t,re.S|re.M)
    al=re.findall(r'<r>℣.</r> (Or(?:a|áte) pro nobis [^\n]*)',t)
    vs=v.group(1) if v else ''
    mem=[(m.group(1),(re.search(r'<r>℣.</r> ([^\n]*)',m.group(2)) or [0,'-'])[1]) for m in re.finditer(r'<h>(Memoria [^<]*)</h>(.*?)(?=<h>|\Z)',vs,re.S)]
    print(d,t.split('\n',1)[0][6:44].strip(),'| all V.:',sorted(set(x[:44] for x in al if 'sancta Dei' not in x)),'| VMEM:',[(a[8:34],b[:30]) for a,b in mem if re.search(r'\bS\.|\bB\.|SS\.|BB\.',a) and 'Mari' not in a])
