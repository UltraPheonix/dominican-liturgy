exec(open('/tmp/qc/out/exorc/ngram.py',encoding='utf-8').read().split("books={}")[0])
import difflib
V='/home/claude/rites/vision/vision_formularium_pages/p%04d.json'
raw='\n'.join(x['text'] for p in list(range(6,14))+list(range(21,24))+[42] for x in lj(V%(p-1)))
raw=re.sub(r'(\w)-\s*\n\s*(\w)',r'\1\2',raw); T=words(raw)
B=json.load(open(W+'data/rites/blessings.json')); P={q['id']:q for q in B['editions']['1909']['parts']}
for i in 'rosar rosae candros aqpet oliv palm cing orvinc aqvinc conc vestim'.split():
    for l in P[i]['lines']:
        if l['k'] not in 'PRT' or len(l['la'])<60: continue
        w=words(re.sub(r'\[\+[^\]]*\]','',re.sub(r'\[\[[a-z]+=[a-z,]+\|(.*?)\]\]',r'\1 ',l['la'])))
        sm=difflib.SequenceMatcher(None,w,T,autojunk=False); m=sm.find_longest_match(0,len(w),0,len(T))
        if m.size<4: print(i,l['k'],'NOT IN FORM:',l['la'][:80]); continue
        lo=max(0,m.b-m.a-8); hi=min(len(T),lo+len(w)+20); d=[]
        for o,a,b,c,e in difflib.SequenceMatcher(None,w,T[lo:hi],autojunk=False).get_opcodes():
            if o=='equal' or (o=='insert' and a in(0,len(w))): continue
            x,y=''.join(w[a:b]),''.join(T[lo:hi][c:e])
            if difflib.SequenceMatcher(None,x,y).ratio()>.72: continue
            d.append((' '.join(w[a:b])[:60],' '.join(T[lo:hi][c:e])[:60]))
        if d: print(i,l['k'],l['la'][:40],d[:9])
