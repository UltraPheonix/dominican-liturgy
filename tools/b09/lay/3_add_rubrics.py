"""add_rubrics.py TREE [FROM TO] [--write]: the rubrics of the book (rubrics09.json) into their days, as notes of the "Full rubrics" view (mark f), one of them (24 June, the Canticle Benedictus) always shown. Each is its own row.
A second run changes nothing. Texts go into 'b' of the day."""
import json,sys,os,re,hashlib
A=[a for a in sys.argv[1:] if a[0]!='-']; T=A[0]; LO,HI=A[1:3] if len(A)>2 else ('2026-12-23','2027-12-31'); W='--write' in sys.argv
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rubrics09.json')))['t']; C=json.load(open(T+'/data/office1909/common.json'))
H={'Mat':'Matutinum','Lau':'Laudes','Pri':'Prima','Ter':'Tertia','Sex':'Sexta','Non':'Nona','Ves':'Vespera','Com':'Completorium'}; pl=lambda s: re.sub('<[^>]+>|⟦[^⟧]*⟧','',s).strip()
D={}
for ds,h,at,la,en,src,*v in J:
    for d in ds:
        if LO<=d<=HI: D.setdefault(d,[]).append((H[h],at,la,en,'' if v else '⟦f⟧'))
n=already=0; bad=[]
for d,L in sorted(D.items()):
    f=T+'/data/office1909/%s.json'%d.replace('-','/',1); s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{}); last={}
    own={mk+'<n>'+la+('' if '</n>' in la else '</n>') for h,at,la,en,mk in L}      # a rubric laid here is not itself a place
    for h,at,la,en,mk in L:
        R=X['h'].get(h)
        if R is None: bad.append((d,h,'no Hour')); continue
        t=mk+'<n>'+la+('' if '</n>' in la else '</n>'); e=mk+'<n>'+en+('' if '</n>' in en else '</n>'); g=lambda r: b.get(r[0],C.get(r[0],''))
        if any(('\n'+t+'\n') in ('\n'+g(r)+'\n') for r in R): already+=1; continue
        first=lambda r: pl(next((l for l in g(r).split('\n') if pl(l)),''))
        if '||' in at:      # inside a piece, after the named line ('hæc Benedictio' after the blessing itself)
            pc,ln=at.split('||'); r=next((r for r in R if first(r).startswith(pc)),None); A=g(r).split('\n') if r else []; E=b.get(r[1],C.get(r[1],'')).split('\n') if r else []
            if ln not in A or len(A)!=len(E): bad.append((d,h,at,la[:40])); continue
            q=A.index(ln)+1+last.get((h,at),0); last[h,at]=last.get((h,at),0)+1; A.insert(q,t); E.insert(q,e)
            for w,x in ((0,'\n'.join(A)),(1,'\n'.join(E))): k=hashlib.sha1((('en' if w else '')+x).encode()).hexdigest()[:10]; b[k]=x; r[w]=k
            n+=1; continue
        if at=='': i=last.get((h,at),0)
        elif at=='END': i=len(R)
        else:
            i=next((k+(at[0]!='<') for k,r in enumerate(R) if g(r) not in own and first(r).startswith(at.lstrip('<'))),None)      # '<': before that piece
            if i is None: bad.append((d,h,at,la[:40])); continue
            i+=last.get((h,at),0) if at[0]!='<' else 0
        k1=hashlib.sha1(t.encode()).hexdigest()[:10]; k2=hashlib.sha1(('en'+e).encode()).hexdigest()[:10]; b[k1]=t; b[k2]=e; R.insert(i,[k1,k2]); n+=1
        last[h,at]=last.get((h,at),0)+1
    if W and json.loads(s)!=X: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(n,'rubrics placed,',already,'stood already,',len(bad),'without place'); [print(*x) for x in bad]
