"""The hymns sung whole (gabc/op-hyf-o<id>.gabc, made by tools/hymns/build_full.py from the first stanza in data/chant/op/<id>.gabc):
every stanza has the sound of the B's that the first stanza has in its book; the same for the Te lucis of 1949 on the melodies of the Antiphonary of 1933. Run after build_full.py.   python3 tools/chant/flats_hymns.py [--write]"""
import re,sys,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import flats_write as F
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
SRC={'C49-telucis-bvma':'data/chant/op/6262.gabc','C49-telucis-crc':'data/chant/op/7032.gabc','C49-telucis-ros':'data/chant/op/7032.gabc','C49-telucis-fra':'data/chant/op/6595.gabc','op-hyf-pange-passio':'data/chant/op/6008.gabc','op-hyf-op-pange-iii':'gabc/op-pange-iii.gabc','op-hyf-op-tantum-iii':'gabc/op-tantum-iii.gabc'}
def body(p): return open(p,encoding='utf-8').read().rpartition('%%')
def stanza1(b):
    """the B states up to the end of the first stanza (a file with several stanzas: to the '2.')"""
    T,_=F.parse(b); cut=next((i for i,(t,g) in enumerate(T) if re.match(r'\s*(<i>)?2\.',t)),len(T))
    amen=next((i for i,(t,g) in enumerate(T) if i>5 and re.match(r'\s*A$',re.sub('<[^>]*>','',t)) and i+1<len(T) and T[i+1][0].startswith('men')),len(T)); cut=min(cut,amen)
    S=F.states(b); return [(p,s) for i,p,s in S if i<cut],amen
def main(write):
    for f in sorted(glob.glob(os.path.join(R,'gabc/op-hyf-*.gabc'))+glob.glob(os.path.join(R,'data/chant/op/C49-*.gabc'))):
        k=os.path.basename(f)[:-5]; src=SRC.get(k)
        if not src:
            m=re.match(r'op-hyf-o(.+)$',k)
            if not m: continue
            src='data/chant/op/%s.gabc'%m[1]
            if not os.path.exists(os.path.join(R,src)): continue
        h,sep,b=body(f)
        if 'x' not in re.sub(r'[^()]*\(','(',b): continue
        one,_=stanza1(body(os.path.join(R,src))[2]); S=F.states(b); T,_=F.parse(b)
        amen=next((i for i,(t,g) in enumerate(T) if i>5 and re.match(r'\s*A$',re.sub('<[^>]*>','',t)) and i+1<len(T) and T[i+1][0].startswith('men')),len(T))
        B=[x for x in S if x[0]<amen]; n=len(one)
        if not n or len(B)%n or any(B[i][1]!=one[i%n][0] for i in range(len(B))): print('!!',k,src,len(B),n); continue
        w=[one[i%n][1] for i in range(len(B))]
        rest=len(S)-len(B); w+=[w[-1]]*rest      # the Amen is made of the final and the note above it: the B of the last cadence
        nb=F.fix(b,w); assert ''.join(x[2] for x in F.states(nb))==''.join(w),k
        ch=sum(1 for x,y in zip(S,w) if x[2]!=y)
        if nb!=b:
            print(k,'stanzas',len(B)//n,'per stanza',''.join(s for _,s in one),'changed sounds',ch,'amen B',rest)
            if write: open(f,'w',encoding='utf-8').write(h+sep+nb)
main('--write' in sys.argv)
