import json,re,difflib,subprocess,sys
def ocr(ed,p):
    t=subprocess.run(['python3','mt.py',ed,str(p)],capture_output=True,text=True).stdout.split('\n')[1:]
    return t
def raw(f):
    D={}; pg=None; carry=''
    for l in open(f,encoding='utf-8').read().split('\n'):
        m=re.match(r'## (\d+)$',l)
        if m: pg=int(m.group(1)); D.setdefault(pg,''); continue
        if pg: D[pg]+=' '+l
    return D
W=lambda s:re.findall(r'[a-zæœǽœA-ZÆŒáéíóúýÁÉÍÓÚëïäöüœ́]+',re.sub(r'(\w)[-•·] ?\n? ?(?=[a-zæœáéíóú])',r'\1',s).replace('ʼ',''))
for f,ed in (('raw13a.txt','13'),('raw30a.txt','30'),('raw13.txt','13'),('raw30.txt','30'),('raw13p.txt','13'),('raw30p.txt','30')):
    for p,t in raw(f).items():
        o=ocr(ed,p)
        # columns of the litany: sort by words only
        a=W(re.sub(r'[*℣℟]','',t)); b=W('\n'.join(o).replace('-\n','').replace('•\n',''))
        lit=(ed=='13' and p in(175,176)) or (ed=='30' and p in (171,172,173))
        if lit:
            from collections import Counter
            x=Counter(a)-Counter(b); y=Counter(b)-Counter(a); print('--',f,p,'LIT only raw',dict(x),'| only ocr',dict(y)); continue
        out=[]
        for op,i,j,k,m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if op!='equal': out.append('%s>%s'%(' '.join(a[i:j])[:60],' '.join(b[k:m])[:60]))
        print('--',f,p,len(a),' ; '.join(out)[:1500])
