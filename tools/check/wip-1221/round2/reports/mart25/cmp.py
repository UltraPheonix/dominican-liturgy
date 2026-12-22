from cls import *
import sys
OUT='/mnt/user-data/uploads/overnight/qc1221/mart25/out.jsonl'
def load(f=OUT):
    P={}
    for l in open(f):
        d=json.loads(l); q=d['q'].split(); P[(int(q[1]),'L' if q[2]=='0' else 'R')]=unicodedata.normalize('NFC',d['text'])
    return P
MON='(?:Janu|Febru|M[aá]r[tc]|Apr[ií]l|M[aá][ij]|J[uú]n|J[uú]l|Aug|Sept|Oct|Nov|Dec|Jan)'
DL=re.compile(r'^(?:\W*\d{1,2}\W*\s*)?(?:[A-ZÁÉÍÓÚa-zæéóíáú]+\s+){0,3}(?:Kal[eé]nd|N[oó]n[ai]|Id[uúi])\w*\s+'+MON+r'\w*\W*(?:Lu|$|\s*[\.…])',re.I)
TAB=re.compile(r'^(?:[\d\s*.,|]+|(?:[a-zA-Z]\s+){5,}[a-zA-Z]?|[A-Z]\s+\S{1,6}|\W*\d{1,3}\W*|(?:JANUARIUS|FEBRUARIUS|MARTIUS|APRILIS|MAJUS|MAIUS|JUNIUS|JULIUS|AUGUSTUS|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER)[\s\d]*|[\d\s]*(?:JANUARIUS|FEBRUARIUS|MARTIUS|APRILIS|MAJUS|MAIUS|JUNIUS|JULIUS|AUGUSTUS|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER))\s*$')
def entries(P):
    """days split by date line: {seq: [(page,side,para)]}"""
    order=[(n,s) for n in range(17,186) for s in 'LR']; E=[];cur=None
    for ps in order:
        if ps not in P: cur=None; E.append(('GAP',ps,[])); continue
        first=True
        for l in re.split(r'\n+',P[ps]):
            l=l.strip()
            if not l: continue
            if DL.match(nfd(l)) and len(l)<110: cur=(l,ps,[]); E.append(cur); first=False; continue
            if TAB.match(l): continue
            if cur is None: cur=('PRE',ps,[]); E.append(cur)
            cur[2].append((ps,l,first)); first=False
    return E
sys.path.insert(0,'/tmp/wt-mart/tools/office/mart25')
import datetime
ROM={'pridie':2,'tertio':3,'quarto':4,'quinto':5,'sexto':6,'septimo':7,'octavo':8,'nono':9,'decimo':10,'undecimo':11,'duodecimo':12,'tertiodecimo':13,'quartodecimo':14,'quintodecimo':15,'sextodecimo':16,'decimoseptimo':17,'decimooctavo':18,'decimonono':19}
def date_key(t):
    t=re.sub(r'[^a-z ]',' ',nfd(t.lower()).split('lun')[0]); m=next((i+1 for i,x in enumerate('januar februar mart april ma jun jul august septemb octob novemb decemb'.split()) if re.search(r'\b'+x+('[ij]' if x=='ma' else ''),t)),None)
    if not m: return None
    non,ides=(7,15) if m in(3,5,7,10) else (5,13)
    if 'kalendis' in t: return '%02d-01'%m
    if 'nonis' in t: return '%02d-%02d'%(m,non)
    if 'idibus' in t: return '%02d-%02d'%(m,ides)
    w=re.sub(r'(nonas|idus|kalendas).*','',t).replace(' ',''); w=next((o for o in sorted(ROM,key=len,reverse=True) if o in w),None)
    if not w: return None
    n=ROM[w]
    return '%02d-%02d'%(m,non-n+1) if 'nonas' in t else '%02d-%02d'%(m,ides-n+1) if 'idus' in t else (datetime.date(2027,m,1)-datetime.timedelta(n-1)).strftime('%m-%d')
def dots(P):
    D={}
    for dl,ps,L in entries(P):
        k=None if dl in('GAP','PRE') else date_key(dl)
        if k is None:
            if dl!='GAP': D.setdefault('?%d%s'%ps,(dl,L))
            continue
        if k in D: k=k+'b'
        D[k]=(dl,L)
    for a,b,w in (('01-30','01-31','Sancti Petri Nolásci'),('10-12','10-13','Edu')):
        if a in D and b not in D:
            dl,L=D[a]; i=next((i for i,x in enumerate(L) if w in x[1]),None)
            if i is not None: l=L[i]; j=l[1].index(w); D[b]=('split',[(l[0],l[1][j:],False)]+L[i+1:]); D[a]=(dl,L[:i]+([(l[0],l[1][:j],l[2])] if j else []))
    return D
def dtoks(L):
    """tokens with paragraph index; page breaks joined"""
    out=[];p=0
    for ps,l,first in L:
        ws=l.split()
        if out and first:   # continuation over a page
            if out[-1][0].endswith('-'): out[-1]=(out[-1][0][:-1]+ws[0],out[-1][1],out[-1][2]); ws=ws[1:]; 
            elif not re.search(r'[.»)]\W*$',out[-1][0]) or not re.match(r'[A-ZÆŒ«]',ws[0]): pass
            else: p+=1
        elif out and out[-1][0].endswith('-') and len(ws)>0: out[-1]=(out[-1][0][:-1]+ws[0],out[-1][1],out[-1][2]); ws=ws[1:]
        elif out and re.search(r'[.»)]\W*$',out[-1][0]) and re.match(r'[«]?[A-ZÆŒ⟪]',ws[0]): p+=1
        for w in ws: out.append((w,p,ps))
    return out
def ddiff(k,L):
    st=site_tokens(k); dt=dtoks(L); a=[x[0] for x in st]; b=[x[0] for x in dt]; out=[]; M={}
    for op,i1,i2,j1,j2 in align(a,b):
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for i,j in zip(range(i1,i2),range(j1,j2)):
                M[i]=j
                if a[i]!=b[j]: out.append((i,i+1,a[i],b[j],j))
        elif op=='insert': out.append((i1,i1,'',' '.join(b[j1:j2]),j1))
        else: out.append((i1,i2,' '.join(a[i1:i2]),' '.join(b[j1:j2]),j1))
    # paragraphs
    par=[]
    for i in range(1,len(st)):
        if i in M and i-1 in M:
            sb=st[i][1]!=st[i-1][1]; db=dt[M[i]][1]!=dt[M[i-1]][1]
            if sb!=db: par.append((i,'site break' if sb else 'dots break',a[i-1]+' | '+a[i]))
    return st,dt,M,out,par
if __name__=='__main__':
    P=load(); D=dots(P); print(sorted(D)); 
    for k in sys.argv[1:]:
        st,dt,M,o,par=ddiff(k,D[k][1]); print('==',k,D[k][0],'|',T[k]['date_line'])
        for x in o: print('  ',x)
        for x in par: print('  P',x)
