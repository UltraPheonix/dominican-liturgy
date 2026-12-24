"""realign.py: a score whose syllables slid against its groups: between two bars, when the groups printed apart are as many as the syllables, one to each"""
import re,sys,json,os
sys.path.insert(0,'/tmp/qc/w50')
from split import syls,bare
def parse(b):
    """tokens: ['c',clef] ['bar',x] ['n',text,notes] ['t',literal]"""
    out=[]; pos=0
    for m in re.finditer(r'([^()]*)\(([^)]*)\)',b):
        t,n=m.groups()
        if re.match(r'^[cf]b?\d$',n): out.append(['c',t+'('+n+')'])
        elif re.match(r'^(::|:|;|,|`)\d?$',n.strip()): out.append(['bar',t,n])
        else: out.append(['n',t,n])
    return out
def words2syl(texts):
    """the running text -> list of (syllable with its leading space)"""
    s=''.join(texts); s=re.sub(r'\s+',' ',s); out=[]
    for w in re.findall(r' ?[^ ]+',s):
        lead=' ' if w[0]==' ' else ''; y=syls(w.strip()); y[0]=lead+y[0]; out+=y
    return out
def fixword(s):
    return s
def realign(b,log=None):
    T=parse(b); segs=[[]]
    for t in T:
        segs[-1].append(t)
        if t[0]=='bar' and '::' in t[2]: segs.append([])
    out=''; ok=True
    for seg in segs:
        # a bar with letters before it (a word cut by a misplaced bar) keeps its place among the notes
        G=[];txt=[];bars=[];head=''
        for t in seg:
            if t[0]=='c': head+=t[1]+' '
            elif t[0]=='bar': txt.append(t[1]); bars.append((len(G),t[1] if '<' in t[1] or '*' in t[1] else '',t[2]))
            else:
                txt.append(t[1]); G+= [g for g in re.split(r'/+',t[2]) if g]
        raw=''.join(('(%s)'%t[2] if t[0]=='bar' else '') if False else (t[1]+('('+t[2]+')' if t[0]!='c' else ' ')) for t in seg)
        if '<' in ''.join(txt) or '*' in ''.join(txt).strip('* '): tx=[re.sub(r'<[^>]*>|\*','',x) for x in txt]
        else: tx=txt
        S=[s for s in words2syl(tx) if re.search('[A-Za-zÀ-ÿæœǽ]',s)]
        n=[t for t in seg if t[0]=='n']
        multi=any(len([y for w in t[1].split() for y in syls(re.sub(r'<[^>]*>|\*','',w)) if re.search('[a-zA-ZÀ-ÿæœǽ]',y)])>1 for t in n)
        if not multi: out+=raw; continue
        if len(S)!=len(G):
            ok=False; out+=raw
            if log is not None: log.append((len(S),len(G),''.join(txt).strip()[:70]))
            continue
        r=head
        for k,(s_,g) in enumerate(zip(S,G)):
            for p,lit,x in bars:
                if p==k: r+=(' '+lit.strip() if lit.strip() else '')+' ('+x+')'
            if bars and any(p==k for p,_,_ in bars) and not s_.startswith(' '): pass
            r+=s_+'('+g+')'
        for p,lit,x in bars:
            if p==len(G): r+=(' '+lit.strip() if lit.strip() else '')+' ('+x+')'
        out+=r
    return re.sub(r'  +',' ',out),ok
if __name__=='__main__':
    ids=[i for i,_,_ in json.load(open('/tmp/qc/w50/tabad.json'))]; done=[]; bad=[]
    for i in ids:
        s=open('/tmp/wt-push2/data/chant/op/%s.gabc'%i,encoding='utf-8').read(); h=s.find('%%'); h=h+2 if h>=0 else 0; b=s[h:].replace('\n',' '); b=re.sub(r"<sp>'(ae|æ)</sp>",'ǽ',b); b=re.sub(r'<sp>(ae|æ)</sp>','æ',b)
        log=[]; r,ok=realign(b,log); (done if ok else bad).append(i); print(i,'OK' if ok else 'left',log if not ok else r.strip())
    print(len(done),len(bad))
