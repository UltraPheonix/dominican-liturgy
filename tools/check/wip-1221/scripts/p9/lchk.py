"""lchk.py KEY VOL A B: letter differences between an entry's texts (fix/s_machine09.json) and the Mac Vision reading"""
import json,sys,re,unicodedata,difflib
k,vol,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
E=json.load(open('/tmp/wt-push2/tools/b09/fix/s_machine09.json'))[k]
def base(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe').replace('j','i')
tok=lambda s: re.findall(r"[A-Za-zÀ-ÿæœÆŒǽ]+",s)
V=[]
for n in range(a,b+1):
    try: J=json.load(open('/tmp/p9/vis/vision_breviarium_1909_v%d/p%04d.json'%(vol,n)))
    except Exception: continue
    for x in J: V+=tok(x['text'])
VB=[base(v) for v in V]
def strings(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from strings(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from strings(y)
out=[]
for key,val in E.items():
    if key in ('pages','machine','common','psalms','psalms_v2','lesson_heads'): continue
    for s in strings(val):
        W=tok(s)
        if len(W)<3: continue
        sm=difflib.SequenceMatcher(None,[base(w) for w in W],VB,autojunk=False)
        for tag,i1,i2,j1,j2 in sm.get_opcodes():
            if tag=='replace' and i2-i1==j2-j1 and i2-i1<=2:
                for q in range(i2-i1):
                    w,v=W[i1+q],V[j1+q]
                    if base(w)!=base(v) and difflib.SequenceMatcher(None,base(w),base(v)).ratio()>0.6: out.append((key,w,v))
for x in out: print(*x)
print(len(out))
