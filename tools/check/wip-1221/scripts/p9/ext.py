"""ext.py A B: the weekday Matins lessons (Feria II - Sabbato, Lectio j-iij) of the Historiæ after the octave of Trinity, vol. 2 pdf A-B,
from the page reader's text: {sunday_title: {feria: {n: (head, text, pdf)}}}"""
import sys,re,json
sys.path.insert(0,'/tmp/w09'); import rd
a,b=int(sys.argv[1]),int(sys.argv[2])
T=[];
for n in range(a,b+1):
    t=' '.join(x['text'] for x in rd.page(2,n)); t=re.sub(r'#+\s*','',t); t=re.sub(r'-\n','',t); t=re.sub(r'\s+',' ',t); T.append((n,t))
full=''; pos=[]
for n,t in T: pos.append((len(full),n)); full+=t+' '
def pdf_at(i): return [n for p,n in pos if p<=i][-1]
FER={'SECUNDA':1,'TERTIA':2,'QUARTA':3,'QUINTA':4,'SEXTA':5}
marks=[]
for m in re.finditer(r'DOMINICA ([IVX]+)\.?\s*(POST OCT\. TRINITATIS|[A-Z]+[A-ZÆ]*)?',full): marks.append((m.start(),'sun',m.group(0)))
for m in re.finditer(r'F[EÉ]RIA (SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)\b',full): marks.append((m.start(),'fer',FER[m.group(1)]))
for m in re.finditer(r'\bSABBATO\b',full): marks.append((m.start(),'fer',6))
marks.sort()
out={}; sun=None
for i,(p,k,v) in enumerate(marks):
    if k=='sun': sun=v; out.setdefault(sun,{}); continue
    if sun is None: continue
    end=marks[i+1][0] if i+1<len(marks) else len(full)
    seg=full[p:end]
    L={}
    for m in re.finditer(r'((?:(?:Incipit|De) [^.]{3,60}\. )?)Lectio (j|ij|iij)\.\s*((?:Cap\. [0-9IVXl]+\.)?)\s*(.*?)(?=(?:(?:Incipit|De) [^.]{3,60}\. )?Lectio (?:j|ij|iij)\.|R\. [jiv]+\.|AD LAUDES|Ad Laudes|AD VESPERAS|Ad Vesperas|Oratio\.|$)',seg):
        L[{'j':1,'ij':2,'iij':3}[m.group(2)]]=(m.group(1).strip(),m.group(3).strip(),m.group(4).strip(),pdf_at(p+m.start()))
    out[sun][v]=L
json.dump(out,open('/tmp/p9/fer/ext_%d_%d.json'%(a,b),'w'),ensure_ascii=False,indent=0)
for s,F in out.items(): print(s,{f:{n:(x[0][:25],x[1],len(x[2]),x[3]) for n,x in L.items()} for f,L in F.items()})
