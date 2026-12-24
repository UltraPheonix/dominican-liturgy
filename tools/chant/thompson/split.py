"""split.py: two syllables on one set of groups: divided where the groups printed apart are as many as the syllables; the others listed"""
import re,glob,json,unicodedata,os,collections
O=json.load(open('/tmp/wt-push2/data/chant/office.json')); use=collections.Counter(str(v[0]).split('~')[0] for v in O.values())
VOW='aeiouyæœ'
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
def syls(w):
    """Latin syllables of a piece of a word"""
    b=bare(w).lower(); n=len(b); nuc=[]; i=0
    while i<n:
        c=b[i]
        if c in VOW:
            if c=='u' and i>0 and b[i-1]=='q': i+=1; continue
            if c=='u' and i>0 and b[i-1]=='g' and i>1 and b[i-2]=='n' and i+1<n and b[i+1] in VOW: i+=1; continue
            if c=='i' and i+1<n and b[i+1] in VOW and (i==0 or b[i-1] in VOW) : i+=1; continue   # consonant i
            if b[i:i+2]=='au' or b[i:i+2]=='eu' and not (i+2<n and b[i+2] in 'ms'): nuc.append((i,i+2)); i+=2; continue
            nuc.append((i,i+1))
        i+=1
    if len(nuc)<2: return [w]
    out=[];st=0
    for a,c in zip(nuc,nuc[1:]):
        mid=b[a[1]:c[0]]
        if len(mid)<=1: cut=a[1]
        elif len(mid)==2 and mid[1] in 'rlh' and mid[0] in 'bcdfgptc' or mid in('qu','gn'): cut=a[1]
        elif mid.startswith('qu') : cut=a[1]
        else: cut=a[1]+1
        out.append(w[st:cut]); st=cut
    out.append(w[st:]); return out
if __name__=='__main__':
    rest=[]; done=0
    for f in sorted(glob.glob('/tmp/qc/ta/Ta*.gabc')):
        i=os.path.basename(f)[:-5]; raw=open(f,encoding='utf-8').read(); h=raw.find('%%'); h=h+2 if h>=0 else 0; b=raw[h:]
        def rp(m):
            global done
            syl,n=m.group(1),m.group(2)
            if '<' in syl or not syl.strip() or '*' in syl: return m.group(0)
            lead=re.match(r'^(\s*)',syl)[1]; w=syl[len(lead):]; words=w.split(' ')
            S=[]
            for k,x in enumerate(words):
                y=syls(x) if x.strip() else [x]
                if k: y[0]=' '+y[0]
                S+=y
            S=[x for x in S if x.strip()]
            if len(S)<2: return m.group(0)
            P=[p for p in re.split(r'/+',n) if p]
            if len(P)==len(S):
                done+=1; return lead+''.join(s_+'('+p+')' for s_,p in zip(S,P))
            rest.append((i,use[i],syl.strip(),n,len(S))); return m.group(0)
        nb=re.sub(r'([^()]*)\(([^)]*)\)',rp,b)
        if nb!=b: open(f,'w',encoding='utf-8').write(raw[:h]+nb)
    print('divided',done,'left',len(rest))
    for r in rest: print(*r)
