import csv,re,pickle
I=pickle.load(open('w/idx.pkl','rb'))
R=[]
for i,l in enumerate(open('/tmp/qc/out/en1/latin_doubts.tsv').read().split('\n')[1:]):
    c=l.split('\t')
    if len(c)>5: R.append(('en1',i+2,c[1],c[2],c[3],c[4],c[5],c[6]))
for i,l in enumerate(open('/tmp/qc/out/en2/latin_doubts.tsv').read().split('\n')[1:]):
    c=l.split('\t')
    if len(c)>5: R.append(('en2',i+2,c[1],c[0],c[2],c[4],c[5],c[6]))
for i,l in enumerate(open('/tmp/qc/out/en3/latin_doubts.tsv').read().split('\n')[1:]):
    c=l.split('\t')
    if len(c)>6: R.append(('en3',i+2,c[1],c[2],c[3],c[4],c[5],c[6]))
if __name__=='__main__':
    print(len(R))
    for r in R:
        w,n,of,d,h,s,b,p=r; miss=[];ok=0
        for seg in re.split(r'\s*(?:\.\.\.|…|\s;\s|;\s)\s*',s):
            seg=seg.strip()
            if len(seg)<5: continue
            D=I[of].get(d,{})
            if any(seg in t for rows in D.values() for _,t in rows): ok+=1
            else: miss.append(seg)
        if miss: print(w,n,of,d,h,'ok',ok,'MISS',miss)
