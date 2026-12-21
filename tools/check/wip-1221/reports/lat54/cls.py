import json,pickle,al,corr,collections,unicodedata
Kr,Kv,Knr,Knv=pickle.load(open('corpus.pkl','rb'))
CORR=corr.CORR
L=json.load(open('lines.json')); R2=pickle.load(open('res2.pkl','rb'))
bynorm=collections.defaultdict(list)
for f,c in Kr.items(): bynorm[al.pl(f)].append((c,f))
def strip(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
D=collections.defaultdict(lambda:{'places':0,'lines':[],'why':set(),'r':set(),'v':set()})
cnt=collections.Counter()
for n,rec in R2.items():
    x=L[n]; lw=al.WORD.findall(x['line'])
    for i,w in enumerate(lw):
        f=al.lo(w); why=[]
        r=rec.get('r',(0,None))[1]; v=rec.get('v',(0,None))[1]
        rs=r[i] if r else None; vs=v[i] if v else None
        if rs and rs[0]!='e':
            rf=al.lo(rs[1]) if rs[1] else ''
            if not (rf in CORR and f in CORR[rf]) and not (rs[0]=='s' and len(rs)>2 and al.lo(rs[2]) in CORR and f in CORR[al.lo(rs[2])]):
                why.append('R:'+rs[0])
        if vs and vs[0]=='s' and rs and rs[0]=='e':
            vf=al.lo(vs[1])
            if Kr.get(vf,0)>=5 and Kr.get(f,0)<=2: why.append('V:'+vs[0])
        if vs and vs[0]=='a' and rs and rs[0]=='e':
            vf=al.lo(vs[1])
            if vf!=strip(f) and vf!=f and strip(vf)==strip(f) and vf.replace('á','a')!=vf: why.append('V:acc')
        if Kr.get(f,0)<=1 and len(f)>2: why.append('rare')
        else:
            alts=[(c,g) for c,g in bynorm[al.pl(f)] if g!=f]
            if Kr.get(f,0)<=2 and alts and max(alts)[0]>=max(5,4*Kr.get(f,0)): why.append('acc?')
        if why:
            d=D[f]; d['places']+=x['places']; d['lines'].append(n); d['why'].update(why)
            if rs and rs[0]!='e': d['r'].add(str(rs[1]))
            if vs and vs[0]!='e': d['v'].add(str(vs[1]))
c=collections.Counter()
for f,d in D.items():
    for w in d['why']: c[w]+=1
print(len(D),c)
import itertools
pickle.dump(dict(D),open('doubt.pkl','wb'))
for k in ['R:a','R:s','R:d','V:s','V:acc','rare','acc?']:
    print('==',k)
    s=sorted([(d['places'],f) for f,d in D.items() if k in d['why']],reverse=True)[:15]
    print(s)
