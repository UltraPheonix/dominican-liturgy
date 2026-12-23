import pymupdf,glob,re,sys,json,unicodedata
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
d=pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%{'1':'prior','2':'posterior'}[v])[0])
fo=lambda s:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')) if not unicodedata.combining(c)))
B='/tmp/wt-push2/data/office1909'; S=[]
C=json.load(open(B+'/common.json')); S+=[fo(re.sub('<[^>]+>|⟦[^⟧]*⟧','',x)) for x in C.values() if isinstance(x,str)]
for f in glob.glob(B+'/202?/*.json'): S+=[fo(re.sub('<[^>]+>|⟦[^⟧]*⟧','',x)) for x in (json.load(open(f)).get('b') or {}).values() if isinstance(x,str)]
K=set(); n=9
for s in set(S):
    for i in range(len(s)-n+1): K.add(s[i:i+n])
RX=re.compile(r'(?i)\b(dica[nt]*tur|fi[au]t|fiant|dicuntur|dicitur|legatur|legantur|evener[a-z]*|notat[a-z]+|omitt[a-z]+|transfer[a-z]+|habuerit|repet[a-z]+|celebr[ae]tur|termin[a-z]+tur|sumatur|pag\.)')
for p in range(a,b+1):
    t=d[p-1].get_text(); t=re.sub(r'-\s*\n\s*','',t).replace('\n',' ')
    for s in re.split(r'(?<=[.:]) (?=[A-Z¶T«])',t):
        if len(s)<25 or not RX.search(s): continue
        x=fo(s)
        if len(x)<20: continue
        c=sum(x[i:i+n] in K for i in range(len(x)-n+1))/(len(x)-n+1)
        if c<.55: print(p,round(c,2),s[:230])
