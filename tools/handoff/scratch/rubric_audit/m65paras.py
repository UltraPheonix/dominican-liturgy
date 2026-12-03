# Split tools/cal60/m65_rubricae_ocr.txt into numbered paragraphs: "OP (Roman)" -> text. Output TSV: op, roman, printed page, text
import re, sys
R='/home/claude/dominican-liturgy/'
L=open(R+'tools/cal60/m65_rubricae_ocr.txt',encoding='utf8').read().split('\n')
out={}; cur=None; page=''; col=''
for ln in L:
    m=re.match(r'@@PDF (\d+)\s+\(printed (\d+)-(\d+)\)',ln)
    if m: pp=(m.group(2),m.group(3)); continue
    m=re.match(r'==== col (\d) ====',ln)
    if m: col=pp[(int(m.group(1))-1)//2]; cur=None; continue
    m=re.match(r'^(\d{1,3})\s*\.?\s*\(\s*(\d{1,3})\s*\)\s*\.?\s*(.*)',ln)
    if m and int(m.group(1))<600:
        n=int(m.group(1)); cur=n
        if n not in out: out[n]=[m.group(2),col,m.group(3)]
        else: cur=None
        continue
    if cur is not None and ln.strip(): out[cur][2]+=' '+ln.strip()
with open(sys.argv[1],'w') as o:
    for n in sorted(out): o.write('%d\t%s\t%s\t%s\n'%(n,out[n][0],out[n][1],re.sub(r'- (\w)',r'\1',out[n][2])))
nums=sorted(out); print(len(nums), [x for x in range(1,max(nums)) if x not in out][:200])
