"""pfparse.py KEY A B [vol]: the page reader's text of a wholly proper feast -> a fix-file entry (flat keys) + a review list"""
import sys,re,json
sys.path.insert(0,'/tmp/w09'); import rd
def raw(vol,a,b):
    L=[]
    for n in range(a,b+1):
        for x in rd.page(vol,n): L.append(x['text'])
    return '\n'.join(L)
SUBS=[(' j. Ego propter te flagellávi',' R. iij. Ego propter te flagellávi'),
 ('IN I. VESPERIS. Omnia de die Octava Corporis Christi sine ulla Memoria. Si tamen contingat hoc Festum habere j. Vesperas, super Psalmum Laudáte púeri. et ceteros in Totis Duplicibus dici solitos dicatur Aña.','AD I. VESPERAS. Super Psalmos Aña.'),
 ('E GREDIMINI','EGREDIMINI'),('F AC nos','FAC nos'),('Q UICUMQUE','QUICUMQUE'),(' R. Ut in caritáte radicáti',' V. Ut in caritáte radicáti'),('OCOR, volúptas','O COR, volúptas')]
def flat(t):
    t=re.sub(r'-\n','',t); t=re.sub(r'\s*\n\s*',' ',t); t=re.sub(r'\s+',' ',t)
    t=re.sub(r'(?<=\s)R[vz]\.(?=\s)','R.',t); t=re.sub(r'(?<=\s)[YF]\.(?=\s)','V.',t); t=re.sub(r'(?<=\s)K\.(?=\s[ivxj]+\.)','R.',t)
    t=re.sub(r'AD (PRIMAM|TERTIAM|SEXTAM|NONAM)(?![.\w])',r'AD \1.',t)
    t=re.sub(r'(?<=\s)X\.(?=\s.{3,150}?\sR\.\s)','V.',t); t=re.sub(r'(?<=\s)Léctio(?=\s[ivxj]+\.)','Lectio',t)
    t=re.sub(r'¶\.\s+([^¶]+?)\s+¶\.\s',r'V. \1 R. ',t); t=re.sub(r'(?<=\s)Ana\.(?=\s)','Aña.',t)
    for a,b in SUBS: t=t.replace(a,b)
    return t
def tidy(s):
    s=re.sub(r'(?<=[a-zæœáéíóú])-(?=[a-zæœáéíóú])','',s); s=re.sub(r'\s+([:;?!])',r'\1',s); s=re.sub(r'\s+,',',',s); s=re.sub(r'(\w)- (\w)',r'\1\2',s); s=s.replace(' ##','').replace('##','').replace('###','')
    s=re.sub(r'\s*Tu autem\.*\s*$','',s); s=re.sub(r'\s*Per\.\.\.\s*$',' Per.',s)
    m=re.match(r'^([A-ZÆŒ]{2,})(\b.*)',s)
    if m: s=m.group(1)[0]+m.group(1)[1:].lower()+m.group(2)
    s=re.sub(r'^O ([A-ZÆŒ]{2,})',lambda q:'O '+q.group(1).lower(),s)
    s=re.sub(r'^([A-NP-ZÆŒ]) ([A-ZÆŒ]{2,})',lambda q:q.group(1)+q.group(2).lower(),s)
    return re.sub(r'\s+',' ',s).strip()
def resp(s):
    s=tidy(s); s=re.sub(r'\s[YFX]\.?\s',' V. ',' '+s+' ').strip(); s=re.sub(r'Gl[óo]r[íi]a\.','Glória.',s)
    a,rest=re.split(r'\s*\*\s*',s,1)
    b,rest=rest.split(' V. ',1)
    v,rest=re.split(r'\s*—\s*|\s+-\s+',rest,1)
    rest=re.sub(r'\s*Benedictio\..*$','',rest)
    rest=re.sub(r'(?<=\.)\s+(?:De |Ex |Sermo |Homil|Léctio |Lectio |Incipit |Sequéntia |Tractátus ).*$','',rest)
    if 'Glória.' in rest: r1,r2=re.split(r'\s*Glória\.\s*',rest,1)
    else: r1,r2=rest,False
    return [a.strip(),b.strip(),[v.strip()],[r1.strip(),(r2.strip() if r2 else False)]]
