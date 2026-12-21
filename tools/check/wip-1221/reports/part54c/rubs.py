import re,sys
A,B=int(sys.argv[1]),int(sys.argv[2])
KW=re.compile(r'\b(dica\w*|dicit\w*|dicu\w*|dicend\w*|fia\w*|fit|fiun\w*|omitt\w*|omiss\w*|supra|infra|nisi|quando|tempore paschali|t\. ?p\.|pag\.|p\. ?\d+|sicubi|legan?tur|sumitur|sumuntur|sumantur|celebr\w+tur|transfer\w*|adda\w*|addit\w*|notat\w*|habuerit|servetur|memoria|commemor\w*|conclud\w*|termin\w*|praeter|excepto|exceptis|proprius|communi|psalmi de|cetera)\b',re.I)
AC=re.compile('[áéíóúýǽÁÉÍÓÚǼ]')
def na(s): return s.replace('æ','ae').replace('Æ','Ae').replace('œ','oe')
n=None; cur=[]
def rub(seg):
    w=[x for x in re.findall(r"[A-Za-zÀ-ÿǽæœŒÆ]+",seg)]
    lw=[x for x in w if len(x)>=6]
    if not lw: return False
    acc=sum(1 for x in lw if AC.search(x))
    return acc/len(lw)<0.34
def flush(cat,t):
    if not t.strip(): return
    t=re.sub(r'-\n','',t).replace('\n',' ')
    segs=re.split(r'(?<=[.:;?!])\s+(?=[A-ZÆ¶(])',t); out=[]
    nx=0
    for s in segs:
        if '¶' in s or (KW.search(na(s)) and rub(s)): out.append(s.strip()[:500]); nx=1
        elif nx: 
            out.append(s.strip()[:110]); nx=0 if len(s)>25 else 1
        elif out and out[-1]!='…': out.append('…')
    out=[o for i,o in enumerate(out)]
    if any(o!='…' for o in out): print('%s %s| %s'%(n,cat,' '.join(out).strip('… ')))
for l in open('book.txt'):
    if l.startswith('@@@'): 
        if n and A<=n<=B and cur: flush(cur[0],cur[1])
        cur=[]; n=int(l.split()[1]); continue
    if n is None or n<A or n>B: continue
    m=re.match(r'\[(....?)\] (.*)',l,re.S)
    if m and m.group(1) in('Page','Text','Sect','List','Titl','Foot','Capt','Tabl','?','Form','Pict'):
        if cur: flush(cur[0],cur[1])
        cur=[m.group(1)[0],m.group(2)]
    elif cur: cur[1]+=l
