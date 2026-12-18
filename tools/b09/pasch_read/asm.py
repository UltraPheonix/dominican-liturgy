"""asm.py: draft of the Paschal forms (pasch09.json 'forms'): every piece of the page (machine reading) taken in the eye-read letters where
the same words stand in an eye-read text; the words only the Paschal form has (allelúia) from the page; letter differences listed"""
import json,re,sys,unicodedata,difflib
sys.path.insert(0,'/tmp/p9'); from cmp import P,C,n
from al import TIT,strs,cleanrd
TOK=re.compile(r"[^\s]+")
def nn(w): return n(w)
def stream(texts):
    """[(word, source)] of eye texts in order"""
    out=[]
    for src,t in texts:
        for w in TOK.findall(t): out.append((w,src))
    return out
KEEP=set(); ACC={}; DECD={}
def take(rd,S):
    """the slice of the eye stream S that the page piece rd covers: (eye words, diffs)"""
    a=TOK.findall(rd); A=[nn(x) or x for x in a]; B=[nn(x) or x for x,_ in S]
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False); M=[m for m in sm.get_matching_blocks() if m.size>=3]
    if not M: return None,None
    j0=M[0].b-M[0].a if M[0].a<3 else M[0].b; j1=M[-1].b+M[-1].size+(len(a)-M[-1].a-M[-1].size if len(a)-M[-1].a-M[-1].size<3 else 0)
    j0=max(0,j0); j1=min(len(S),j1); seg=[w for w,_ in S[j0:j1]]
    sm=difflib.SequenceMatcher(None,A,[nn(x) or x for x in seg],autojunk=False)
    out=[]; dif=[]
    for op,i1,i2,k1,k2 in sm.get_opcodes():
        if op=='equal':
            for q in range(k2-k1):
                e_=seg[k1+q]; p_=a[i1+q]; core=lambda w:re.sub(r'^[^\w]+|[^\w]+$','',w)
                pre=re.match(r'^[^\w]*',p_).group(0); suf=re.search(r'[^\w]*$',p_).group(0)
                cp,ce=core(p_),core(e_)
                acc=lambda w:any(unicodedata.combining(c) for c in unicodedata.normalize('NFD',w))
                w_=cp if (acc(cp) and not acc(ce)) else ce            # an accent the page shows and the other printing has not
                dd=DECD.get(cp) or DECD.get(cp.lower())
                if dd: w_=cp if dd=='P' else ce
                if ACC.get((cp,ce)): w_=ACC[(cp,ce)]
                elif cp.lower()!=ce.lower() and cp: dif.append(('acc',p_,e_))
                if w_ and cp and cp[0].isupper()!=w_[0].isupper(): w_=(w_[0].upper() if cp[0].isupper() else w_[0].lower())+w_[1:]
                if cp.isupper() and len(cp)>1 and not w_.isupper(): w_=w_[0]+w_[1:].lower()      # the page's capitals after a large initial: as the eye text writes them
                out.append(pre+w_+suf if cp or ce else p_)
                if re.search(r'[^\w]*$',e_).group(0).strip()!=suf.strip(): dif.append(('punct',p_,e_))
        else:
            x=' '.join(a[i1:i2]); y=' '.join(seg[k1:k2]); dif.append(('w',x,y))
            if (x,y) in KEEP or (x and not y and x.lower().strip(',.:;')=='allelúia'): out+=a[i1:i2]      # the page's words, read on the image
            else: out+=seg[k1:k2]       # the eye-read letters (the machine reading of the page drops letters and accents)
    return ' '.join(out),dif
if __name__=='__main__':
    D=json.load(open('/tmp/p9/parsed.json')); R={}
    for day in sys.argv[1:]:
        E=P.get(TIT[day],{}); L=E.get('lessons',{})
        LS=stream([('L'+k,L[k]) for k in sorted(L,key=int)])
        X={'ants':[],'lessons':{},'lesson_heads':D[day]['heads'],'resp':{},'diffs':[]}
        for i,a in enumerate(D[day]['ants']):
            a=cleanrd(a); pool=[s for p,s in strs(E)]+[s for k,v in C.items() for p,s in strs(v)]
            best=max(pool,key=lambda s:difflib.SequenceMatcher(None,n(a),n(s),autojunk=False).ratio()); t,df=take(a,stream([('A',best)]))
            if t is None: t,df=a,[('w',a,'(no eye text)')]
            X['ants'].append(t); X['diffs']+= [('ant%d'%(i+1),)+tuple(z[-2:]) for z in df]
        for k,v in D[day]['lessons'].items():
            v=cleanrd(v)
            if not v: continue
            t,df=take(v,LS)
            if t is None:      # not in the feast's own lessons: the Commons
                CS=[(p,s) for kk,vv in C.items() for p,s in strs(vv) if len(s)>200]
                best=max(CS,key=lambda ps:difflib.SequenceMatcher(None,n(v)[:200],n(ps[1])[:260],autojunk=False).ratio()); t,df=take(v,stream([best]))
            if t is None: t,df=v,[('w','(whole lesson)','(no eye text)')]
            X['lessons'][k]=t; X['diffs']+=[('L'+str(k),)+tuple(z[-2:]) for z in (df or [])]
        for k,v in D[day]['resp'].items():
            v=cleanrd(v); pool=[(p,s) for p,s in strs(E)]+[(p,s) for kk,vv in C.items() for p,s in strs(vv)]
            # a responsory is printed in parts: take each part from the best eye part
            X['resp'][k]=v
        R[day]=X
        print('=====',day,TIT[day]); 
        for d_ in X['diffs']: print('   ',d_[0],'| page:',d_[1][:80],'| eye:',d_[2][:80])
    json.dump(R,open('/tmp/p9/draft.json','w'),ensure_ascii=False,indent=1)
