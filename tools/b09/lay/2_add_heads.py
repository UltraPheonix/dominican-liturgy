"""2_add_heads.py TREE [FROM TO] [--write]: what the book prints over a lesson and the days lack (the name of the book of Scripture and its chapter, the Father and his
sermon, the source '(Ex Romano Breviario.)'), the heading of the Gospel, the source printed after the Father's name over a homily ('(Lib. 2. in Luc.)'), and the accents of words that stood without them, and the English of six lines. The mark '(Sanctorale in præparatione)' over 21 Sundays and ferias, no longer true, is taken away. Table: heads.json (each heading with its page).
A second run changes nothing. A text of common.json is never changed: the day gets its own text in 'b'. English of the headings: own translation (AI)."""
import json,sys,os,re,hashlib,glob,unicodedata
A=[a for a in sys.argv[1:] if a[0]!='-']; T=A[0]; LO,HI=(A[1:3]+['2026-12-23','2027-12-31'])[:2] if len(A)>=3 else ('2026-12-23','2027-12-31'); W='--write' in sys.argv
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'heads.json'))); C=json.load(open(T+'/data/office1909/common.json'))
pl=lambda s: re.sub('<[^>]+>|⟦[^⟧]*⟧','',s).strip()
def nb(s): s=''.join(c for c in unicodedata.normalize('NFD',pl(s).lower().replace('ǽ','æ').replace('æ','ae').replace('œ','oe')) if unicodedata.category(c)!='Mn'); return re.sub('[^a-z]','',s)
HD=[(nb(a),h,e) for a,h,e,p in J['heads']]; GO=[(g[0],g[1],g[2],nb(g[3])[:50]) for g in J['gospels']]; SR=[(nb(a)[:30],h,s_,e,t_) for a,h,s_,e,t_,p in J['sources']]
AC=J['accents']; RX=re.compile(r'(?<![\wáéíóúýǽ])(%s)(?![\wáéíóúýǽ])'%'|'.join(sorted(map(re.escape,AC),key=len,reverse=True))); TG=re.compile(r'(<[nr]>.*?</[nr]>|<h>[^<]{2,}</h>)')
def acc(x):
    if not RX.search(x): return x
    P=TG.split(x); t=' '.join(re.sub('<[^>]+>','',p) for p in P[::2]); w=re.findall('[a-zæœáéíóúýǽ]{5,}',t)
    y=sum(bool(re.search('[áéíóúýǽ]',q)) for q in w); n=sum(len(re.findall('[aeiouyæœ]+',q))>=3 and not re.search('[áéíóúýǽæœ]',q) for q in w)
    if y<=n-len(RX.findall(t)): return x
    return ''.join(p if i%2 else RX.sub(lambda m:AC[m.group(1)],p) for i,p in enumerate(P))
nh=na=ne=ns=0; bad=[]; log=[]
for f in sorted(glob.glob(T+'/data/office1909/20??/*.json')):
    d=f[-15:-5].replace('/','-')
    if not LO<=d<=HI: continue
    s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{})
    X['t']=[x.replace(' (Sanctorale in præparatione)','') for x in X['t']]
    for h,rs in X['h'].items():
        for r in rs:
            o=[b.get(k,C.get(k,'')) for k in r[:2]]; n=list(o)
            if o[0].startswith('<h>Lectio ') and h=='Matutinum':
                L=o[0].split('\n'); E=o[1].split('\n'); hd=any(re.match('<r>(?!Benedictio|[℣℟])',l) for l in L)
                k=next((i for i,l in enumerate(L) if i and pl(l) and not re.match('⟦|<[nr]>',l)),None); i0=next((i for i,l in enumerate(E) if i and pl(l) and not re.match('⟦|<[nr]>',l)),None)
                gp=k is not None and re.match('In illo témpore|Liber generatiónis Jesu|Elisabeth implétum',pl(L[k])) and 'Léctio sancti Evangélii secúndum' not in o[0] and 'Lectio sancti Evangélii' not in o[0]
                if (gp or not hd) and k is not None:
                    q=nb(L[k]); g=next(((h1,e1) for a,h1,e1 in HD if q.startswith(a) and not any(a.startswith(z) and d[5:] not in v for z,v in J['only'].items())),None) or next(((h1,e1) for d1,h1,e1,l1 in GO if d1==d[5:] and q.startswith(l1)),None)
                    if g:
                        if len(L)!=len(E) or i0!=k: bad.append((d,L[0],k,i0))
                        else: L.insert(k,'<r>%s</r>'%re.sub('^<r>|</r>$','',g[0])); E.insert(k,'<r>%s</r>'%re.sub('^<r>|</r>$','',g[1])); n=['\n'.join(L),'\n'.join(E)]; nh+=1; log.append((d,L[0][3:-4],g[0]))
            if h=='Matutinum':
                for x,y,p in J['undo']: n[0]=re.sub(x,y,n[0])
            if h=='Matutinum' and n[0].startswith('<h>Lectio '):
                for a,a1,z,z1,p in J['cut']:
                    if a in n[0]: n=[n[0].replace(a,z),n[1].replace(a1,z1)]
                L=n[0].split('\n'); E=n[1].split('\n')
                for i in range(1,len(L)):
                    q=nb(L[i]); g=next((x for x in SR if q.startswith(x[0])),None)
                    if not g or '(' in L[i-1]: continue
                    if len(L)!=len(E): bad.append((d,L[0],'source')); continue
                    if not g[1]: L.insert(i,'<r>%s</r>'%g[2]); E.insert(i,'<r>%s</r>'%g[4])
                    elif re.sub('<[^>]+>','',L[i-1])==g[1] and E[i-1].endswith('</r>'): L[i-1]=L[i-1][:-4]+' %s</r>'%g[2]; E[i-1]=re.sub(r'\.?</r>$','',E[i-1])+'. %s</r>'%g[4]
                    else: bad.append((d,L[0],L[i-1])); continue
                    ns+=1; log.append((d,L[0][3:-4],L[i-1] if g[1] else L[i])); n=['\n'.join(L),'\n'.join(E)]; break
            if not o[0].startswith('<h>Martyrologium'):
                t=n[0]
                for x,y in J['words']: t=t.replace(x,y)
                t='\n'.join(acc(l) for l in t.split('\n'))
                if t!=n[0]: n[0]=t; na+=1
            if len(r)>1 and 'n preparation' in n[1] and n[0].count('\n')==n[1].count('\n'):
                La=n[0].split('\n'); Eb=n[1].split('\n')
                for i,l in enumerate(Eb):
                    if 'English in preparation' in l:
                        k=re.sub('^(⟦[^⟧]*⟧|<n>|<r>)+|(</n>|</r>)+$','',re.sub('</?c>|<br>','',La[i])); v=J.get('english',{}).get(k)
                        if v: Eb[i]=re.match('(⟦[^⟧]*⟧|<n>|<r>)*',La[i]).group(0)+v+re.search('(</n>|</r>)*$',La[i]).group(0); ne+=1
                n[1]='\n'.join(Eb)
            for i in (0,1):
                if len(r)>i and n[i]!=o[i]: k=hashlib.sha1((('en' if i else '')+n[i]).encode()).hexdigest()[:10]; b[k]=n[i]; r[i]=k
    use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
    if not X['b'] and '"b":' not in s: del X['b']
    if W and json.loads(s)!=X: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(nh,'headings,',ns,'sources of homilies,',na,'pieces with accents,',ne,'lines of English',bad)
if '-v' in sys.argv: [print(*x) for x in log]
