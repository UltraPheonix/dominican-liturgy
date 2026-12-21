import re,glob
rows={}
for f in sorted(glob.glob('d/*.txt')):
    t=open(f).read(); d=f[2:12]; ti=t.split('\n',1)[0][6:].strip()
    out=[]
    for H in ('Tertia','Sexta','Nona'):
        m=re.search(r'^######%s(.*?)(?=^######|\Z)'%H,t,re.S|re.M); s=m.group(1) if m else ''
        c=re.search(r'<h>Capitulum</h>\n(?:.*<n>.*\n)*<r>([^<]*)</r>',s); r=re.search(r'<h>Responsorium breve</h>\n(?:.*<n>.*\n)*<r>℟.</r> (.{14})',s)
        out.append((c.group(1) if c else '-')+'|'+(r.group(1) if r else '-'))
    k=' ; '.join(out); rows.setdefault(k,[]).append(d[2:]+' '+ti[:34])
for k,v in sorted(rows.items(),key=lambda x:-len(x[1])): print('##',k,len(v)); print('    ',' / '.join(v[:60]))
