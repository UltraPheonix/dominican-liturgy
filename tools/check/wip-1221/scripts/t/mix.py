"""Every rubric line (<n>) and small label shown in each Office, tested against its own book and the other book."""
import json,glob,re,os,unicodedata,collections,sys
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae').replace('Œ','oe').replace('J','i').replace('j','i')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z]+',' ',s).strip()
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(text=m.group(1).replace('\\n','\n')) for m in re.finditer(r'"text": ?"((?:[^"\\]|\\.)*)"',s)]
def book(*srcs):
    out=[]
    for g in srcs:
        for p in sorted(glob.glob(g)):
            t='\n'.join(x.get('text') or '' for x in lj(p)); t=re.sub(r'-\s*\n\s*','',t); out.append(na(t))
    return ' '.join(out)
R='/tmp/wt-qc/tools/office/rubrics/text/'
B24=book('/home/claude/b1924/breviarium_1924/p*.json')+' '+na(' '.join(open(f).read() for f in glob.glob(R+'1924-*.txt')))
B09=book('/tmp/w09/breviarium_1909_v1/p*.json','/tmp/w09/breviarium_1909_v2/p*.json')+' '+na(' '.join(open(f).read() for f in glob.glob(R+'1909-*.txt')))
def grams(t,n=4): w=t.split(); return [' '.join(w[i:i+n]) for i in range(max(1,len(w)-n+1))] if len(w)>=n else [t]
def cov(t,B):
    g=grams(t); return sum(x in B for x in g)/len(g)
for rite,base,own,oth in (('1909','office1909',B09,B24),('1954','office',B24,B09)):
    C=json.load(open('/tmp/wt-qc/data/%s/common.json'%base)); C=C.get('b',C)
    L=collections.defaultdict(set)
    for f in sorted(glob.glob('/tmp/wt-qc/data/%s/20*/*.json'%base)):
        D=json.load(open(f))
        for h,rows in D['h'].items():
            for r in rows:
                t=D['b'].get(r[0]) or C.get(r[0]) or ''
                for ln in t.split('\n'):
                    if '<n>' in ln: L[ln].add(f[-15:-5]+' '+h[:4])
    res=collections.Counter(); wrong=[]; none=[]
    for ln,pl in L.items():
        caer=bool(re.search('⟨\d',ln)); x=na(re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩',' ',ln))
        if len(x.split())<3: res['short']+=1; continue
        a,b=cov(x,own),cov(x,oth)
        k='caer' if caer else ('own' if a>=.75 else ('OTHER' if b>=.75 or b-a>.3 else 'neither'))
        res[k]+=1
        if k=='OTHER': wrong.append((len(pl),round(a,2),round(b,2),ln,sorted(pl)[:3]))
        if k=='neither': none.append((len(pl),round(a,2),round(b,2),ln,sorted(pl)[:3]))
    print('#####',rite,'distinct rubric lines',len(L),dict(res))
    json.dump(dict(other=wrong,neither=none),open('/tmp/qc/part/mix_%s.json'%rite,'w'),ensure_ascii=False,indent=0)
    print('-- in the OTHER book only:',len(wrong),'places',sum(w[0] for w in wrong))
    for w in sorted(wrong,reverse=True)[:14]: print(w[0],w[1],w[2],w[3][:210],w[4][:1])
    print('-- in neither:',len(none),'places',sum(w[0] for w in none))
    for w in sorted(none,reverse=True)[:14]: print(w[0],w[1],w[2],w[3][:190],w[4][:1])
