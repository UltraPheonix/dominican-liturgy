# wd2.py MODULE SECTION PAGES(a-b,c-d) [30] : words of the book's machine text against our Latin
import sys,re,difflib,unicodedata,json,importlib
sys.dont_write_bytecode=True
mod,sec,pgs=sys.argv[1:4]; ed='30' if len(sys.argv)>4 else '13'
sys.path.insert(0,mod.rsplit('/',1)[0]); M=importlib.import_module(mod.rsplit('/',1)[1])
V={'13':'/home/claude/rites/vision/vision_1913_Processionarium_Cormier/p%04d.json','30':'/home/claude/rites/vision/vision_1930_Processionarium/p%04d.json'}[ed]
def page(pp):
    d=json.load(open(V%((pp+16) if ed=='13' else (pp+26)//2))); return ' '.join(x['text'] for x in d)
def norm(t):
    t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'[-·‿✠]','',t).replace('ǽ','æ').replace('œ́','œ')
    return re.findall(r'[^\W\d_]+',t)
na=lambda w:''.join(c for c in unicodedata.normalize('NFD',w.lower().replace('j','i').replace('æ','ae').replace('œ','oe')) if unicodedata.category(c)!='Mn')
B=[]; seen=set()
for r in pgs.split(','):
    a,_,b=r.partition('-')
    for p in range(int(a),int(b or a)+1):
        k=(p+26)//2 if ed=='30' else p
        if k in seen: continue
        seen.add(k); B+=[(w,p) for w in norm(page(p))]
s=[x for x in M.SECTIONS if x['id']==sec][0]; L=[]
def add(i):
    if i[0] in('txt','rub','h'): L.extend(norm(i[1]))
    elif i[0]=='lit':
        for r in i[1]: L.extend(norm(r[0]+' '+r[1]))
    elif i[0]=='html': L.extend(norm(' '.join(re.sub('<[^>]*>',' ',x) for x in re.findall(r'<p lang="la">(.*?)</p>',i[1]))))
for i in s['items']: add(i)
a=[na(w) for w,_ in B]; b=[na(w) for w in L]
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op=='equal': continue
    x=' '.join(w for w,_ in B[i1:i2]); y=' '.join(L[j1:j2])
    if na(x.replace(' ',''))==na(y.replace(' ','')): continue
    if op=='delete' and len(x)<4: continue
    print(op,'p%d'%B[min(i1,len(B)-1)][1],'| book:',x[:260],'| ours:',y[:260])
