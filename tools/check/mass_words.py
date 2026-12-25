"""mass_words.py: every Latin reading and prayer of the Mass (data/r33, data/orations.js) beside the text layer of the Missale O.P. of 1939, word by word.
Prints the real words that differ (S), other groups of words (X), words too many or missing (I). 25 Dec 2026: 2,512 of 2,530 texts found; the rest looked at on the page
images or not in that Missal (the 1960 Sundays, St Pius X). The text layer: M39 = the PDF of the Missal (not in the repository), else tools/orat39/m39lin.txt."""
import json,re,glob,unicodedata,collections,difflib,pickle,sys
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
def layer():
    p='/home/claude/dl/missal/M39.pdf'
    if not os.path.exists(p): return open(W+'tools/orat39/m39lin.txt',encoding='utf-8',errors='ignore').read()
    import pymupdf
    D=pymupdf.open(p); return '\n'.join('@@PAGE %d\n'%i+' '.join(w[4] for w in D[i].get_text('words')) for i in range(D.page_count))
def nz(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c)); return t.replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
def toks(t): return re.findall(r'[a-z]+',nz(re.sub(r'<[^>]+>|\{[^}]*\}',' ',t)))
raw=layer()
raw=re.sub(r'\u00ad\s*\n?\s*','',raw); raw=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',raw)
B=[];PG=[];pg=0
for part in re.split(r'(@@PAGE \d+)',raw):
    m=re.match(r'@@PAGE (\d+)',part)
    if m: pg=int(m[1]); continue
    for w in toks(part): B.append(w); PG.append(pg)
print(len(B),'words in the Missal')
ix=collections.defaultdict(list)
for i in range(len(B)-3): ix[tuple(B[i:i+4])].append(i)
# lexicon: words of both Offices and the psalter
lex=collections.Counter()
for base in ('office','office1909'):
    C=json.load(open(W+'data/%s/common.json'%base)); C=C.get('b',C)
    for v in C.values():
        if isinstance(v,str): lex.update(toks(v))
T=[]
for f in sorted(glob.glob(W+'data/r33/*.js')):
    s=open(f,encoding='utf-8').read(); i=s.index('{}), ')+5 if '{}), ' in s else s.index('{',s.index('READINGS33'))
    J=json.loads(s[i:s.rindex('}')+1])
    for k,L in J.items():
        for r in L:
            if isinstance(r,dict) and r.get('la'): T.append((k,'R:'+str(r.get('type')),r['la'],f[-7:-3]))
s=open(W+'data/orations.js',encoding='utf-8').read(); J=json.loads(s[s.index('{'):s.rindex('}')+1])
for k,o in J.items():
    for p in ('or','se','pc','po','sp'):
        v=o.get(p)
        if isinstance(v,list) and v and isinstance(v[0],str): T.append((k,'O:'+p,v[0],o.get('src','')))
print(len(T),'texts'); [lex.update(toks(t[2])) for t in T]
out=[]; none=[]
CON=re.compile(r'\b(per (eumdem |eundem )?dominum( nostrum)?|per christum|qui tecum|qui uiuis|per eumdem|per eundem|cum quo uiuis)\b.*$')
for k,p,t,src in T:
    a=toks(t)
    if p[0]=='O': a=CON.sub('',' '.join(a)).split()
    if not a: continue
    votes=collections.Counter()
    for i in range(len(a)-3):
        for j in ix.get(tuple(a[i:i+4]),())[:60]: votes[(j-i)//12]+=1
    if not votes: none.append((k,p,len(a),t[:60])); continue
    # the best of the likeliest windows
    cand=sorted(votes,key=lambda q:-(votes[q]+votes.get(q+1,0)))[:6]; bestc=None
    for best in cand:
        lo=max(0,best*12-15); hi=min(len(B),best*12+len(a)+60)
        b=B[lo:hi]; sm=difflib.SequenceMatcher(None,a,b,autojunk=False); mb=[m for m in sm.get_matching_blocks() if m.size]
        if not mb: continue
        cov=sum(m.size for m in mb)/len(a)
        if bestc is None or cov>bestc[0]: bestc=(cov,lo,b,sm,mb)
    cov,lo,b,sm,mb=bestc; j0=mb[0].b; j1=mb[-1].b+mb[-1].size
    if cov<.6: none.append((k,p,len(a),'cov %.2f '%cov+t[:60])); continue
    d=[(op,a[i1:i2],b[x1:x2],lo+x1) for op,i1,i2,x1,x2 in sm.get_opcodes() if op!='equal' and not(x2<=j0 or (x1>=j1 and op=='insert') )]
    out.append((k,p,src,round(cov,3),PG[min(lo+j0,len(PG)-1)],d,len(a)))
print('found',len(out),'not found',len(none)); [print('  ?',*x) for x in none]
good=lambda w: lex.get(w,0)>=2 and len(w)>1
for k,p,src,cov,pg,d,n in out:
    for op,a,b,j in d:
        if ''.join(a)==''.join(b): continue
        if op=='replace' and len(a)==len(b):
            for x,y in zip(a,b):
                if x!=y and good(y): print('S',k,p,'sheet',PG[j],x,'<>',y)
        elif op=='replace' and all(good(y) for y in b): print('X',k,p,'sheet',PG[j],' '.join(a)[:80],'<>',' '.join(b)[:80])
        elif op=='delete': print('I',k,p,'sheet',PG[j],'only ours:',' '.join(a)[:120])
