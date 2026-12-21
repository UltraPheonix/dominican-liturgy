"""Compare the site's calendar file (tools/b09/calendar1909.txt) with the machine reading of the Calendarium, vol. 2 pdf 23-35."""
import json,re,sys
sys.path.insert(0,'/tmp/qc/out/rub09')
from load import na
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
M=['JANUARIUS','FEBRUARIUS','MARTIUS','APRILIS','MAIUS','JUNIUS','JULIUS','AUGUSTUS','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
cur=0;book={}
for n in range(23,36):
    t='\n'.join((x.get('text') or '') for x in lj('/tmp/w09/breviarium_1909_v2/p%04d.json'%n))
    t=t.replace('</tr>','\n');t=re.sub(r'-\s*<br\s*/?>\s*','-',t);t=re.sub(r'<br\s*/?>',' // ',t);t=re.sub(r'</td>\s*<td[^>]*>',' | ',t);t=re.sub(r'<[^>]+>','',t)
    for l in t.split('\n'):
        for i,m in enumerate(M):
            if re.fullmatch(r'[#* ]*'+m+r'\.?[* ]*',l.strip()): cur=i+1
        m=re.search(r'\| *(\d{1,2})(?: *\| *| +)(.*)$',l) or re.search(r' (\d{1,2}) (S\.|B\.|SS\.|BB\.|Octava|Vigilia)(.*)$',l)
        if m and cur:
            d=int(m.group(1)); tx=' '.join(m.groups()[1:])
            book.setdefault('%02d-%02d'%(cur,d),tx)
RK=['Totum Duplex','Duplex','Simplex','Tres Lectiones','Memoria','Solemnis','Novem Lectiones']
cal={}
for l in open('/tmp/wt-qc/tools/b09/calendar1909.txt'):
    if l.startswith('#') or not l.strip(): continue
    k,t,r=l.rstrip('\n').split('|');cal.setdefault(k,[]).append((t,r))
def ranks(s):
    s=na(s).replace('// ','').replace('- ','').replace('-','');s=re.sub(r'\s+',' ',s)
    return re.findall(r'totum ?duplex|duplex|simplex|tres lectiones|solemnis|novem lect|memoria\b|mia\b|vigilia',s)
for k in sorted(set(cal)|set(book)):
    a=[{'':'vigilia','Novem Lectiones':'novem lect'}.get(r,r.lower()) for t,r in cal.get(k,[])]
    b=[x.replace('totumduplex','totum duplex').replace('mia','memoria') if x=='mia' else x for x in ranks(book.get(k,''))]
    if sorted(a)!=sorted(b): print(k,'SITE',cal.get(k),'| BOOK',book.get(k))
