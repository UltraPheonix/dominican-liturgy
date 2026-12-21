"""cuex.py RITE DATE...: write out in full the responsory repetitions still printed as cues ('℟. Et dedit.') in the given days,
from the part after * of the responsory itself (Latin and, where it has the same lines, English)."""
import json,re,sys,unicodedata
rite=sys.argv[1]; R='/tmp/wt-push2/data/%s'%('office' if rite=='1954' else 'office1909')
C=json.load(open(R+'/common.json')); chC=False
def base(s): return ''.join(c for c in unicodedata.normalize('NFD',re.sub(r'<[^>]+>|⟦\w*⟧','',s).lower()) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('ǽ','ae').replace('œ','oe')
def words(s): return re.findall(r'[a-z]+',base(s))
RL=re.compile(r'^((?:⟦\w*⟧)?<r>℟\.(?:br\.)?</r> )(.*)$')
def fix(la,en):
    A=la.split('\n'); E=en.split('\n') if en else []; same=len(E)==len(A); n=0
    first=None; firstE=None
    for i,l in enumerate(A):
        m=RL.match(l)
        if m and '*' in m.group(2) and not (i and re.match(r'^(?:⟦\w*⟧)?<r>[℟℣]',A[i-1])):
            first=m.group(2).split('*',1)[1].strip(); firstE=None
            if same:
                me=RL.match(E[i]); firstE=me.group(2).split('*',1)[1].strip() if me and '*' in me.group(2) else None
            continue
        if m and first and i and re.match(r'^(?:⟦\w*⟧)?<r>℣\.</r>',A[i-1]) and '*' not in m.group(2):
            w=words(m.group(2)); fw=words(first)
            if w and len(w)<len(fw) and fw[:len(w)]==w:
                A[i]=m.group(1)+first; n+=1
                if same and firstE:
                    me=RL.match(E[i])
                    if me: E[i]=me.group(1)+firstE
    return '\n'.join(A),('\n'.join(E) if en else en),n
tot=0
for ds in sys.argv[2:]:
    p='%s/%s/%s.json'%(R,ds[:4],ds[5:]); D=json.load(open(p)); ch=False
    for h,rows in D['h'].items():
        for r in rows:
            k=r[0]; ek=r[1] if len(r)>1 else None
            for st in ('b','p'):
                if k in D.get(st,{}):
                    la=D[st][k]; en=D[st].get(ek,'') if ek else ''
                    la2,en2,n=fix(la,en)
                    if n:
                        D[st][k]=la2; tot+=n; ch=True
                        if ek and ek in D[st] and en2!=en: D[st][ek]=en2
                    break
            else:
                if k in C:
                    la=C[k]; en=C.get(ek,'') if ek else ''
                    la2,en2,n=fix(la,en)
                    if n:
                        C[k]=la2; tot+=n; chC=True
                        if ek and ek in C and en2!=en: C[ek]=en2
    if ch: json.dump(D,open(p,'w'),ensure_ascii=False,separators=(',',':'))
if chC: json.dump(C,open(R+'/common.json','w'),ensure_ascii=False,separators=(',',':'))
print('written out',tot)
