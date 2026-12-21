"""agree.py VOL PDF1-PDF2 TEXTFILE : words of TEXT whose accents differ from the Mac Vision reading of those pages"""
import json,sys,re,unicodedata,difflib
vol=int(sys.argv[1]); a,b=map(int,sys.argv[2].split('-')); T=open(sys.argv[3]).read()
def base(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe').replace('ǽ','ae')
tok=lambda s: re.findall(r"[A-Za-zÀ-ÿæœÆŒǽ]+",s)
V=[]
for n in range(a,b+1):
    try: J=json.load(open('/tmp/p9/vis/vision_breviarium_1909_v%d/p%04d.json'%(vol,n)))
    except Exception: continue
    L=J['lines'] if isinstance(J,dict) else J
    for x in L: V+= [(w,n) for w in tok(x['text'] if isinstance(x,dict) else str(x))]
for li,line in enumerate(T.split('\n')):
    W=tok(line)
    if not W: continue
    sm=difflib.SequenceMatcher(None,[base(w) for w in W],[base(v) for v,_ in V],autojunk=False)
    out=[]; unm=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for k in range(i2-i1):
                w=W[i1+k]; v,n=V[j1+k]
                if w.lower().replace('ǽ','æ')!=v.lower().replace('ǽ','æ') and w[0].islower()==v[0].islower() or (w.lower()!=v.lower() and not (w.isupper() or v.isupper())): out.append('%s|vis:%s(p%d)'%(w,v,n))
        elif tag in ('replace','delete'): unm+=i2-i1
    print('L%d: %d words, %d unmatched; diffs: %s'%(li,len(W),unm,' '.join(out) if out else '-'))
