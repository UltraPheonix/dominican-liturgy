"""nat.py: Christmas-octave saints of the 1909 Breviary (vol. 1 pdf 834-863) from the page reader into Office pieces"""
import json,re,sys
sys.path.insert(0,'/tmp/w09'); import rd
RANGES={'1226':(834,841,'DIE XXVI.','DIE XXVII.'),'1227':(840,848,'DIE XXVII.','DIE XXVIII.'),'1228':(847,858,'DIE XXVIII.','DIE XXIX.'),'1229':(857,864,'DIE XXIX.','DIE XXXI.')}
def cl(t): t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'\s+',' ',t).strip(); t=re.sub(r'^#+\s*','',t); return t
def blocks(day):
    a,b,s,e=RANGES[day]; B0=[cl(x['text']) for p in range(a,b+1) for x in rd.page(1,p)]; B=[]
    for t in B0:
        if not t.startswith('R.') and (' GLORIA tibi' in t or re.search(r'Amen\. V\. ',t) or re.search(r'\. Oratio\.$',t)):
            for u in re.split(r'(?= GLORIA tibi)|(?<=Amen\.) (?=V\. )|(?<=\.) (?=Oratio\.$)',t): B.append(u.strip())
        else: B.append(t)
    i=next(i for i,t in enumerate(B) if t.startswith(s)); j=next((i2 for i2,t in enumerate(B) if i2>i and t.startswith(e)),len(B))
    return B[i:j], B[j:j+60]
def vr(t):
    m=re.match(r'^[VY]\.\s*(.*?)\s+(?:R|K|Ey|lv|Ek|1\$)\.\s*(.*)$',t); return [m.group(1),m.group(2)] if m else None
def memoriae(B):
    """memoriae at the head of a day (its I Vespers): [{title, ant, vr, oratio}]"""
    out=[];cur=None;i=0
    while i<len(B):
        t=B[i]
        if t.startswith('AD MATUTINUM'): break
        m=re.match(r'^(?:Ad Memoriam )?Aña\.\s*(.*)$',t)
        if m: cur={'title':None,'ant':m.group(1)}; out.append(cur)
        elif t.startswith('Memoria de'): cur={'title':t.rstrip(' :')}; out.append(cur)
        elif re.match(r'^[VY]\. ',t) and cur is not None: cur['vr']=vr(t)
        elif t.startswith('Oratio') and cur is not None:
            r=t[len('Oratio'):].strip(' .')
            if r: cur['oratio']=r
            else: i+=1; cur['oratio']=B[i] if i<len(B) else None; 
            while i+1<len(B) and re.match(r'^[a-zæœáéíóú]',B[i+1]): i+=1; cur['oratio']+=' '+B[i]
        i+=1
    for c in out:
        if c.get('title') is None: c['title']='Memoria'
        if 'ant' not in c and c.get('title'): pass
    # 'Memoria de Nativitate :' followed by 'Aña.' line: merge
    m2=[]
    for c in out:
        if m2 and m2[-1].get('title','').startswith('Memoria de') and 'ant' not in m2[-1] and c['title']=='Memoria': m2[-1].update({k:v for k,v in c.items() if k!='title'}); continue
        m2.append(c)
    return m2
def section(B,start,stop):
    i=next((k for k,t in enumerate(B) if re.match(start,t)),None)
    if i is None: return []
    j=next((k for k in range(i+1,len(B)) if re.match(stop,B[k])),len(B)); return B[i:j]
def parse_hour(S):
    """cap, hymn, vr, resp (short), bened/magn, oratio, ants, commem"""
    o={}; i=0; ants=[]; com=[]; cur=None
    while i<len(S):
        t=S[i]
        m=re.match(r'^(\d)\. (.*)$',t)
        if m and not cur: a=re.sub(r'\s*Psalmus .*$','',m.group(2)); ants.append(a); i+=1; continue
        if t.startswith('Memoria de'): cur={'title':t.rstrip(' :')}; com.append(cur); i+=1; continue
        if cur is not None:
            m=re.match(r'^Aña\.\s*(.*)$',t)
            if m: cur['ant']=m.group(1)
            elif re.match(r'^[VY]\. ',t): cur['vr']=vr(t)
            elif t.startswith('Oratio'):
                r=t[6:].strip(' .'); 
                if not r: i+=1; r=S[i]
                cur['oratio']=r
                while i+1<len(S) and re.match(r'^[a-zæœáéíóú]',S[i+1]): i+=1; cur['oratio']+=' '+S[i]
            i+=1; continue
        m=re.match(r'^Capitulum\.?\s*(.*)$',t)
        if m:
            ref=m.group(1).strip()
            if re.search(r'ut (in|ad) ',ref): o['cap_ref']=ref
            else: i+=1; o['cap']=[ref,S[i]]
            i+=1; continue
        if t.startswith('Hymnus'):
            i+=1; st=[]
            while i<len(S) and not re.match(r'^[VY]\. ',S[i]): st.append(S[i]); i+=1
            o['hymn']=st; continue
        m=re.match(r'^(?:R|K)\. (.*)$',t)
        if m: o['resp']=m.group(1); i+=1; continue
        if re.match(r'^[VY]\. ',t):
            v=vr(t)
            if v is None and i+1<len(S): v=vr(t+' '+S[i+1]); i+=1
            if v and re.search(r' Oratio\b.*$',v[1]): o['oratio_ref']=re.search(r'Oratio\b.*$',v[1]).group(0); v[1]=re.sub(r'\s*Oratio\b.*$','',v[1])
            o['vr']=v; i+=1; continue
        m=re.match(r'^Ad (Benedictus|Magnificat) Aña\.\s*(.*)$',t)
        if m: o['bened' if m.group(1)=='Benedictus' else 'magn']=m.group(2); i+=1; continue
        if t.startswith('Oratio'):
            r=t[6:].strip(' .')
            if r and not re.search(r'ut (in|ad) ',r): o['oratio']=r
            elif r: o['oratio_ref']=r
            else:
                i+=1; o['oratio']=S[i]
                while i+1<len(S) and re.match(r'^[a-zæœáéíóú]',S[i+1]): i+=1; o['oratio']+=' '+S[i]
            i+=1; continue
        o.setdefault('rub',[]).append(t); i+=1
    if ants: o['ants']=ants
    if com: o['commem']=com
    return o
def day(d):
    B,nxt=blocks(d)
    L=section(B,r'^AD LAUDES',r'^AD TERTIAM'); T=section(B,r'^AD TERTIAM',r'^AD SEXTAM'); S=section(B,r'^AD SEXTAM',r'^AD NONAM'); N=section(B,r'^AD NONAM',r'^AD II\. VESPERAS'); V=section(B,r'^AD II\. VESPERAS',r'^PER OCTAVAM|^DIE ')
    return {'head':memoriae(B[:40]),'laud':parse_hour(L[1:]),'terce':parse_hour(T[1:]),'sext':parse_hour(S[1:]),'none':parse_hour(N[1:]),'v2':parse_hour(V[1:]),'next_head':memoriae(nxt)}
if __name__=='__main__':
    R={d:day(d) for d in RANGES}
    json.dump(R,open('/tmp/p9/nat.json','w'),ensure_ascii=False,indent=1)
    for d,x in R.items():
        print('=====',d)
        for k,v in x.items(): print(' ',k,json.dumps(v,ensure_ascii=False)[:600])
