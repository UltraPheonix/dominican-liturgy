import json,re,subprocess,difflib,sys
B=json.load(open('/tmp/wt-exorc/data/rites/blessings.json'))
p=[q for q in B['editions']['1909']['parts'] if q['id']=='extem'][0]
def pg(n): return subprocess.run(['python3','/tmp/qc/t/q.py','page','1909.1',str(n)],capture_output=True,text=True).stdout
def norm(s): return re.sub(r'\s+',' ',re.sub(r'\[[^\]]*\]|\n|&','\x20',re.sub(r'(\w)-\s*\n\s*(\w)',r'\1\2',s)).replace(' :',':').replace(' ;',';')).strip()
for fold,pages,a,b in (('The Creed of Saint Athanasius',(115,116),'ante ómnia opus','salvus esse non póterit'),('The canticle of the three young men',(104,105),'ómnia ópera','superexaltátus in')):
    mine=' '.join(l['la'].replace('⁎','*') for l in p['lines'] if l.get('fold')==fold and 'Glória Patri' not in l['la'])
    t=norm(' '.join(pg(n) for n in pages)); t=t[t.index(a):t.index(b)]; m=norm(mine); m=m[m.index(a):m.index(b)]
    x,y=m.split(),t.split()
    for o,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if o!='equal': print(fold[:12],'| site:',' '.join(x[max(0,i-1):j+1]),'| book ocr:',' '.join(y[max(0,k-1):l+1]))
