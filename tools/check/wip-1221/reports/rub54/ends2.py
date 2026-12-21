from ends import *
NS={}
exec(open('/tmp/qc/out/rub54/scan.py').read(),NS)
pt=NS['pt']
def na2(s): 
    s=na(s).lower().replace('j','i'); return re.sub(r'[^a-z ]+',' ',s)
book=[]
for n in range(80,2080):
    book.append((n,re.sub(r'\s+',' ',na2(pt(n)))))
B=' '.join(t for n,t in book)
def typ(e):
    k=na2(e); k=re.sub(r'\s+',' ',k).strip()
    t='T' if k.startswith('per dominum') else 'E' if k.startswith('per eumdem') else 'TV' if k.startswith('qui tecum') else 'VI' if k.startswith('qui vivis') else 'C' if k.startswith('per christum') else '?'+k[:20]
    L='S' if (k.startswith('per christum') or k.startswith('per eumdem christum') or re.search(r'regna[ts] per omnia',k)) else 'L'
    if t=='C': t='T'
    if 'eiusdem' in k: t+='+eiusdem'
    return t,L
prs=defaultdict(lambda:defaultdict(list)); pos=[]
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    for h in HRS:
        seq=[]
        for hd,ls in blocks(x,h):
            if hd!='Oratio' and not hd.startswith('Memoria'): continue
            for f,l in ls:
                if l.startswith(('<r>','<n>','<h>')): continue
                if len(l)<60: continue
                e=ending(l)
                if e.startswith('NONE'): 
                    m=re.search(r'[^:,;.]{0,60}(?:qui tecum vivit|cum vivit|regnat|Christum Dóminum nostrum).*$',l); e2=m.group(0) if m else e
                    seq.append((hd,'?',('L' if 'unitáte' in e2 else 'S'),l)); prs[nk(l)[:60]]['?'+e2[:70]].append((str(d),h)); continue
                t,L=typ(e); body=re.sub('<.*?>','',l); body=body[:body.rfind(e)]
                seq.append((hd,t,L,l)); prs[nk(body)[-45:]][t].append((str(d),h))
        if h in('Laudes','Vespera','Matutinum') and seq:
            for i,s in enumerate(seq):
                exp='L' if i in(0,len(seq)-1) else 'S'
                if s[2]!=exp: pos.append((str(d),h,i+1,len(seq),s[0][:50],s[2]))
if __name__=='__main__':
    print('POSITION'); 
    for p in pos: print(p)
    print('CONSIST')
    for k,v in prs.items():
        if len(v)>1: print(k,{a:(len(b),b[:3]) for a,b in v.items()})
    print('BOOK')
    n=0; nf=0
    for k,v in prs.items():
        if any(a.startswith('?') for a in v): print('SPEC',k,{a:len(b) for a,b in v.items()}); continue
        kk=re.sub(r'\s+',' ',k).strip().split(' ',1)[-1]
        found=set()
        for m in re.finditer(re.escape(kk),B):
            r=B[m.end():m.end()+40].strip()
            c='E' if r.startswith('per eumdem') else 'T' if r.startswith('per') else 'TV' if r.startswith('qui tecum') else 'VI' if r.startswith('qui vivis') else '-'+r[:15]
            if 'eiusdem' in r: c+='+eiusdem'
            found.add(c)
        n+=1
        if not found: nf+=1; print('NOTFOUND',kk,dict((a,b[:1]) for a,b in v.items())); continue
        for a in v:
            aa=a
            if aa not in found: print('DIFF',kk,'| site',a,'| book',found,v[a][:4],len(v[a]))
    print(n,nf)