def short(s):
    """'X, * Allelúia, allelúia. X1. V. Y. Allelúia. Glória. X1.' or without Allelúia -> 5 parts"""
    s=tidy(s).replace(' Y. ',' V. ')
    a,rest=re.split(r'\s*\*\s*',s,1)
    m=re.match(r'(Allelúia, allelúia\.)\s+(.+?)\s+V\.\s+(.+?)\s+(Allelúia\.)\s+Glória\.\s+(.+)$',rest)
    if m: return [a,m.group(1),m.group(3),m.group(4),m.group(2)]
    m=re.match(r'(.+?)\s+(\S+(?: \S+){0,3}\.)\s+V\.\s+(.+?)\s+\2?\s*Glória\.',rest)
    return [a,rest]
def vr(s):
    s=re.sub(r'(^|\s)[YF]\.\s',r'\1V. ',s)
    m=re.search(r'V\.\s*(.+?)\s+R\.\s*(.+?\.)(?=\s|$)',s)
    return [tidy(m.group(1)),tidy(m.group(2))] if m else None
def cap(s):
    s=tidy(s)
    m=re.match(r'^((?:\d+\.\s*)?[A-Z][a-zæ]*\.?\s*(?:[\dIlj]+|[ivxl]+)\.?(?:\s*et\s*\d+\.)?)\s+(.*)$',s)
    return [m.group(1).replace('l','1') if re.search(r'\d',m.group(1)) else m.group(1), tidy(m.group(2))] if m else ['?',s]
def hymn(rawtxt):
    """stanzas from the raw lines: a new verse line starts upper-case after a line that did not end in a hyphen"""
    lines=[l.strip() for l in rawtxt.split('\n') if l.strip()]
    verses=[]; prev_h=False
    for l in lines:
        if verses and (prev_h or not re.match(r'[A-ZÆŒÁÉÍÓÚ]',l)): verses[-1]+=('' if prev_h else ' ')+l
        else: verses.append(l)
        if verses[-1].endswith('-'): verses[-1]=verses[-1][:-1]; prev_h=True
        else: prev_h=False
    st=[]; cur=[]
    for v in verses:
        if re.match(r'^(?:[A-ZÆŒ]{2,}|O [A-ZÆŒ]{2,})',v) and cur: st.append(cur); cur=[]
        cur.append(tidy(v))
    if cur: st.append(cur)
    out=[]
    for x in st:
        if len(x)<4 and sum(syl(l) for l in x)>=26:
            tot=sum(syl(l) for l in x)
            if tot>=52:
                y=resplit(' '.join(x),8); out.append(' / '.join(y[:4])); out.append(' / '.join(y[4:])); continue
            x=resplit(' '.join(x))
        out.append(' / '.join(x))
    return out
VOW=re.compile(r'(?:qu|gu)?[aeiouyæœǽáéíóúýë]+',re.I)
def syl(t):
    n=0
    for m in VOW.finditer(t):
        g=m.group(0).lower(); g=re.sub(r'^(qu|gu)','',g)
        if not g: continue
        n+=1 if len(g)==1 or g in ('æ','œ','au','ae','oe','ǽ') else len(re.findall(r'[aeiouyáéíóúý]|æ|œ',g))-(1 if re.search(r'au|eu',g) else 0)
    return max(n,0)
def resplit(t,k=4):
    W=t.split(); cand=[i for i in range(1,len(W)) if re.match(r'[A-ZÆŒÁÉÍÓÚ]',W[i])]
    tot=syl(t); best=None
    import itertools
    for c in itertools.combinations(cand,k-1):
        b=[0]+list(c)+[len(W)]; parts=[W[b[q]:b[q+1]] for q in range(k)]; n=[syl(' '.join(p)) for p in parts]
        for pat in (([tot/4]*4,[11,11,11,5],[12,12,12,8],[8,7,8,7]) if k==4 else ([tot/k]*k,)):
            sc=sum(abs(a-b) for a,b in zip(n,pat))
            if best is None or sc<best[0]: best=(sc,parts)
    return [' '.join(p) for p in best[1]] if best else [t]

