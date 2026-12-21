import json,al,corr,pickle,collections,difflib
CORR=corr.CORR
L=json.load(open('lines.json'));R1=json.load(open('res1.json'))
def strip(w): return ''.join(c for c in __import__('unicodedata').normalize('NFD',w) if __import__('unicodedata').category(c)!='Mn')
def wordstat(lw,ln,a):
    st=[None]*len(lw); sm=difflib.SequenceMatcher(None,ln,a['N'],autojunk=False)
    for t,i1,i2,j1,j2 in sm.get_opcodes():
        if t=='equal':
            for x,y in zip(range(i1,i2),range(j1,j2)):
                st[x]=('e',None) if al.lo(lw[x])==al.lo(a['W'][y]) else ('a',a['W'][y])
        elif t=='replace':
            seg=' '.join(a['W'][j1:j2])
            for x in range(i1,i2):
                st[x]=('s',a['W'][j1+x-i1] if i2-i1==j2-j1 else seg,seg)
        elif t=='delete':
            for x in range(i1,i2): st[x]=('d',None)
    return st
out={}
for n,(x,r) in enumerate(zip(L,R1)):
    lw=al.WORD.findall(x['line']); ln=[al.pl(w) for w in lw]
    if not lw or not x['pages']: continue
    pages=x['pages'][:40]
    rec={}
    for kind in 'rv':
        a=al.align(lw,ln,kind,pages)
        if a and a['score']>=.6:
            rec[kind]=(a['page'],wordstat(lw,ln,a))
    out[n]=rec
    if n%3000==0: print(n,flush=True)
pickle.dump(out,open('res2.pkl','wb'))
