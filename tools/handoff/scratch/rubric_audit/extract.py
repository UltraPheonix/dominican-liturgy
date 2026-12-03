# Extract rubrics.html paragraphs (id, Latin, English) + printed M39 page (from m39lin.txt). Output: paras.tsv
import re, html, sys, unicodedata
R='/home/claude/dominican-liturgy/'
h=open(R+'rubrics.html',encoding='utf8').read()
h=h[:h.find('id="caer"')]
def txt(s): return html.unescape(re.sub(r'<[^>]+>','',s)).strip()
out=[]
for m in re.finditer(r'<div class="rb-pair"(?: id="([^"]*)")?>(.*?)</div>',h,re.S):
    i,body=m.group(1),m.group(2)
    if not i:
        # find enclosing section id
        j=h.rfind(' id="',0,m.start()); i=h[j+5:h.find('"',j+5)]+'#'
    ps=re.findall(r'<p class="rb-(la|en)"[^>]*>(.*?)</p>',body,re.S)
    la=' '.join(txt(b) for a,b in ps if a=='la'); en=' '.join(txt(b) for a,b in ps if a=='en')
    out.append([i,la,en])
# pages
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha()); return s.replace('j','i').replace('v','u').replace('æ','ae').replace('œ','oe')
lines=open(R+'tools/orat39/m39lin.txt',encoding='utf8').read().split('\n')
stream=[];pos=[]  # normalized chars with printed page
P=0;cur=0
for ln in lines:
    m=re.match(r'@@PAGE (\d+)',ln)
    if m: P=int(m.group(1)); cur=2*(P-1); continue
    if ln.strip()==str(2*(P-1)+1): cur=2*(P-1)+1
    n=norm(ln.replace('­',''))
    stream.append(n); pos.extend([cur]*len(n))
S=''.join(stream)
lastpos=0
for r in out:
    k=norm(r[1])[:45]; pg=''
    if len(k)>15:
        f=S.find(k[5:35])
        if f<0: f=S.find(k[15:30])
        if f>=0: pg=str(pos[f])
    r.append(pg)
with open(sys.argv[1],'w') as o:
    for i,la,en,pg in out: o.write(f'{i}\t{pg}\t{la}\t{en}\n')
print(len(out), sum(1 for r in out if not r[3]))
