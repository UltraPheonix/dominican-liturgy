"""For every page of the books: how many of its 4-word runs stand in the site's own texts, and where. Read-only."""
import json,re,glob,os,sys,unicodedata,collections,html
W='/tmp/wt-exorc/'; O='/tmp/qc/out/exorc/'
def lj(p):
    s=open(p,encoding='utf-8').read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def words(s):
    s=s.replace('\\n',' ').replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    s=re.sub(r'(?<=[a-z])\s?-\s*(?=[a-z])','',s)
    return re.findall(r'[a-z]+',s.replace('j','i').replace('v','u'))
books={}
def book(name,pages):
    books[name]={k:words(t) for k,t in pages.items()}
V='/home/claude/rites/vision/'
T=lambda p:'\n'.join((x.get('text') or '') for x in lj(p) if 'eader' not in (x.get('category') or '') or 'ection' in (x.get('category') or '')) if os.path.exists(p) else ''
book('P13',{n-16:T(V+'vision_1913_Processionarium_Cormier/p%04d.json'%n) for n in range(17,460)})
book('P30',{2*n-26:T(V+'vision_1930_Processionarium/p%04d.json'%n) for n in range(13,245)})
form={}
for p in range(3,132):
    n=(p-p%2+6)//2; f=O+'ocr/s%02d%s.txt'%(n,'a' if p%2==0 else 'b'); v=p-1 if p<=67 else p-17 if 84<=p<=101 else p-43 if p>=128 else 0; g=V+'vision_formularium_pages/p%04d.json'%v; form[p]=T(g) if v and os.path.exists(g) else open(f,encoding='utf-8').read() if os.path.exists(f) else ''
book('F13',form)
book('B09.1*',{n-1306:T('/tmp/w09/breviarium_1909_v1/p%04d.json'%n) for n in range(1307,1563)})
book('B09.2*',{n-1114:T('/tmp/w09/breviarium_1909_v2/p%04d.json'%n) for n in range(1115,1370)})
book('B24*',{n-1898:T('/home/claude/b1924/breviarium_1924/p%04d.json'%n) for n in range(1899,2149)})
N=4; want=collections.defaultdict(set)
for b,P in books.items():
    for p,w in P.items():
        for i in range(len(w)-N+1): want[' '.join(w[i:i+N])]
print('runs',len(want),flush=True)
S={'rites':glob.glob(W+'data/rites/*.json'),'proc':[W+'processions.html'],'prayers':[W+'prayers.html',W+'emergency.html'],'hw':[W+'holyweek.html',W+'holyweek-set.html',W+'data/holyweek.js',W+'data/holyweek_text.js',W+'js/hwset.js'],
 'ashes':[W+'data/ashes.js'],'mass':[W+'data/%s'%x for x in ('masses.js','orations.js','ordinary.js','prefaces.js','memoriae.js','introit_gp.js','friars.js','bishops.js')]+[W+'propers.html',W+'index.html',W+'js/app.js'],'library':[W+'data/library.js'],
 'caer':[W+'caeremoniale.html'],'rubrics':[W+'rubrics.html',W+'breviary-rubrics.html',W+'data/rubtext.js',W+'data/brevrub.json'],'booklet':[W+'js/booklet.js'],
 'off09':[W+'data/office1909/common.json']+glob.glob(W+'data/office1909/psalter/*.json')+glob.glob(W+'data/office1909/20*/*.json'),'off24':[W+'data/office/common.json']+glob.glob(W+'data/office/psalter/*.json')+glob.glob(W+'data/office/20*/*.json')}
for g,F in S.items():
    for f in F:
        if not os.path.exists(f): print('missing',f); continue
        s=open(f,encoding='utf-8').read()
        if f.endswith('.html'): s=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|svg)[^>]*>.*?</\1>','',s,flags=re.S)))
        else: s=re.sub(r'<[^>]+>',' ',re.sub(r'\[\[[a-z]+=[a-z,]+\||\]\]|\[\+|\{[A-Za-z]*\}|\{|\}|\]|⟦[^⟧]*⟧|⟨[^⟩]*⟩','',s))
        w=words(s)
        for i in range(len(w)-N+1):
            k=' '.join(w[i:i+N])
            if k in want: want[k].add(g)
    print(g,len(F),flush=True)
out=[]
for b,P in books.items():
    for p,w in sorted(P.items()):
        r=[' '.join(w[i:i+N]) for i in range(len(w)-N+1)]; c=collections.Counter()
        for k in r:
            for g in want[k]: c[g]+=1
        a=sum(1 for k in r if want[k]); out.append((b,p,len(r),round(100*a/max(1,len(r))),' '.join('%s:%d'%(g,round(100*x/len(r))) for g,x in c.most_common(5))))
        # the longest stretch that stands nowhere
open(O+'ngram.tsv','w').write('\n'.join('\t'.join(map(str,x)) for x in out)+'\n')
