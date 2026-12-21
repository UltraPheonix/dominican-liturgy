import sys,json,re,difflib
sys.path.insert(0,'/tmp/wt-qc/tools/office/b24')
import al
CORR={}
def add(a,b):
    a=al.lo(a);b=al.lo(b)
    if a!=b: CORR.setdefault(a,set()).add(b)
def addphrase(a,b):
    aw=al.WORD.findall(a); bw=al.WORD.findall(b)
    add(' '.join(aw),' '.join(bw))
    sm=difflib.SequenceMatcher(None,aw,bw,autojunk=False)
    for t,i1,i2,j1,j2 in sm.get_opcodes():
        if t!='equal': add(' '.join(aw[i1:i2]),' '.join(bw[j1:j2]))
R=json.load(open('/tmp/wt-qc/tools/office/b24/fix/reading.json'))
for a,v in R['words'].items(): add(a,v[0])
for c in R['ctx']: add(c[0],c[1])
for s in R['split']: addphrase(s[0],s[1])
import importlib.util
src=open('/tmp/wt-qc/tools/office/b24/slips24.py',encoding='utf-8').read()
m=re.search(r'WORDS = \[l\.split\(\) for l in """(.*?)"""',src,re.S)
for l in m.group(1).strip().split('\n'):
    x=l.split()
    if len(x)>=2: add(x[0],x[1].replace('~',' '))
try:
    import slips24
    for a,b in slips24.PHRASES: addphrase(a,b)
except Exception as e: print('slips import',e)
a=open('/tmp/wt-qc/tools/office/b24/assemble24.py',encoding='utf-8').read()
mm=re.search(r'MISPRINTS = \[(.*?)\n\]',a,re.S)
for t in re.finditer(r"\('((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)',",mm.group(1) if mm else ''): addphrase(t.group(1),t.group(2))
print(len(CORR))
