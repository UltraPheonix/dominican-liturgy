import json,re,subprocess,difflib,sys
B=json.load(open('/tmp/wt-exorc/data/rites/blessings.json'))
P={q['id']:q for q in B['editions']['1909']['parts']}
def pg(b,n): return subprocess.run(['python3','/tmp/qc/t/q.py','page',b,str(n)],capture_output=True,text=True).stdout
def norm(s):
    s=re.sub(r'(\w)-\s*\n?\s*(\w)',r'\1\2',re.sub(r'\[(Page-header|Page-footer)\][^\n]*\n','',s)); s=re.sub(r'\[[A-Z][a-z-]+\]|\n',' ',s)
    return re.sub(r'\s+',' ',re.sub(r' ([:;,.?!)])',r'\1',s)).strip()
def mine(i): return norm(' '.join(re.sub(r'\[\+[^\]]*\]|\*','',l['la']).replace('⁎','*') for l in P[i]['lines'] if not l.get('fold')))
def cmp(m,t,tag):
    m=re.sub(r'\b[VR]\. |℣\. |℟\. ','',m); t=re.sub(r'\b[VR]/?\. |℣\. |℟\. ','',t); x,y=m.split(),t.split()
    for o,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if o!='equal': print(tag,'| mine:',' '.join(x[max(0,i-1):j+1])[:150],'| ocr:',' '.join(y[max(0,k-1):l+1])[:150])
for b,A in (('1909.1',1528),('1909.2',1336)):
    t=norm('\n'.join(pg(b,n) for n in range(A,A+5))); i=t.index('SS. Dominus Noster'); j=t.index('EXORCISMUS CONTRA TEMPESTATEM FULG'); k=t.index('pluries repeti.')+15
    cmp(mine('exsat'),t[i:j],b+' exsat'); cmp(mine('extem'),t[t.index('PER signum',j):k],b+' extem')
