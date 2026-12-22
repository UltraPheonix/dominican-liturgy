# wd.py : words of the machine text of 1913 pages against our Latin (words only, accents kept, punctuation dropped) -> differences
import json,re,sys,difflib,unicodedata
V='/home/claude/rites/vision/vision_1913_Processionarium_Cormier/p%04d.json'
def page(pp):
    d=json.load(open(V%(pp+16))); return ' '.join(x['text'] for x in d)
def norm(t,acc):
    t=t.replace('- ','').replace('-','').replace('·','').replace('ﬁ','fi').replace('ǽ','æ')
    if not acc: t=''.join(c for c in unicodedata.normalize('NFD',t) if unicodedata.category(c)!='Mn')
    return re.findall(r'[^\W\d_]+',t)
sys.path.insert(0,'/tmp/wt-p/tools/proc')
if __name__=='__main__':
    import proc_saints as S
    which=sys.argv[1]; secs={s['id']:s for s in S.SECTIONS}
    if which not in secs:
        import proc_data as D; secs={s['id']:s for s in D.SECTIONS}
    s=secs[which]; pp=s['pages']; pp=list(range(pp[0],pp[-1]+1))
    if len(sys.argv)>2: a,b=sys.argv[2].split('-'); pp=range(int(a),int(b)+1)
    B=[];
    for p in pp: B+= [(w,p) for w in norm(page(p),1)]
    L=[]
    for i in s['items']:
        if i[0] in('txt','rub','h'): L+=norm(i[1],1)
    na=lambda w:''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn')
    a=[na(w) for w,_ in B]; b=[na(w) for w in L]
    # exact accented compare on equal words
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for k in range(i2-i1):
                x,y=B[i1+k][0],L[j1+k]
                if x!=y and x.lower()!=y.lower(): print('ACC p%d book:%s ours:%s'%(B[i1+k][1],x,y))
        else:
            print(op,'p%s'%(B[min(i1,len(B)-1)][1]),'book:',' '.join(w for w,_ in B[i1:i2])[:220],'| ours:',' '.join(L[j1:j2])[:220])
