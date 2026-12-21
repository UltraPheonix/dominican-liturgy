import re,glob
# per Hour list EN rows containing 'English in preparation' and EN rows with long Latin left
lat=re.compile(r'[áéíóúæœǽ]')
for f in sorted(glob.glob('d/*.both.txt')):
    n=f[2:-9]
    if n<'2026-12-21': continue
    en=False; head=''
    for l in open(f):
        l=l.rstrip('\n'); m=re.match(r'^\[(\d+)( EN)?\] ',l)
        if m:
            en=bool(m.group(2)); head=m.group(1)
        if not en: continue
        t=re.sub(r'^\[\d+ EN\] ','',l).strip()
        if 'English in preparation' in t: print(n,head,'MISSING',t[:80])
        elif not t.startswith('⟦f⟧') and len(lat.findall(t))>=1 and not re.search('Magnificat|Te Deum|Venite',t):
            print(n,head,'LATIN?',t[:150])
