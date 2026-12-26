import re,sys
sys.path.insert(0,'/tmp/qc/hw'); from enmarks import *
H=W+'tools/hw39/'; F={'mt':'passio','mc':'marcus','lc':'lucas','jo':'joannes'}
# where the reading by lengths went astray
FIX={('mc',9):[('S he saith: Hail, Rabbi;','he saith: S Hail, Rabbi;'),('C Hail, Rabbi; and he','S Hail, Rabbi; C and he')]}
def mark(m): return {'X':'✠','C':'C','S':'S'}[m]
for c,f in F.items():
    en=open(H+f+'_en.txt',encoding='utf8').read().strip().split('\n\n'); la=open(H+f+'_parts.txt',encoding='utf8').read().strip().split('\n\n'); assert len(en)==len(la)
    out=[]; voice='C'
    for n,(l,e) in enumerate(zip(la,en)):
        lm=re.sub(r'\{?Hic pausatur aliquantulum, et genuflectitur\.\}?','',l)
        # voices of the Latin file: C, S, cross as single words
        lt=re.sub(r'(?<!\S)([CS])(?=\s)',r'{\1}',lm); lt=re.sub(r'\{?✠\}?',r'{✠}',lt)
        start=voice
        S=segs(lt)
        if c!='mt':
            pause=re.search(r'\s*\{Here a short pause is made, and all genuflect\.\}\s*',e); e2=e.replace(pause[0],' ¶ ') if pause else e
            S,E=place({'la':lt,'en':e2}); t=''
            for (m,_),w in zip(S,E): t+=(' ' if t else '')+(mark(m)+' ' if m else '')+' '.join(w)
            if c=='mc' and n+1==9:
                assert 'going up to him, S he saith: C Hail, Rabbi; and he kissed him.' in t,t; t=t.replace('going up to him, S he saith: C Hail, Rabbi; and he kissed him.','going up to him, he saith: S Hail, Rabbi; C and he kissed him.')
            if c=='jo' and n+1==9:
                a='S and they gave him blows. C Pilate therefore'; assert a in t,t; t=t.replace(a,'C and they gave him blows. Pilate therefore')
                assert 'and said: Hail, king of the Jews;' in t or 'said: Hail' in t,t; t=re.sub(r'(said: )(Hail, king of the Jews;)',r'\1S \2',t)
            if pause: t=t.replace(' ¶ ',pause[0].rstrip()+' '+('' if re.search(r'¶ (C|S|✠) ',t) else 'C '))
        else: t=e
        if not re.match(r'(C|S|✠)\s',t): t=mark(start)+' '+t
        for x in S:
            if x[0]: voice=x[0]
        out.append(t)
    if c=='mc':
        a='C Now the feast of the pasch, and of the Azymes was after two days;'; assert out[0].startswith(a); out[0]=out[0].replace(a,'C At that time, the feast of the pasch, and of the Azymes was after two days;')
        a='by some wile lay hold on him, and kill him.'; assert a in out[0]; out[0]=out[0].replace(a,'by some wile lay hold on Jesus, and kill him.')
        a='And when he was in Bethania'; assert a in out[0]; out[0]=out[0].replace(a,'And when Jesus was in Bethania')
    if c=='lc':
        a='C Now the feast of unleavened bread, which is called the pasch, was at hand.'; assert out[0].startswith(a); out[0]=out[0].replace(a,'C At that time, the feast of unleavened bread, which is called the pasch, was at hand.')
    # the words themselves untouched
    q=lambda T:[x for x in ' '.join(T).split() if x not in('C','S','✠')]
    A,B=q(en),q(out); d=[(A[i1:i2],B[j1:j2]) for op,i1,i2,j1,j2 in __import__('difflib').SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if op!='equal']; print(c,len(A),len(B),d)
    lc_=sum(len(re.findall(r'(?<!\S)(?:C|S|\{?✠\}?)(?=\s)',x)) for x in la); print('   voices: Latin',lc_,'English',sum(len(re.findall(r'(?<!\S)(?:C|S|✠)(?=\s)',x)) for x in out),'paragraphs',len(out))
    if len(sys.argv)>1: open(H+f+'_en.txt','w',encoding='utf8').write('\n\n'.join(out)+'\n')
