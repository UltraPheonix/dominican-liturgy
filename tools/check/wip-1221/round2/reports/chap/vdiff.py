# word differences of the two Breviaries over given pdf pages: vdiff.py a1-a2 b1-b2
import subprocess,sys,re,difflib
def t(b,r):
    a,z=map(int,r.split('-')); s=''
    for n in range(a,z+1):
        x=subprocess.run(['python3','/tmp/qc/t/q.py','page',b,str(n)],capture_output=True,text=True).stdout
        s+='\n'.join(re.sub(r'^\[[^\]]*\] ?','',l) for l in x.split('\n') if not l.startswith('[Page-h'))+'\n'
    s=re.sub(r'(\w)-\s*\n?\s*(?=\w)',r'\1',s); s=re.sub(r'\s+',' ',s)
    s=re.sub(r'\b([A-Z]) ([A-Z]{2,})\b',r'\1\2',s)
    return s.split()
a,b=t('1909.1',sys.argv[1]),t('1924',sys.argv[2])
n=lambda w: w.lower().strip('.,:;')
for op,i,j,k,m in difflib.SequenceMatcher(None,[n(x) for x in a],[n(x) for x in b],autojunk=False).get_opcodes():
    if op!='equal': print(op,'|',' '.join(a[max(0,i-3):i]),'>>',' '.join(a[i:j])[:300],'||',' '.join(b[k:m])[:300])
