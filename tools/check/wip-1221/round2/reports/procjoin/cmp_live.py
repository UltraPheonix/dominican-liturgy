"""cmp_live.py LIVE.html NEW.html : every section of the live page against the new one: headings, rubrics, texts (Latin, English), scores, litany rows; prints each difference. (the new ones only counted)"""
import sys,re,difflib,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.sec=None; s.out={}; s.st=[]; s.buf=None
    def handle_starttag(s,t,a):
        a=dict(a); c=a.get('class','') or ''
        if t=='h2' and 'pr-ph' in c: s.sec=a['id']; s.out[s.sec]=[]
        kind=None
        if t in('h2','h3','p','a') or (t=='script' and a.get('type')=='text/gabc'):
            kind='gabc' if t=='script' else t+(':'+a['lang'] if 'lang' in a else '')+(' note' if 'ai-note' in c else '')
        if t=='br' and s.buf is not None: s.buf[1]+=' '
        if t in('br','img','meta','link','input'): return
        s.st.append((t,kind))
        if kind and s.sec and s.buf is None: s.buf=[kind,'']; s.at=len(s.st)
        if t=='footer': s.sec_old=s.sec; s.sec=None
    def handle_endtag(s,t):
        while s.st:
            x=s.st.pop()
            if s.buf is not None and len(s.st)<s.at:
                if s.sec: s.out[s.sec].append((s.buf[0],re.sub(r'\s+',' ',s.buf[1]).strip()))
                s.buf=None
            if x[0]==t: break
        if t in('main','section') and t=='main': s.sec=None
    def handle_data(s,d):
        if s.buf is not None: s.buf[1]+=d
def rd(f):
    p=P(); t=open(f,encoding='utf8').read(); p.feed(t[t.index('<main'):t.index('</main>')]); return p.out
a,b=rd(sys.argv[1]),rd(sys.argv[2]); print('live sections',len(a),'new',len(b),'gone:',set(a)-set(b)); n=0
def words(x,y):
    x,y=x.split(' '),y.split(' '); o=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if op!='equal': o.append('[%s] -> [%s]'%(' '.join(x[i:j]),' '.join(y[k:l])))
    return '; '.join(o)
def g(s): return re.sub(r'\([;:,]\d?\)|[;:,]\d?(?=\))|\s+','',s)
from collections import Counter
for i in a:
    A,B=a[i],b.get(i,[]); print('\n##',i,'live items',len(A),'new',len(B)); used=set()
    for k,(kd,t) in enumerate(A):
        c=[j for j,(k2,t2) in enumerate(B) if j not in used and k2==kd and t2==t]
        if c: used.add(c[0]); continue
        r=[(difflib.SequenceMatcher(None,t,t2,autojunk=False).quick_ratio(),j) for j,(k2,t2) in enumerate(B) if j not in used and k2==kd]
        r=sorted(((difflib.SequenceMatcher(None,t,B[j][1],autojunk=False).ratio(),j) for q,j in sorted(r,reverse=True)[:4]),reverse=True)
        n+=1
        if r and r[0][0]>.55:
            j=r[0][1]; used.add(j); t2=B[j][1]
            if kd=='gabc':
                let=lambda s:re.sub(r'\([^)]*\)|<[^>]*>|\s','',s); nt=lambda s:re.sub(r'[;:,]\d?|[xy]|\s','',''.join(re.findall(r'\(([^)]*)\)',re.sub(r'([a-m])[xy]','',s))))
                print('  CHANT',let(t)[:34],'| words',"same" if let(t)==let(t2) else words(re.sub(r'\([^)]*\)','',re.sub('<[^>]*>','',t)),re.sub(r'\([^)]*\)','',re.sub('<[^>]*>','',t2)))[:200],'| square notes','same' if nt(t)==nt(t2) else 'CHANGED '+words(' '.join(nt(t)),' '.join(nt(t2)))[:200],'| flats/naturals %d -> %d'%(len(re.findall('[a-m][xy]',t)),len(re.findall('[a-m][xy]',t2))))
            else: print('  ',kd,'|',words(t,t2)[:900])
        else: print('   GONE',kd,'|',t[:300])
    left=[B[j] for j in range(len(B)) if j not in used]; print('   added:',dict(Counter(k for k,_ in left)))
print('\nchanged or gone:',n)
