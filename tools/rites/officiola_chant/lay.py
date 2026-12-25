"""lay(score, line): the words of the book under the notes of a score; stops if they are not the same letters"""
import re
from match import nz
clean=lambda s: re.sub(r'\[\+|\]','',s)
def nl(c): return nz(c)
def lay(v,line):
    cl=re.match(r'\([cf]b?\d\)',v)[0]; g=v[len(cl):]
    g=re.sub(r"<sp>'?ae</sp>|<sp>'æ</sp>",'æ',g); g=re.sub(r"<sp>'?oe</sp>",'œ',g); g=re.sub(r'</?sc>|</?c>|<i>[^<]*</i>|<v>[^<]*</v>|<sp>[^<]*</sp>\.?','',g); g=g.replace('ex(c)sti(','ex(c)ti(')
    S=[[a,b] for a,b in re.findall(r'([^()]*)\(([^()]*)\)',g)]; W1=[w for w in clean(line).replace(' / ',' ').split() if w!='⁎']; out=cl
    wi=-1; rest=''; star=' ⁎ ' in line; half=nz(clean(line).split(' ⁎ ')[0]) if star else None; acc=''
    words=[]   # groups of syllables
    for t,n in S:
        L=nz(t)
        if not L: words.append(('bar',n)); continue
        if t[:1].isspace() or not words or words[-1][0]=='bar' and (t[:1].isspace() or not words) or words[-1][0]!='w': words.append(['w',[]]) if (t[:1].isspace() or not any(w[0]=='w' for w in words)) else None
        # a bar inside a word: the word goes on
        k=next(i for i in range(len(words)-1,-1,-1) if words[i][0]=='w')
        if t[:1].isspace() and words[-1][0]!='w': words.append(['w',[]]); k=len(words)-1
        words[k][1].append([t,n,len(words)-1-k]) if k==len(words)-1 else words[k][1].append([t,n,1])
    q=[w for w in words if w[0]=='w']; assert len(q)==len(W1),(len(q),len(W1),line[:60],[''.join(x[0] for x in w[1]) for w in q][:40])
    res=cl; wi=0; done=''
    for w in words:
        if w[0]=='bar':
            b=w[1].strip()
            if star and nz(done)==half and b and '*' not in res[-3:]: res+=' *('+b+')'; star=False
            elif b: res+=' ('+b+')'
            continue
        b=W1[wi]; wi+=1; txt=''.join(nz(x[0]) for x in w[1]); assert nz(b)==txt or nz(b).replace('oe','ae')==txt,(b,txt,line[:50]); res+=' '; j=0
        for si,(t,n,_) in enumerate(w[1]):
            need=len(nz(t)); s=''
            while j<len(b) and (len(nz(s))<need or (si==len(w[1])-1)): s+=b[j]; j+=1
            res+=s+'('+n+')'
        assert j==len(b),(b,j); done+=b
        if star and nz(done)==half: res+=' *' if False else ''; 
    return re.sub(r'\s+',' ',res).replace('(::) (::)','(::)').strip()
