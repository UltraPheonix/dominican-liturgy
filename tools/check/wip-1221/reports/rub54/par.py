import re,sys
B='/tmp/wt-qc/tools/office/rubrics/text/1924-%s.txt'
R='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII TAB NOT MOD'.split()
def paras():
    out=[]
    for r in R:
        L=[l for l in open(B%r).read().split('\n')]
        cur=None;k=0
        for l in L:
            m=re.match(r'^\[(.*?)\|(.*?)\|(.*?)\]\s*$',l)
            if m:
                k+=1; cur=[r,m.group(1).strip(),m.group(3).strip(),None,k]; out.append(cur); continue
            if cur and cur[3] is None and l.strip() and not l.startswith('!'): cur[3]=l
    return out
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    P=paras(); print(len(P))
    for i,p in enumerate(P[a:b],a): print('#%d § %s %s: %s'%(i,p[0],p[1],p[3]))
