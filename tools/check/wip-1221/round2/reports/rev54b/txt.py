# every Latin line (not common) of the days given: are its words on some page of the machine text of the 1924 book, in order? prints the words that differ
import sqlite3,re,sys,unicodedata,difflib,pickle
from importlib.machinery import SourceFileLoader
v=SourceFileLoader('v','/tmp/qc/out/rev54b/v.py').load_module()
DB=sqlite3.connect('file:/tmp/qc/t/cache.db?mode=ro',uri=True)
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('j','i')
    return re.findall('[a-z]+',s)
P=[(n,na(t)) for n,t in DB.execute("select p,t from n where b='1924' order by p")]
big=[];pg=[]
for n,w in P: big+=w; pg+=[n]*len(w)
idx={}
for i in range(len(big)-2): idx.setdefault((big[i],big[i+1],big[i+2]),[]).append(i)
print(len(big))
seen=set()
TAIL=re.compile(r'(Tu autem Dómine miserére nostri\.|Per (eúmdem |Christum )?(Dóminum|Christum) .*|Qui tecum vivit.*|Qui vivis.*|Hæc dicit Dóminus Deus: Convert.*)$')
for d in sys.argv[1:]:
    R=v.day(d)
    for h in R['h']:
        for r in R['h'][h]:
            for l in R['b'].get(r[0],'').split('\n'):
                if '§' in l or '⟨' in l or l in seen: continue
                seen.add(l)
                x=re.sub(r'<br>',' ',l); x=re.sub(r'⟦\w*⟧|<[a-z]>℟\. ?[ivxj]*\.?</r>|<[^>]+>','',x); x=TAIL.sub('',x)
                w=na(x)
                if len(w)<4: continue
                # vote for alignment
                votes={}
                for i in range(len(w)-2):
                    for k in idx.get((w[i],w[i+1],w[i+2]),[])[:300]: votes[(k-i)//25]=votes.get((k-i)//25,0)+1
                if not votes: print(d,h,'NOT FOUND',l[:160]); continue
                best=[b for b,_ in sorted(votes.items(),key=lambda z:-z[1])[:3]]; res=None
                for b in best:
                    s=max(0,b*25-20); e=min(len(big),b*25+len(w)+60); seg=big[s:e]
                    sm=difflib.SequenceMatcher(None,w,seg,autojunk=False); ops=[o for o in sm.get_opcodes() if o[0]!='equal']
                    ops=[o for o in ops if not(o[0]=='insert' and (o[1]==0 or o[1]==len(w)))]
                    bad=[(' '.join(w[o[1]:o[2]]),' '.join(seg[o[3]:o[4]])) for o in ops if not (o[0]!='delete' and ''.join(w[o[1]:o[2]])==''.join(seg[o[3]:o[4]]))]
                    c=sum(len(q[0])+len(q[1]) for q in bad)
                    if res is None or c<res[0]: res=(c,bad,pg[min(s+30,len(pg)-1)])
                if res[0]>0: print(d,h,'pdf',res[2],res[1][:6],'|',l[:70])
