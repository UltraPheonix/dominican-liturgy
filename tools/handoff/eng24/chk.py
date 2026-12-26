import re,difflib
W='/tmp/wt-push2/gabc/'
def notes(b):
    out=[]
    for g in re.findall(r'\(([^()]*)\)',b):
        g=g.strip()
        if re.fullmatch(r'[cf]\d',g): out.append(g); continue
        g=re.sub(r'([;:,`]+\d?)',lambda m:' '+{';':'|'}.get(m[1][0],m[1][0])+m[1][1:]+' ',g) if re.search('[;:,]',g) else g
        for t in g.split():
            if t[0] in '|:,': out.append('BAR '+t); continue
            for m in re.finditer(r'([a-m])([xy])|([a-mA-M])',t): out.append(m[1]+m[2] if m[1] else m[3].lower())
    return out
for k,i in (('in',4286),('gr',5043),('of',5944),('co',7068)):
    a=notes(open(W+'%d.gabc'%i,encoding='utf-8').read().partition('%%')[2]); b=notes(open(k+'.txt',encoding='utf-8').read())
    d=[(op,a[i1:i2],b[j1:j2],' '.join(a[max(0,i1-3):i1])) for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
    print(k,len([x for x in a if len(x)==1]),len([x for x in b if len(x)==1]),d)
