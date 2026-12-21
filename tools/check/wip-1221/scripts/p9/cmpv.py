"""cmpv.py: words of the assembled rubrics against the Mac Vision reading, page by page; writes dis.json [(pg, i, main, vision, context)]"""
import json,re,difflib,unicodedata
B=json.load(open('/tmp/p9/rub/blocks.json'))
tok=lambda s: re.findall(r"[A-Za-zÀ-ÿæœÆŒǽ]+|\d+",s)
def norm(w): return unicodedata.normalize('NFC',w).replace('ǽ','æ')
dis=[]; tot=0
pages=sorted({b['pg'] for b in B}|{b.get('pg2',b['pg']) for b in B})
M=[];
for bi,b in enumerate(B):
    if b['cat']=='Table': continue
    for w in tok(b['t']): M.append((w,bi))
V=[]
for n in range(37,75):
    try: J=json.load(open('/home/claude/b1924/vision_breviarium_1924/p%04d.json'%n))
    except Exception: continue
    L=J if isinstance(J,list) else J.get('lines',[])
    txt='\n'.join(x['text'] for x in L)
    txt=re.sub(r'(\w)-\n(\w)',r'\1\2',txt)
    for w in tok(txt): V.append((w,n))
a=[norm(w) for w,_ in M]; b=[norm(w) for w,_ in V]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': tot+=i2-i1; continue
    ctx=' '.join(a[max(0,i1-4):i2+4])
    dis.append((tag,' '.join(a[i1:i2]),' '.join(b[j1:j2]),M[i1][1] if i1<len(M) else None,V[j1][1] if j1<len(V) else None,ctx))
json.dump(dis,open('/tmp/p9/rub/dis.json','w'),ensure_ascii=False,indent=0)
print('main words',len(a),'vision',len(b),'equal',tot,'diff groups',len(dis))
import collections
print(collections.Counter(d[0] for d in dis))
for d in dis[:40]: print(d[:5])