def feast(vol,a,b,start,end=None):
    R=raw(vol,a,b); rx=lambda t: re.compile(re.escape(t).replace('\\ ','\\s+'))
    i=rx(start).search(R).start(); j=(rx(end).search(R,i+10).start() if end else len(R)); R=R[i:j]
    F=flat(R); out={}; rev=[]
    def sec(h1,h2s):
        i=F.find(h1)
        if i<0: return ''
        js=[F.find(h,i+len(h1)) for h in h2s]; js=[x for x in js if x>0]
        return F[i+len(h1):min(js) if js else len(F)]
    HD=['AD I. VESPERAS.','AD MATUTINUM.','IN I. NOCTURNO.','IN II. NOCTURNO.','IN III. NOCTURNO.','AD LAUDES','AD PRIMAM.','AD TERTIAM.','AD SEXTAM.','AD NONAM.','AD II. VESPERAS.','AD COMPLETORIUM.']
    def after(h): return [x for x in HD if x!=h]
    out['_title']=tidy(F[:F.find('AD I. VESPERAS.')])
    V1=sec('AD I. VESPERAS.',after('AD I. VESPERAS.'))
    m=re.search(r'Super Psalmos (?:sola )?Aña\.?\s*(.+?)\s+(?:Psalmus|Capitulum)',V1); out['v1.ant']=tidy(m.group(1)) if m else None
    m=re.search(r'Capitulum\.\s*(.+?)\s+R\.\s',V1); out['v1.cap']=cap(m.group(1)) if m else None
    m=re.search(r'\sR\.\s(.+?)\s+Hymnus\b',V1); out['v1.resp']=(lambda r:[r[0],r[1],r[2][0],r[3][0],r[3][1] or r[3][0]])(resp(m.group(1))) if m else None
    m=re.search(r'Amen\.\s*(.+?)Ad Magnificat',V1) or re.search(r'Hymnus[^.]*\.[^V]*?(V\.\s.+?)Ad Magnificat',V1); out['v1.vr']=vr(m.group(1)) if m else None
    m=re.search(r'Ad Magnificat Aña\.\s*(.+?)\s+Oratio\.',V1); out['v1.magn']=tidy(m.group(1)) if m else None
    m=re.search(r'Oratio\.\s*(.+?\.)\s*(?:Qui vivis|Per)[^.]*\.',V1); out['oratio']=tidy(m.group(0)[len('Oratio.'):]) if m else None
    hi=R.find('Hymnus.'); hj=R.find('Amen.',hi); out['v1.hymn']=hymn(R[hi+7:hj+5])
    MT=sec('AD MATUTINUM.',['IN I. NOCTURNO.'])
    m=re.search(r'Invitatorium\.\s*(.+?)\s+Hymnus',MT); out['mat.invit']=tidy(m.group(1)) if m else None
    mi=R.find('AD MATUTINUM.'); hi=R.find('Hymnus',mi); hj=R.find('Amen.',hi)
    out['mat.hymn']=hymn(R[hi+7:hj+5]) if 'ut in j. Vesperis' not in R[hi:hi+80] else tidy(R[hi+7:R.find('\n',hi+30)])
    nants,nvr,ps=[],[],[]; L={}; RS={}; H={}
    for ni,(h1,h2) in enumerate((('IN I. NOCTURNO.','IN II. NOCTURNO.'),('IN II. NOCTURNO.','IN III. NOCTURNO.'),('IN III. NOCTURNO.','Ante Laudes'))):
        N=sec(h1,[h2,'AD LAUDES'])
        ps.append(re.findall(r'Psalmus (\S+?)\.',N))
        k=re.search(r'\s(?:V|Y|F)\.\s',N); head=N[:k.start()] if k else N
        nants.append([tidy(x) for x in re.findall(r'Aña\.?\s*(.+?)(?=\s+Psalm(?:us|i)\s|\s+Aña\.?\s|\s+(?:V|Y|F)\.\s|$)',head)])
        nvr.append(vr(N[k.start():k.start()+300]) if k else None)
        les=list(re.finditer(r'Lectio (?:[ivxj]+)\.',N))
        if k and les:
            m2=re.search(r'R\.\s*.+?\.(?=\s)',N[k.end():]); ve=k.end()+(m2.end() if m2 else 0)
            out.setdefault('_pre',{})[str(3*ni+1)]=tidy(N[ve:les[0].start()])
        for li,lm in enumerate(les):
            n=str(3*ni+li+1); seg=N[lm.end(): les[li+1].start() if li+1<len(les) else len(N)]
            pre=N[(les[li-1].end() if li else (N.find(' R. ',k.end())>0 and k.end()) or 0):lm.start()]
            rr=re.search(r'\sR\.\s*[ivxj]+\.\s*(.+)$',seg)
            L[n]=seg[:rr.start()] if rr else seg; RS[n]=rr.group(1) if rr else None
            if rr and li+1<len(les):
                m3=re.search(r'(?<=\.)\s+((?:De |Ex |Sermo |Homil|Léctio |Incipit |Sequéntia |Tractátus ).*)$',rr.group(1))
                if m3: out.setdefault('_pre',{})[str(int(n)+1)]=tidy(m3.group(1))
            H[n]=lm.group(0)
        out['_raw_noct%d'%(ni+1)]=N[:600]
    out['psalms']=ps; out['mat.nants']=nants; out['mat.nvr']=nvr; out['_L']=L; out['_R']=RS
    LA=sec('AD LAUDES',['AD PRIMAM.','AD TERTIAM.'])
    out['laud.ant']=[tidy(x) for x in re.findall(r'\s[1-5]\.\s(.+?)(?=\s+Psalmus Dóminus|\s+[2-5]\.\s|\s+Capitulum)',LA)][:5]
    m=re.search(r'Capitulum\.\s*(.+?)\s+Hymnus',LA); out['laud.cap']=cap(m.group(1)) if m else None
    li=R.find('AD LAUDES'); hi=R.find('Hymnus',li); hj=R.find('Amen.',hi); out['laud.hymn']=hymn(R[hi+7:hj+5])
    m=re.search(r'Amen\.\s*(.+?)Ad Benedictus',LA); out['laud.vr']=vr(m.group(1)) if m else None
    m=re.search(r'Ad Benedictus Aña\.\s*(.+?)\s+Oratio',LA); out['laud.bened']=tidy(m.group(1)) if m else None
    m=re.search(r'Ante Laudes\s*(.+?)(?:AD LAUDES|##)',F); out['al']=vr(m.group(1)) if m else None
    out['_prime']=sec('AD PRIMAM.',['AD TERTIAM.'])
    for h,k_ in (('AD TERTIAM.','tert'),('AD SEXTAM.','sext'),('AD NONAM.','non')):
        S=sec(h,after(h)); out['_'+k_]=S
    out['_v2']=sec('AD II. VESPERAS.',['AD COMPLETORIUM.'])
    out['_compl']=sec('AD COMPLETORIUM.',['§§§'])
    return out

