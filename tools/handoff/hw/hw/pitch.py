# the same pitches as before? every note as its place from C
import re,glob,os
L={'c2':5,'c3':7,'c4':9}   # letter of C (f, h, j)
def seq(f):
    b=open(f,encoding='utf-8').read().split('%%\n')[1]; cl=None; out=[]; sign={}
    for g in re.findall(r'\(([^)]*)\)',b):
        if re.fullmatch(r'c\d',g): cl=g; continue
        if re.fullmatch(r'[,;:]+\d?',g): out.append(g); continue
        for m in re.finditer(r'([a-m])([xy])|([a-mA-M])',g):
            if m[1]: out.append((ord(m[1])-97-L[cl],m[2]))
            else: out.append(ord(m[3].lower())-97-L[cl])
    return out
n=0
for f in sorted(glob.glob('/tmp/wt-push2/gabc/op-passio-en-*.gabc')):
    o='/tmp/qc/hw/en758/'+os.path.basename(f)
    strip=lambda q:[x for x in q if not isinstance(x,tuple)]
    a,b=strip(seq(o)),strip(seq(f)); n+=1
    fa=sum(1 for x in seq(o) if isinstance(x,tuple)); fb=sum(1 for x in seq(f) if isinstance(x,tuple))
    if a!=b: print('NOTES DIFFER',os.path.basename(f))
    if fa!=fb: print('signs',os.path.basename(f),fa,fb)
print(n,'files')
