#!/usr/bin/env python3
"""data/pointing.js: where the voice bends in the prayers of the Office (js/tones.js prayer, js/mtones.js orationProc). The Breviary prints
only a colon; the Missal of the Order points every prayer (";" the flexio, ":" the elevatio: Processionarium 1913 p. 405, 2°), so a prayer
which both books have is sung as the Missal points it, also where only the name of the Saint differs. The others: manual.txt.
Key: a hash of the letters of the sentence; value: the number of the word (from 0) and its mark. Run after new prayers come into the
Office: python3 tools/chant/pointing/pointing.py (lists what has no pointing; those are sung with the marks which the Breviary prints)"""
import json,re,unicodedata,difflib,collections,os,subprocess
H=os.path.dirname(os.path.abspath(__file__))+'/'; W=H+'../../../'
J=json.loads(subprocess.run(['node',H+'dump_prayers.js'],capture_output=True,text=True,check=True).stdout); P=J['prayers']; M=J['missal']
CON=re.compile(r'\s*\b(Per (eúmdem |eúndem |eumdem |eundem )?(Dóminum|Christum)\b.*|Qui (vivis|vivit|tecum|cum|unus)\b.*|Quem? .{0,3}$)$')
def nw(w):
    w=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i')
    return re.sub('[^a-z]','',w)
def body(t):
    t=re.sub(r'[✠✙]','',t); t=re.sub(r'\s+',' ',t).strip()
    # the conclusion: the last "Per Dóminum / Per Christum / Qui vivis ... " that begins a sentence or stands after a stop
    m=None
    for x in re.finditer(r'(?:^|[.,;:]\s+)(?=(Per (?:eúmdem |eúndem |eumdem |eundem )?(?:Dóminum|Christum)\b|Qui (?:vivis|vivit|tecum|cum Patre|cum eódem|cum Deo)|qui (?:vivis|vivit) et regn))',t): m=x if m is None or x.end()>len(t)*.3 and m.end()<len(t)*.3 else m
    return t[:m.start()] if m and m.start()>30 else t
def toks(t):
    out=[]
    for w in t.split(' '):
        n=nw(w)
        if not n:
            if out and re.search('[;:]',w): out[-1][1]=re.search('[;:]',w)[0]
            continue
        k=re.search(r'([;:,.?!†‡])[”"»)]*$',w); out.append([n,k[1] if k else '',w])
    return out
MS=[]
for p,t in M:
    b=toks(body(t)); 
    if len(b)>=6 and any(k in ';:' and k for n,k,w in b[:-1]): MS.append((p,b,[n for n,k,w in b]))
EX={}
for p,b,n in MS: EX.setdefault(''.join(n),(p,b))
# one sentence at a time (the three prayers after Fidélium stand in one text)
SP=re.compile(r'(?<=[a-záéíóúǽæ]\.)\s+(?=[A-ZÁÉÍÓÚÆ])')
Q=[];seenq={}
for q in P:
    for z in SP.split(body(q['text'])):
        k=(q['off'],re.sub(r'\W','',z))
        if k in seenq: seenq[k]['n']+=q['n']; continue
        seenq[k]=x=dict(q,text=z); Q.append(x)
P=Q
M2=[]
for p,t in M:
    for z in SP.split(body(t)): M2.append((p,z))
MS=[];EX={}
for p,t in M2:
    b=toks(t)
    if len(b)>=6 and any(k in ';:' and k for n,k,w in b[:-1]): MS.append((p,b,[n for n,k,w in b]))
for p,b,n in MS: EX.setdefault(''.join(n),(p,b))
res=collections.Counter(); OUT=[]
idx=collections.defaultdict(set)
for i,(p,b,n) in enumerate(MS):
    for a in range(len(n)-1): idx[n[a]+' '+n[a+1]].add(i)
