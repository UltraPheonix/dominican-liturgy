# for every note on the B line/space: the sign that governs it on the printed staff (to the end of the staff) against the sign as our gabc gives it (to the end of the syllable's word? / bar)
import sys
av=sys.argv[1:]; sys.argv=['x']
src=open('ov.py').read().rsplit('run(sys.argv',1)[0]
src=src.replace("    F=ImageFont","    return want,pos,crops\n    F=ImageFont",1); exec(src)
G='/tmp/qc/out/revproc/gabc/'
Bpos={'c4':'i','c3':'g','c2':'e','f3':'k','c1':'j'}
def chk(pages,specs):
    want,pos,crops=run('x',pages,specs)
    clef='c4';drawn=None;pr={};last=None;lastst=None;piece='';word='';rep=[]
    # staff for every item: that of placed neighbours
    st=[pos[i][0] if i in pos else None for i in range(len(want))]
    for i in range(len(want)-2,-1,-1):
        if st[i] is None: st[i]=st[i+1]
    cur=None
    for i,t in enumerate(want):
        if t[0]=='piece': piece=t[1]; drawn=None; printed=None; continue
        if t[0]=='clef': clef=t[1][:2]; continue
        if st[i]!=cur: cur=st[i]; printed=None
        if t[2]: syl=t[2]; 
        if t[2] and want[i-1][0]!='x' and (t[2][0].isalpha()): pass
        if t[0]=='acc': printed=t[1][1]; drawn=(t[1][1]); continue
        if t[0]=='bar': drawn=None if t[1] in(':','::',';') else drawn; continue
        if t[0]=='n' and t[1]==Bpos.get(clef):
            if printed=='x' and not_signed(want,i): rep.append((piece,'%d:%d'%crops[cur][4:6] if cur is not None else '?',syl))
    seen=[]
    for r in rep:
        if r not in seen: seen.append(r); print(*r)
def not_signed(want,i):
    # is there a sign within the same syllable before this note?
    j=i
    while j>=0 and want[j][0] not in('piece','clef'):
        if want[j][0]=='acc': return want[j][1][1]!='x'
        if want[j][0]=='n' and want[j][2] and j<=i: 
            # syllable start: a sign may stand just before
            return not (want[j-1][0]=='acc' and want[j-1][1][1]=='x')
        j-=1
    return True
for a in av: p,s=a.split('=');chk(p,s)
