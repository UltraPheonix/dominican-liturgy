exec(open('/tmp/qc/out/exorc/ngram.py',encoding='utf-8').read().split("books={}")[0])
src=open('/tmp/qc/out/exorc/ngram.py',encoding='utf-8').read(); i=src.index("S={'rites'"); j=src.index("for g,F in S.items()"); exec(src[i:j])
for g,F in S.items():
    seen=set(); out=open(O+'corp/%s.txt'%g,'w')
    for f in F:
        if not os.path.exists(f): continue
        s=open(f,encoding='utf-8').read()
        if f.endswith('.html'): s=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|svg)[^>]*>.*?</\1>','',s,flags=re.S)))
        else: s=re.sub(r'<[^>]+>',' ',re.sub(r'\[\[[a-z]+=[a-z,]+\||\]\]|\[\+|\{[A-Za-z]*\}|\{|\}|\]|⟦[^⟧]*⟧|⟨[^⟩]*⟩','',s))
        out.write(os.path.relpath(f,W)+'\t'+' '.join(words(s))+'\n')