for q in P:
    if q['off']=='office' : r='1954'
    else: r='1909'
    b=toks(q['text']); n=[x[0] for x in b]; key=''.join(n); q['w']=b
    if len(n)<6: res[r,'short']+=1; q['st']='short'; continue
    if key in EX:
        mp,mb=EX[key]; marks={}; # same letters: align by words (they may be divided otherwise)
        mn=[x[0] for x in mb]
        st='exact'
    else:
        c=collections.Counter()
        for a in range(len(n)-1):
            for i in idx.get(n[a]+' '+n[a+1],()): c[i]+=1
        best=(0,None)
        for i,_ in c.most_common(8):
            s=difflib.SequenceMatcher(None,n,MS[i][2],autojunk=False); rr=s.ratio()
            if rr>best[0]: best=(rr,i)
        if best[0]>=.8: mp,mb,mn=MS[best[1]]; st='near %.2f'%best[0]
        else: res[r,'open']+=1; q['st']='open'; q['best']=round(best[0],2); continue
    marks=[]; ok=True
    s=difflib.SequenceMatcher(None,n,mn,autojunk=False); mp2={}
    for tag,i1,i2,j1,j2 in s.get_opcodes():
        if tag=='equal' or (i2-i1)==(j2-j1):
            for k in range(j2-j1): mp2[j1+k]=i1+k
    for j,x in enumerate(mb[:-1]):
        if x[1] in (';',':') and x[1]:
            if j in mp2: marks.append((mp2[j],x[1]))
            else: ok=False
    q['st']=st if ok else 'lost'; q['marks']=marks; q['src']=mp; res[r,st.split()[0] if ok else 'lost']+=1
print(res)
MAN=[]
for l in open(H+'manual.txt',encoding='utf-8'):
    if l.strip() and l[0]!='#':
        a,b=l.rsplit('|',1); MAN.append([''.join(nw(w) for w in a.split()),a.strip(),[(nw(w),w[-1]) for w in b.split()],0])
MAN.sort(key=lambda x:-len(x[0]))
def fnv(s):
    h=2166136261
    for c in s: h=((h^ord(c))*16777619)&0xffffffff
    return h
T={}; full={}; opened=[]
for q in P:
    w=q['w']; n=[x[0] for x in w]; key=''.join(n)
    if len(n)<6: continue
    man=next((m for m in MAN if key.startswith(m[0]) and (not m[1].endswith(('.',';')) or q['text'].count(m[1][-12:]) )),None)
    if man:
        marks=[]; at=0
        for word,mk in man[2]:
            k=next((i for i in range(at,len(n)) if n[i]==word),None); assert k is not None,(man[1],word); marks.append((k,mk)); at=k+1
        man[3]=1
    elif 'marks' in q and q['st']!='lost': marks=q['marks']
    else:
        opened.append(q); continue
    if marks and marks[-1][0]==len(n)-1: marks=marks[:-1]
    h=fnv(key); assert full.get(h,key)==key; full[h]=key
    v=''.join('%d%s'%(i,m) for i,m in marks)
    if h in T and T[h]!=v: print('two pointings',T[h],v,q['text'][:80])
    T[h]=v
if __name__=='__main__':
    def b36(x):
        d='0123456789abcdefghijklmnopqrstuvwxyz'; o=''
        while x: o=d[x%36]+o; x//=36
        return o or '0'
    open(W+'data/pointing.js','w',encoding='utf-8').write('/* The pointing of the prayers of the Office, made by tools/chant/pointing/pointing.py: hash of the words -> word and mark */\nwindow.OPPoint={'+','.join('"%s":"%s"'%(b36(h),v) for h,v in sorted(T.items()))+'};\n')
    print('pointing: sentences',len(T),dict(res),'without a pointing:',len(opened)); 
    for q in opened: print('  ',q['off'][-4:],q['first'],q['n'],q['text'][:140])
    print('manual lines not used:',[m[1][:40] for m in MAN if not m[3]])