ROM={'I':1,'l':1}
def psn(x):
    x=x.replace('I','1').replace('l','1').replace('r','1').replace('o','0').replace('O','0')
    return int(x) if x.isdigit() else None
def short5(s):
    s=tidy(s).replace(' Y. ',' V. ')
    a,rest=re.split(r'\s*\*\s*',s,1)
    if rest.startswith('Allelúia'):
        m=re.match(r'(Allelúia,? allelúia\.)\s+(.+?)\s+V\.\s+(.+?)\s+(Allelúia\.)\s+Glória\.\s+(.+)$',rest)
        return [a,m.group(1),m.group(3),m.group(4),m.group(5)] if m else None
    # 'Y. X'. V. Z. Y'. Glória. X''.'
    m=re.match(r'(.+?\.)\s+(.+?\.)\s+V\.\s+(.+?\.)\s+(.+?\.)\s+Glória\.\s+(.+?\.)\s*$',rest)
    return [a,m.group(1),m.group(3),m.group(4),m.group(5)] if m else None
def mkentry(o,pages):
    E={'pages':pages,'machine':True,'common':'mart'}
    for k in ('v1.ant','v1.cap','v1.resp','v1.vr','v1.magn','oratio','v1.hymn','mat.invit','mat.hymn','mat.nants','mat.nvr','laud.ant','laud.cap','laud.hymn','laud.vr','laud.bened','al'):
        if o.get(k): E[k]=o[k]
    if isinstance(E.get('oratio'),str): E['oratio']=tidy(E['oratio'])
    E['psalms']=[[psn(x) for x in g] for g in o['psalms']]
    L,H,RS={},{},{}
    for n,t in o['_L'].items():
        t=t.strip(); cap_=None
        m=re.match(r'^Cap\.\s*(\S+?\.?)\s+(.*)$',t,re.S)
        if m: cap_=m.group(1); t=m.group(2)
        if n=='7':
            g=re.match(r'^(IN illo.+?Et réliqua\.)\s+(Homil\S+ .+?\))\s+(.*)$',t,re.S)
            if g: E['gospel7']=tidy(g.group(1)).replace('In illo','In illo'); E['homily7']=tidy(g.group(2)); t=g.group(3)
        L[n]=tidy(t)
        H[n]=((o.get('_pre') or {}).get(n,'')+' ' if (o.get('_pre') or {}).get(n) else '')+'Lectio %s.'%{'1':'j','2':'ij','3':'iij','4':'iv','5':'v','6':'vj','7':'vij','8':'viij','9':'ix'}[n]+(' Cap. %s'%cap_ if cap_ else '')
    for n,t in o['_R'].items():
        try: RS[n]=resp(t) if t else None
        except Exception: RS[n]=None
    E['lessons']=L; E['lesson_heads']=H; E['resp']=RS
    for k_,S in (('tert',o['_tert']),('sext',o['_sext']),('non',o['_non'])):
        X={}
        m=re.search(r'Capitulum\.\s*(.+?)\s+R\.\s',S)
        if m: X['cap']=cap(m.group(1))
        else:
            m=re.search(r'Capitulum\s+(.+?ut in Laudibus\.)',S)
            if m: X['cap']=tidy(m.group(1))
        m=re.search(r'\sR\.\s(.+?Glória\.\s.+?\.)\s',S+' ')
        if m: X['rb']=short5(m.group(1))
        rest=S[m.end():] if m else S
        X['vr']=vr(rest); E[k_]=X
    m=re.search(r'R\.\s*Jesu Christe\.\s*V\.\s*(.+?\.)',o['_prime'])
    if m: E['prime']={'rb_vr':'℟. Jesu Christe. ℣. %s'%tidy(m.group(1))}
    V=o['_v2']; ps=[psn(x) for x in re.findall(r'Psalmus (\S+?)\.',V)]
    if len(ps)==5 and all(ps): E['psalms_v2']=ps
    m=re.search(r'Aña\.\s*(.+?)\s+(?:Capitulum|Psalmus)',V); E['v2.ant']=tidy(m.group(1)) if m else None
    m=re.search(r'Capitulum\s+(.+?)(?:,? et Hymnus|\.\s+Hymnus)',V); E['v2.cap']=(tidy(m.group(1))+', ut in j. Vesperis.') if m else None
    m=re.search(r'Hymnus\s+(.+?)\s*,?\s*ut in j\. Vesperis',V); E['v2.hymn']=(tidy(m.group(1)).rstrip('.,')+'., ut in j. Vesperis.') if m else None
    m=re.search(r'((?:V|Y|F)\.\s*.+?R\.\s*.+?\.)\s+Ad Magnificat',V); E['v2.vr']=vr(m.group(1)) if m else None
    m=re.search(r'Ad Magnificat Aña\.\s*(.+?)\s+Oratio',V); E['v2.magn']=tidy(m.group(1)) if m else None
    return E

def post(E):
    s=json.dumps(E,ensure_ascii=False)
    s=s.replace('#','').replace('Ambrósií Épíscopi','Ambrósii Epíscopi').replace('piíssíme','piíssime')
    E=json.loads(s)
    for k in ('v1.hymn','mat.hymn','laud.hymn'):
        if isinstance(E.get(k),list) and E[k]:
            E[k]=[re.sub(r' / Amen\.$',' Amen.',x) for x in E[k]]
    for n,t in list(E['lessons'].items()):
        m=re.match(r'^(\([^)]{3,80}\))\s+(.*)$',t)
        if m:
            E['lessons'][n]=tidy(m.group(2)); h=E['lesson_heads'][n]; E['lesson_heads'][n]=re.sub(r'(Lectio [ivxj]+\.)',m.group(1)+r' \1',h,1)
    for h in ('tert','sext','non'):
        c=(E.get(h) or {}).get('cap')
        if isinstance(c,list) and c[0]=='?': E[h]['cap']=c[1].replace(', ut in Laudibus.','. ut in Laudibus.')
    return E
