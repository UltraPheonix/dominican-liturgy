import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
def syl(s):
    s=na(s);s=re.sub(r'\bj','i',s);s=re.sub(r'qu','q',s);s=re.sub(r'([aeiou])j',r'\1i',s)
    s=re.sub(r'ae|oe|au','e',s);s=re.sub(r'\bi(?=[aeou])','j',s);s=re.sub('gu(?=[aeio])','g',s)
    s=re.sub(r'([aeiouy])i(?=[aeou])',r'\1j',s)
    return len(re.findall('[aeiouy]',s))
def hymns(D,h):
    for r in D['h'].get(h,[]):
        L=lines(txt(D,r[0]));on=False;b=[]
        for f,l in L:
            if l.startswith('<h>Hymnus'): on=True;continue
            if on and ('c' in f or 'a' in f): continue
            if on and re.match('<[hrn]>',l): 
                if b: break
                continue
            if on: b.append(l)
        if on:
            sts=[re.sub(r'\s*<br>\s*','/',x).strip().replace('\n','/') for x in re.split(r'\n\s*\n','\n'.join(b)) if x.strip() and x.strip()!='Amen.']
            sts=[x for x in sts if x!='Amen.']
            if sts: yield sts
def run(a,z):
    T=collections.OrderedDict()
    for d in days(a,z):
        D=load(d)
        for h in H:
            for s in hymns(D,h):
                c=[syl(x) for x in s[0].split('/')]
                amb=len(c)==4 and sum(c) in range(30,35)
                T.setdefault((s[0].split('/')[0][:32],'IAMB' if amb else str(c),s[-1][:70]),[]).append(d[5:]+h[0])
    for k,v in sorted(T.items(),key=lambda x:(x[0][1]!='IAMB',x[0][2])): print(k[1],'|',k[0],'|',k[2],'|',len(v),' '.join(v[:10]))
if __name__=='__main__': run(*sys.argv[1:3])
